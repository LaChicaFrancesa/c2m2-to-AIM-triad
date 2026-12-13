# 6_Error_Analysis_Bias_k5.py
#last version: 10 dec 19:30

"""
6_Error_Analysis_Bias_k5.py — Diagnóstico de Errores, Sesgo Estructural
y Benchmark Multi-Etiqueta para el Comité Óptimo Seleccionado (K=5).

PROPÓSITO Y FIDELIDAD EXPERIMENTAL:
Este script replica exactamente la misma configuración del ensamble heterogéneo de K=5 expertos
seleccionado como el mejor modelo del pipeline (76.1463% bajo PM@2N en validación cruzada 5-Fold),
importando sin modificaciones los mismos modelos (`MODELS_PHASE_4_FINAL_COMMITTEE`), los mismos
pesos de fusión lineal (`FINAL_COMMITTEE_WEIGHTS`) desde `v2_configuration.py`, y exactamente
los mismos 356 controles ofuscados (`descripcion_c2m2_ofuscada_temp`) y etiquetas de referencia
(`c2m2_ground_truth`) desde el script `datos.py`.

FLUJO Y ENTREGABLES GENERADOS:
1. Inferencia y Caché: Calcula (o carga mediante `--solo-html` desde `cache_inferencia_k5.npz` y
   `cache_tiempos_k5.json`) las matrices normalizadas por cada experto, ejecuta la fusión lineal
   ponderada (`base_matrix`) y audita los tiempos de carga e inferencia por control.
2. Análisis Forense (Near-Miss vs. Far-Miss): Evalúa cada control bajo la ventana PM@2N para
   identificar dominios intrusos (Falsos Positivos) y dominios legítimos expulsados (Falsos
   Negativos), distinguiendo entre expulsiones leves (Near-Miss) y expulsiones críticas al
   fondo del ranking (Far-Miss).
3. Salidas Exportadas:
   - `6_Error_Analysis_Bias_K5.html`: Reporte diagnóstico con configuración exacta del comité,
     desglose de tiempos, mapa estructural sobre la Tríada AIM (Awareness, Infrastructure,
     Management) y el ranking completo de los 13 dominios para cada control.
   - `6_AIM_Triad_Error_Map_K5.png`: Diagrama de Venn estructural de errores exportado a 800 DPI.
   - `6_Omnibus_26_MultiLabel_Metrics_K5.xlsx`: Benchmark de 26 métricas multi-etiqueta (ranking
     continuo, curvas ROC/PR y bipartición en Top-2N, Top-1N y umbral >= 0.5) junto con las
     matrices de confusión 2x2 desglosadas para los 13 dominios C2M2.
"""

import os
import sys
import json
import gc
import time
import glob
import datetime
import io
import base64
import importlib.util
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.colors as mcolors
import matplotlib.cm as cm

import numpy as np
import pandas as pd
import torch
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import KFold
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.ensemble import ExtraTreesClassifier, HistGradientBoostingClassifier
from sklearn.multioutput import MultiOutputClassifier
from catboost import CatBoostClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (
    multilabel_confusion_matrix,
    hamming_loss,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    jaccard_score,
    roc_auc_score,
    average_precision_score,
    label_ranking_average_precision_score,
    coverage_error,
    label_ranking_loss,
    ndcg_score,
    matthews_corrcoef,
)
from output_paths import AUDITS_DIR, FIGURES_DIR, DATA_DIR, METRICS_DIR, ensure_output_dirs, output_path

ensure_output_dirs()
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))


DPI_QUALITY = 800

# INICIO DEL CRONÓMETRO GLOBAL Y REGISTRO DE TIEMPOS
t_global_inicio = time.time()
modo_solo_html = "--solo-html" in sys.argv
tiempos_ejecucion = {
    "carga_datos_s": 0.0,
    "expertas": [],
    "fusion_y_diagnostico_s": 0.0,
}
print(
    f"Initiating Error Diagnostic Evaluation (Near-Miss vs Far-Miss) for K=5 "
    f"[{'CACHE / SOLO-HTML' if modo_solo_html else 'FULL RUN'}]..."
)

# ==============================================================================
# 1. CARGA DE DATOS (DATA LOADING)
# ==============================================================================
print("Importing validation dataset from datos.py and configuration.py...")
try:
    from datos import (
        raw_descripcion_c2m2,
        descripcion_c2m2_ofuscada_temp,
        base_dominios_ampliados,
        c2m2_ground_truth,
    )
    from configuration import (
        MODELS_PHASE_4_FINAL_COMMITTEE,
        FINAL_COMMITTEE_WEIGHTS,
        random_state,
        inferencia_nli,
        inferencia_sbert,
        inferencia_lexica_tfidf,
        inferencia_lexica_jaccard,
        inferencia_lexica_bm25,
        inferencia_lexica_bow,
        inferencia_lexica_tfidf_char,
        inferencia_lexica_dice,
        inferencia_lexica_overlap,
        inferencia_lexica_lsa,
    )
    print("Structured data and configuration imported successfully.")
except ImportError as e:
    print(f"Import ERROR: {e}")
    exit()

test_ids = sorted(list(raw_descripcion_c2m2.keys()))
domain_names_list = sorted(base_dominios_ampliados.keys())
domain_definitions_text = [str(base_dominios_ampliados[d]) for d in domain_names_list]


def preprocesar_textos(diccionario):
    textos = {}
    for id_acc, cont in diccionario.items():
        titulo = cont.get("titulo", "") if cont.get("titulo") else ""
        aclaracion = cont.get("aclaracion", "") if cont.get("aclaracion") else ""
        textos[id_acc] = (
            f"{titulo.strip()}\n\n{aclaracion.strip()}".strip()
            if aclaracion.strip()
            else titulo.strip()
        )
    return textos


processed_descriptions = preprocesar_textos(descripcion_c2m2_ofuscada_temp)

total_controls = len(test_ids)
total_domains = len(domain_names_list)
device = 0 if torch.cuda.is_available() else -1

print("Scanning for synthetic data dictionaries...")
diccionarios_sinteticos = {}
archivos_sinteticos = glob.glob(output_path(DATA_DIR, "datos_sinteticos_*.py"))
for filepath in archivos_sinteticos:
    filename = os.path.basename(filepath)
    model_name = filename.replace("datos_sinteticos_", "").replace(".py", "")
    spec = importlib.util.spec_from_file_location("module.name", filepath)
    modulo_sintetico = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo_sintetico)
    diccionarios_sinteticos[model_name] = modulo_sintetico.diccionario_sintetico

tiempos_ejecucion["carga_datos_s"] = round(time.time() - t_global_inicio, 2)


# ==============================================================================
# 2. CONFIGURACIÓN DEL ENSAMBLE (COMMITTEE K=5 ESTABLE)
# ==============================================================================
models_registry = MODELS_PHASE_4_FINAL_COMMITTEE
committee_weights = FINAL_COMMITTEE_WEIGHTS


# ==============================================================================
# 3. FASE DE INFERENCIA (INFERENCE PHASE CON DESGLOSE DE TIEMPOS Y CACHÉ)
# ==============================================================================
CACHE_MATRIZ_FILE = output_path(DATA_DIR, "cache_inferencia_k5.npz")
CACHE_TIEMPOS_FILE = output_path(DATA_DIR, "cache_tiempos_k5.json")

if modo_solo_html and os.path.exists(CACHE_MATRIZ_FILE) and os.path.exists(CACHE_TIEMPOS_FILE):
    print(f"\n[+] Cargando matriz y tiempos desde caché ({CACHE_MATRIZ_FILE})...")
    base_matrix = np.load(CACHE_MATRIZ_FILE)["base_matrix"]
    with open(CACHE_TIEMPOS_FILE, "r", encoding="utf-8") as f_t:
        tiempos_ejecucion = json.load(f_t)
else:
    domain_matrices = {}

    def normalize_matrix(m):
        min_vals = m.min(axis=1, keepdims=True)
        max_vals = m.max(axis=1, keepdims=True)
        return np.divide(
            m - min_vals,
            max_vals - min_vals,
            out=np.zeros_like(m),
            where=max_vals != min_vals,
        )

    df_base = pd.DataFrame(
        [{"id_ctrl": id_c, "texto_control": processed_descriptions[id_c]} for id_c in test_ids]
    )
    y_list_global = [c2m2_ground_truth.get(id_c, []) for id_c in test_ids]
    mlb_global = MultiLabelBinarizer(classes=domain_names_list)
    y_bin_global = mlb_global.fit_transform(y_list_global)
    kf_boost = KFold(n_splits=5, shuffle=True, random_state=random_state)

    total_expertas = len(models_registry)
    for idx, m_cfg in enumerate(models_registry, 1):
        short_name = m_cfg["name"]
        print(f"\n[ {idx} / {total_expertas} ] Processing Expert: {short_name}")
        mat = np.zeros((total_controls, total_domains))
        t_exp_inicio = time.time()
        t_carga_modelo = 0.0
        t_infer_controles = 0.0

        try:
            if m_cfg["type"] == "nli":
                t0_inf = time.time()
                mat = inferencia_nli(
                    m_cfg, test_ids, processed_descriptions, domain_definitions_text, device
                )
                t_infer_controles = time.time() - t0_inf

            elif m_cfg["type"] == "sbert":
                from sentence_transformers import SentenceTransformer, util

                t0_load = time.time()
                model = SentenceTransformer(
                    m_cfg["id"],
                    device="cuda" if device == 0 else "cpu",
                    trust_remote_code=True,
                )
                model.max_seq_length = (
                    8192 if "8k" in short_name else (4096 if "4k" in short_name else 512)
                )
                b_size_enc = 2 if "8k" in short_name else (4 if "4k" in short_name else 16)
                emb_defs = model.encode(
                    domain_definitions_text,
                    convert_to_tensor=True,
                    show_progress_bar=False,
                    batch_size=b_size_enc,
                )
                t_carga_modelo = time.time() - t0_load

                t0_inf = time.time()
                for i, id_c in enumerate(test_ids):
                    emb_text = model.encode(
                        processed_descriptions[id_c],
                        convert_to_tensor=True,
                        show_progress_bar=False,
                        batch_size=b_size_enc,
                    )
                    mat[i, :] = util.cos_sim(emb_text, emb_defs)[0].cpu().numpy()
                t_infer_controles = time.time() - t0_inf
                del model

            elif m_cfg["type"] == "lexical":
                t0_inf = time.time()
                metodo = m_cfg["method"]
                if metodo == "tfidf":
                    mat = inferencia_lexica_tfidf(test_ids, processed_descriptions, domain_definitions_text)
                elif metodo == "jaccard":
                    mat = inferencia_lexica_jaccard(test_ids, processed_descriptions, domain_definitions_text)
                elif metodo == "bm25":
                    mat = inferencia_lexica_bm25(test_ids, processed_descriptions, domain_definitions_text)
                elif metodo == "bow":
                    mat = inferencia_lexica_bow(test_ids, processed_descriptions, domain_definitions_text)
                elif metodo == "tfidf_char":
                    mat = inferencia_lexica_tfidf_char(test_ids, processed_descriptions, domain_definitions_text)
                elif metodo == "dice":
                    mat = inferencia_lexica_dice(test_ids, processed_descriptions, domain_definitions_text)
                elif metodo == "overlap":
                    mat = inferencia_lexica_overlap(test_ids, processed_descriptions, domain_definitions_text)
                elif metodo == "lsa":
                    mat = inferencia_lexica_lsa(test_ids, processed_descriptions, domain_definitions_text)
                else:
                    raise ValueError(f"Método léxico desconocido: {metodo}")
                t_infer_controles = time.time() - t0_inf

            elif m_cfg["type"] == "boost":
                llave_sintetica = m_cfg["fuente"]

                for train_idx, test_idx in kf_boost.split(df_base):
                    t0_vec = time.time()
                    X_train_f = df_base.iloc[train_idx].copy()
                    y_train_f = y_bin_global[train_idx].copy()
                    X_test_f = df_base.iloc[test_idx].copy()
                    y_test_f = y_bin_global[test_idx].copy()

                    if llave_sintetica != "Puro" and llave_sintetica in diccionarios_sinteticos:
                        nuevos_X, nuevos_y = [], []
                        dicc_actual = diccionarios_sinteticos[llave_sintetica]
                        for i_tr, row_tr in X_train_f.iterrows():
                            id_c = row_tr["id_ctrl"]
                            if id_c in dicc_actual:
                                nuevos_X.append(
                                    {"id_ctrl": f"{id_c}_s", "texto_control": dicc_actual[id_c]}
                                )
                                nuevos_y.append(y_train_f[X_train_f.index.get_loc(i_tr)])
                        if nuevos_X:
                            X_train_f = pd.concat(
                                [X_train_f, pd.DataFrame(nuevos_X)], ignore_index=True
                            )
                            y_train_f = np.vstack([y_train_f, np.array(nuevos_y)])

                    algo_name = m_cfg["algo"].lower()
                    vec = TfidfVectorizer(max_features=25000, ngram_range=(1, 3))
                    X_train_mat = vec.fit_transform(X_train_f["texto_control"])
                    X_test_mat = vec.transform(X_test_f["texto_control"])

                    if algo_name in ["extratrees", "catboost", "histgradient"]:
                        X_train_mat = X_train_mat.toarray()
                        X_test_mat = X_test_mat.toarray()
                    t_carga_modelo += time.time() - t0_vec

                    t0_fit = time.time()
                    params_seguros = m_cfg["params"].copy()

                    if algo_name == "catboost":
                        params_seguros.update(
                            {
                                "loss_function": "MultiCrossEntropy",
                                "eval_metric": "HammingLoss",
                                "random_seed": random_state,
                                "verbose": 0,
                                "thread_count": 1,
                            }
                        )
                        modelo = CatBoostClassifier(**params_seguros)
                        modelo.fit(X_train_mat, y_train_f, eval_set=(X_test_mat, y_test_f), verbose=0)
                        probs = modelo.predict_proba(X_test_mat)
                    else:
                        params_seguros.update({"random_state": random_state})
                        if algo_name == "xgboost":
                            params_seguros.update({"n_jobs": 1, "eval_metric": "logloss"})
                            base_m = XGBClassifier(**params_seguros)
                        elif algo_name == "extratrees":
                            params_seguros.update({"n_jobs": 1})
                            base_m = ExtraTreesClassifier(**params_seguros)
                        elif algo_name == "histgradient":
                            base_m = HistGradientBoostingClassifier(**params_seguros)
                        else:
                            raise ValueError(f"Algoritmo desconocido: {algo_name}")

                        modelo = MultiOutputClassifier(base_m).fit(X_train_mat, y_train_f)
                        probs_list = modelo.predict_proba(X_test_mat)
                        probs = np.array(
                            [p[:, 1] if p.shape[1] > 1 else p[:, 0] for p in probs_list]
                        ).T
                    t_infer_controles += time.time() - t0_fit

                    mat[test_idx] = probs

            domain_matrices[short_name] = normalize_matrix(mat)
            t_exp_total = time.time() - t_exp_inicio
            tiempos_ejecucion["expertas"].append(
                {
                    "nombre": short_name,
                    "tipo": m_cfg["type"],
                    "t_carga_prep_s": round(t_carga_modelo, 2),
                    "t_infer_train_s": round(t_infer_controles, 2),
                    "t_total_s": round(t_exp_total, 2),
                    "ms_por_control": round((t_infer_controles / total_controls) * 1000, 2),
                }
            )
            print(
                f"   -> Load/Prep: {t_carga_modelo:.2f}s | Infer/Fit: {t_infer_controles:.2f}s "
                f"({(t_infer_controles / total_controls) * 1000:.1f} ms/ctrl)"
            )

        except Exception as e:
            print(f"Error in {short_name}: {e}")
            raise

        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    # Fusión lineal (np.tensordot)
    m_stack = np.array([domain_matrices[name] for name in committee_weights.keys()])
    w_vec = np.array(list(committee_weights.values()))
    base_matrix = np.tensordot(w_vec, m_stack, axes=1)

    # Guardamos caché para regenerar HTML al instante en futuros ajustes
    np.savez_compressed(CACHE_MATRIZ_FILE, base_matrix=base_matrix)
    with open(CACHE_TIEMPOS_FILE, "w", encoding="utf-8") as f_t:
        json.dump(tiempos_ejecucion, f_t, indent=2)
    print(f"\n[+] Caché guardado en '{CACHE_MATRIZ_FILE}' y '{CACHE_TIEMPOS_FILE}'.")

t_diag_inicio = time.time()


# ==============================================================================
# 4. ANÁLISIS FORENSE DE ERRORES (ERROR DIAGNOSTICS)
# ==============================================================================
print("\nComputing False Positive and False Negative statistics...")

total_valid = 0
successful_matches = 0
diagnostic_records = []

global_false_positives = Counter()
global_near_miss = Counter()
global_far_miss = Counter()

for i, id_c in enumerate(test_ids):
    ground_truth = c2m2_ground_truth.get(id_c, [])
    if not ground_truth:
        continue

    total_valid += 1
    N_size = len(ground_truth)
    window_limit = N_size * 2  # Métrica Perfect Match @ 2N

    ranked_idxs = np.argsort(base_matrix[i])[::-1]
    top_predictions_all = [domain_names_list[idx] for idx in ranked_idxs]
    predicted_window_2n = top_predictions_all[:window_limit]

    truth_set = set(ground_truth)
    predicted_set = set(predicted_window_2n)

    fp_details = []
    fn_details = []
    is_match = truth_set.issubset(predicted_set)

    remaining_rank_positions = total_domains - window_limit
    near_miss_allowance = remaining_rank_positions // 2
    near_miss_threshold = window_limit + near_miss_allowance

    if is_match:
        successful_matches += 1
    else:
        # 1. Falsos Positivos ordenados por Ranking
        false_positives = list(predicted_set - truth_set)
        false_positives.sort(key=lambda x: top_predictions_all.index(x))
        for fp_domain in false_positives:
            global_false_positives.update([fp_domain])
            actual_rank = top_predictions_all.index(fp_domain) + 1
            fp_details.append(f"<b>{fp_domain}</b> (Rank #{actual_rank})")

        # 2. Falsos Negativos (Dominios correctos desplazados fuera de la ventana 2N)
        false_negatives = truth_set - predicted_set
        for fn_domain in false_negatives:
            actual_rank = top_predictions_all.index(fn_domain) + 1
            if actual_rank <= near_miss_threshold:
                global_near_miss.update([fn_domain])
                fn_details.append(
                    f"<span style='background-color:#FCE4EC; color:#880E4F; border:1px solid #F48FB1; "
                    f"padding:1px 6px; border-radius:4px; font-weight:bold; display:inline-block; margin-bottom:3px;'>"
                    f"⚠️ {fn_domain} (Rank #{actual_rank} - Near-Miss)</span>"
                )
            else:
                global_far_miss.update([fn_domain])
                fn_details.append(
                    f"<span style='background-color:#6A1B9A; color:#FFFFFF; border:1px solid #4A148C; "
                    f"padding:2px 6px; border-radius:4px; font-weight:bold; display:inline-block; margin-bottom:3px;'>"
                    f"❌ {fn_domain} (Rank #{actual_rank} - Far-Miss)</span>"
                )

    # 3. Ranking completo de los 13 dominios (fuera del else para incluir los 271 aciertos)
    if is_match:
        status_banner = (
            "<div style='background-color:#2E7D32; color:#FFFFFF; text-align:center; "
            "font-weight:bold; font-size:0.78em; padding:3px 6px; border-radius:4px; "
            "margin-bottom:5px; letter-spacing:0.5px;'>★ PERFECT MATCH @ 2N</div>"
        )
    else:
        status_banner = (
            "<div style='background-color:#FCE4EC; color:#880E4F; border:1px solid #F48FB1; "
            "text-align:center; font-weight:bold; font-size:0.78em; padding:3px 6px; "
            "border-radius:4px; margin-bottom:5px; letter-spacing:0.5px;'>✖ FAIL (OUTSIDE 2N)</div>"
        )

    full_ranking_lines = [status_banner]
    for rank_pos, dom_idx in enumerate(ranked_idxs, 1):
        dom_name = domain_names_list[dom_idx]
        score_pct = base_matrix[i, dom_idx] * 100
        is_true = dom_name in truth_set

        if rank_pos <= window_limit:
            if is_true:
                full_ranking_lines.append(
                    f"<div style='background-color:#E8F5E9; color:#1B5E20; font-weight:bold; "
                    f"padding:2px 6px; border-radius:3px; margin-bottom:2px;'>"
                    f"✅ {rank_pos}. {dom_name} ({score_pct:.1f}%)</div>"
                )
            else:
                full_ranking_lines.append(
                    f"<div style='background-color:#FAFAFA; color:#5C3A47; border:1px solid #F3E5F5; "
                    f"padding:2px 6px; border-radius:3px; margin-bottom:2px;'>"
                    f"⬜ {rank_pos}. {dom_name} ({score_pct:.1f}%)</div>"
                )
        else:
            if is_true:
                if rank_pos <= near_miss_threshold:
                    full_ranking_lines.append(
                        f"<div style='background-color:#FCE4EC; color:#880E4F; border:1px solid #F48FB1; "
                        f"font-weight:bold; padding:2px 6px; border-radius:3px; margin-bottom:2px;'>"
                        f"⚠️ {rank_pos}. {dom_name} ({score_pct:.1f}%)</div>"
                    )
                else:
                    full_ranking_lines.append(
                        f"<div style='background-color:#6A1B9A; color:#FFFFFF; border:1px solid #4A148C; "
                        f"font-weight:bold; padding:2px 6px; border-radius:3px; margin-bottom:2px;'>"
                        f"❌ {rank_pos}. {dom_name} ({score_pct:.1f}%)</div>"
                    )
            else:
                full_ranking_lines.append(
                    f"<div style='color:#8D7B82; padding:1px 6px;'>"
                    f"▪ {rank_pos}. {dom_name} ({score_pct:.1f}%)</div>"
                )

        if rank_pos == window_limit:
            full_ranking_lines.append(
                f"<div style='display:flex; align-items:center; width:100%; margin:5px 0; "
                f"color:#B03060; font-size:0.76em; font-weight:bold; letter-spacing:0.5px;'>"
                f"<span style='flex:1; border-bottom:1.5px dashed #DB7093; margin-right:6px;'></span>"
                f"<span>WINDOW 2N (N={N_size})</span>"
                f"<span style='flex:1; border-bottom:1.5px dashed #DB7093; margin-left:6px;'></span>"
                f"</div>"
            )

    diagnostic_records.append(
        {
            "control_id": id_c,
            "N_size": N_size,
            "window_limit": window_limit,
            "ground_truth_str": "<br>".join(ground_truth),
            "full_ranking_str": "".join(full_ranking_lines),
            "false_positives_str": "<br>".join(fp_details),
            "false_negatives_str": "<br>".join(fn_details),
        }
    )

# --- CÁLCULO DE MACRO-AVERAGE K-FOLD ---
kf_eval = KFold(n_splits=5, shuffle=True, random_state=random_state)
fold_metrics = []

for train_idx, test_idx in kf_eval.split(base_matrix):
    fold_matches = 0
    valid_in_fold = 0
    for idx in test_idx:
        gt = c2m2_ground_truth.get(test_ids[idx], [])
        if not gt:
            continue
        valid_in_fold += 1
        window = len(gt) * 2
        top_preds = [domain_names_list[r] for r in np.argsort(base_matrix[idx])[::-1][:window]]
        if set(gt).issubset(set(top_preds)):
            fold_matches += 1
    if valid_in_fold > 0:
        fold_metrics.append(fold_matches / valid_in_fold)

accuracy_mean = np.mean(fold_metrics) * 100
accuracy_max = np.max(fold_metrics) * 100
accuracy_min = np.min(fold_metrics) * 100

end_time = time.time()
tiempos_ejecucion["fusion_y_diagnostico_s"] = round(end_time - t_diag_inicio, 2)
total_seg_real = (
    tiempos_ejecucion["carga_datos_s"]
    + sum(e["t_total_s"] for e in tiempos_ejecucion["expertas"])
    + tiempos_ejecucion["fusion_y_diagnostico_s"]
)
execution_time_str = str(datetime.timedelta(seconds=int(total_seg_real)))
print(f"\nEvaluation completed. Accuracy mean: {accuracy_mean:.4f}% | Pipeline Time: {execution_time_str}")

filas_tiempos_html = ""
for exp_t in tiempos_ejecucion["expertas"]:
    filas_tiempos_html += f"""
    <tr>
        <td style="text-align:left;"><b>{exp_t['nombre']}</b></td>
        <td>{exp_t['tipo'].upper()}</td>
        <td>{exp_t['t_carga_prep_s']:.2f} s</td>
        <td>{exp_t['t_infer_train_s']:.2f} s</td>
        <td><b>{exp_t['t_total_s']:.2f} s</b></td>
        <td>{exp_t['ms_por_control']:.1f} ms</td>
    </tr>"""

html_timing_breakdown = f"""
    <div class="card" style="border-top: 4px solid #AD1457; margin-bottom: 30px;">
        <h3 style="color: #880E4F;">Execution Time Breakdown (Model Loading vs. 356-Control Inference)</h3>
        <p style="font-size: 0.92em; color: #6D3B47; margin-top: 0;">
            <b>Data &amp; Synthetic Dictionaries Loading:</b> {tiempos_ejecucion['carga_datos_s']:.2f} s &nbsp;|&nbsp;
            <b>Fusion &amp; Forensics:</b> {tiempos_ejecucion['fusion_y_diagnostico_s']:.2f} s &nbsp;|&nbsp;
            <b>Total Pipeline:</b> {execution_time_str}
        </p>
        <table style="box-shadow: none; border: 1px solid #F8D7E0;">
            <thead>
                <tr>
                    <th style="width: 28%;">Expert Model</th>
                    <th style="width: 12%; text-align: center;">Type</th>
                    <th style="width: 16%; text-align: center;">Download / Prep</th>
                    <th style="width: 16%; text-align: center;">Infer / 5-Fold Fit</th>
                    <th style="width: 14%; text-align: center;">Total Expert</th>
                    <th style="width: 14%; text-align: center;">Avg / Control</th>
                </tr>
            </thead>
            <tbody>
                {filas_tiempos_html}
            </tbody>
        </table>
    </div>
"""


# ==============================================================================
# 5. GENERACIÓN DEL REPORTE VISUAL (HTML EXPORT)
# ==============================================================================
max_fp_badge = max(global_false_positives.values(), default=1)
cmap_fp_badge = plt.get_cmap("YlGn")
norm_fp_badge = mcolors.Normalize(vmin=0, vmax=max_fp_badge)

html_top_false_positives = ""
for dom, count in global_false_positives.most_common():
    rgba_fp = cmap_fp_badge(norm_fp_badge(count))
    hex_bg_fp = mcolors.to_hex(rgba_fp)
    txt_col_fp = (
        "#FFFFFF"
        if (0.299 * rgba_fp[0] + 0.587 * rgba_fp[1] + 0.114 * rgba_fp[2]) < 0.52
        else "#1E293B"
    )
    etiqueta_fallos = "1 failure" if count == 1 else f"{count} failures"

    html_top_false_positives += (
        f"<li style='line-height: 1.38;'>"
        f"<b style='white-space: nowrap;'>{dom}</b><br>"
        f"<span style='display: inline-block; margin-top: 3px; background-color: {hex_bg_fp}; "
        f"color: {txt_col_fp}; border: 1px solid rgba(27, 94, 32, 0.25); padding: 2px 8px; "
        f"border-radius: 4px; font-weight: bold; font-size: 0.90em; white-space: nowrap;'>"
        f"{etiqueta_fallos}</span></li>"
    )

todas_las_omisiones = set(list(global_near_miss.keys()) + list(global_far_miss.keys()))
resumen_fn = []
for dom in todas_las_omisiones:
    c_near = global_near_miss.get(dom, 0)
    c_far = global_far_miss.get(dom, 0)
    total = c_near + c_far
    resumen_fn.append((dom, total, c_near, c_far))

resumen_fn.sort(key=lambda x: x[1], reverse=True)

html_top_false_negatives = ""
for dom, total, c_near, c_far in resumen_fn:
    html_top_false_negatives += (
        f"<li style='line-height: 1.38;'>"
        f"<b style='white-space: nowrap;'>{dom}</b><br>"
        f"<span style='display: inline-block; margin-top: 3px; font-size: 0.90em; white-space: nowrap;'>"
        f"<span style='background-color: #6A1B9A; color: #FFFFFF; border: 1px solid #4A148C; "
        f"padding: 2px 7px; border-radius: 4px; font-weight: bold;'>{c_far} Far-Miss</span> "
        f"<span style='color: #a1887f;'>|</span> "
        f"<span style='background-color: #FCE4EC; color: #880E4F; border: 1px solid #F48FB1; "
        f"padding: 2px 7px; border-radius: 4px; font-weight: bold;'>{c_near} Near-Miss</span>"
        f"</span></li>"
    )

html_diagnostic_rows = ""
for record in diagnostic_records:
    html_diagnostic_rows += f"""<tr>
        <td><b>{record['control_id']}</b></td>
        <td>N={record['N_size']}<br><small>(Top {record['window_limit']})</small></td>
        <td style="font-size: 0.88em; text-align: left; color: #4A1525; line-height: 1.5;">{record['ground_truth_str']}</td>
        <td style="font-size: 0.85em; text-align: left; line-height: 1.45;">{record['full_ranking_str']}</td>
        <td style="font-size: 0.88em; text-align: left; line-height: 1.5;">{record['false_positives_str']}</td>
        <td style="font-size: 0.88em; text-align: left; line-height: 1.5;">{record['false_negatives_str']}</td>
    </tr>"""

html_model_config = ""
for m in models_registry:
    name = m["name"]
    peso_crudo = committee_weights.get(name, 0.0)
    peso_porcentaje = peso_crudo * 100

    detalles = []
    if "id" in m:
        detalles.append(f"<b>ID:</b> {m['id']}")
    if "method" in m:
        detalles.append(f"<b>Method:</b> {m['method']}")
    if "algo" in m:
        detalles.append(f"<b>Algorithm:</b> {m['algo']} (Source: {m['fuente']})")
    if "params" in m:
        detalles.append(f"<b>Params:</b> <code>{m['params']}</code>")

    detalles_str = " | ".join(detalles)

    html_model_config += f"""
    <li style="margin-bottom: 8px;">
        <span style="color: #B03060; font-weight: bold; font-size: 1.1em;">{name}</span> 
        <span style="background-color: #F3BEC6; color: #4A1525; padding: 2px 6px; border-radius: 4px; font-weight: bold; margin-left: 5px;">Weight: {peso_porcentaje:.4f}%</span><br>
        <span style="font-size: 0.85em; color: #6D3B47;">{detalles_str}</span>
    </li>"""





# DIAGRAMA DE VENN DE LA TRÍADA AIM
LAYOUT_DOMINIOS_AIM = {
    "CULTURE AND SOCIETY": (-3.55, 2.85, "Culture &\nSociety"),
    "SITUATIONAL AWARENESS": (-5.15, 0.15, "Situational\nAwareness"),
    "STANDARDS AND TECHNOLOGY": (0.0, 3.10, "Standards &\nTechnology"),
    "ARCHITECTURE": (3.55, 2.85, "Architecture"),
    "THREAT AND VULNERABILITY": (5.15, 0.15, "Threat &\nVulnerability"),
    "POLICY AND STRATEGY": (-1.12, 0.65, "Policy &\nStrategy"),
    "KNOWLEDGE AND CAPABILITIES": (1.12, 0.65, "Knowledge &\nCapabilities"),
    "RISK": (0.0, -1.35, "Risk"),
    "INCIDENT DETECTION AND RESPONSE": (-3.15, -1.80, "Incident Detection\n& Response"),
    "PROGRAM": (3.15, -1.80, "Program"),
    "LEGAL AND REGULATORY FRAMEWORK": (-2.25, -4.65, "Legal & Regulatory\nFramework"),
    "ASSET, CHANGE, AND CONFIGURATION": (0.0, -5.05, "Asset, Change &\nConfiguration"),
    "WORKFORCE": (2.25, -4.65, "Workforce"),
}

stats_venn = {
    dom: (
        int(global_false_positives.get(dom, 0)),
        int(global_far_miss.get(dom, 0)),
        int(global_near_miss.get(dom, 0)),
    )
    for dom in LAYOUT_DOMINIOS_AIM
}

rank_fp_venn = {
    d: pos
    for pos, d in enumerate(
        sorted(LAYOUT_DOMINIOS_AIM.keys(), key=lambda k: (-stats_venn[k][0], -stats_venn[k][2], k)),
        1,
    )
}
rank_far_venn = {
    d: pos
    for pos, d in enumerate(
        sorted(LAYOUT_DOMINIOS_AIM.keys(), key=lambda k: (-stats_venn[k][1], -stats_venn[k][2], k)),
        1,
    )
}

max_fp_venn = max(max(v[0] for v in stats_venn.values()), 1)
max_far_venn = max(max(v[1] for v in stats_venn.values()), 1)
cmap_fp_venn = plt.get_cmap("YlGn")
cmap_far_venn = plt.get_cmap("YlOrRd")
norm_fp_venn = mcolors.Normalize(vmin=0, vmax=max_fp_venn)
norm_far_venn = mcolors.Normalize(vmin=0, vmax=max_far_venn)

fig_venn, ax_venn = plt.subplots(figsize=(12.2, 11.2), dpi=180)
fig_venn.patch.set_facecolor("#FFF9FB")
ax_venn.set_facecolor("#FFF9FB")
ax_venn.set_xlim(-6.6, 6.6)
ax_venn.set_ylim(-7.45, 5.55)
ax_venn.set_aspect("equal")
ax_venn.axis("off")
fig_venn.subplots_adjust(left=0.02, right=0.98, top=0.91, bottom=0.11)

fig_venn.text(
    0.5, 0.952,
    "Left Semicircle (Greens) = False Positives (Count | Rank #)   •   "
    "Right Semicircle (Reds) = Far-Miss (XF | Rank #)",
    ha="center", va="center", fontsize=10.8, fontweight="bold", color="#6D3B47",
    bbox=dict(boxstyle="round,pad=0.42", facecolor="#FFFFFF", edgecolor="#F48FB1", lw=1.2),
)

for cx, cy, radio, c_fill, c_edge, alfa in [
    (-2.05, 0.95, 4.35, "#26A69A", "#00897B", 0.14),
    (2.05, 0.95, 4.35, "#5C6BC0", "#3949AB", 0.14),
    (0.0, -2.25, 4.65, "#FFA726", "#FB8C00", 0.15),
]:
    ax_venn.add_patch(patches.Circle((cx, cy), radio, facecolor=c_fill, edgecolor="none", alpha=alfa, zorder=1))
    ax_venn.add_patch(patches.Circle((cx, cy), radio, facecolor="none", edgecolor=c_edge, linewidth=2.0, alpha=0.85, zorder=2))

for px, py, txt_pilar, c_txt, c_brd in [
    (-5.1, 4.45, "AWARENESS", "#00695C", "#00897B"),
    (5.0, 4.45, "INFRASTRUCTURE", "#283593", "#3949AB"),
    (0.0, -7.05, "MANAGEMENT", "#37474F", "#FB8C00"),
]:
    ax_venn.text(
        px, py, txt_pilar, ha="center", va="center", fontsize=12.4, fontweight="bold", color=c_txt, zorder=10,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFFFFF", edgecolor=c_brd, linewidth=1.6),
    )

r_nodo = 0.66
for dom_k, (vx, vy, lbl_dom) in LAYOUT_DOMINIOS_AIM.items():
    fp_c, far_c, near_c = stats_venn[dom_k]
    rk_fp, rk_far = rank_fp_venn[dom_k], rank_far_venn[dom_k]
    rgba_l, rgba_r = cmap_fp_venn(norm_fp_venn(fp_c)), cmap_far_venn(norm_far_venn(far_c))

    ax_venn.add_patch(patches.Wedge((vx, vy), r_nodo, 90, 270, facecolor=rgba_l, edgecolor="#263238", linewidth=1.1, zorder=5))
    ax_venn.add_patch(patches.Wedge((vx, vy), r_nodo, -90, 90, facecolor=rgba_r, edgecolor="#263238", linewidth=1.1, zorder=5))

    txt_l = "#FFFFFF" if (0.299 * rgba_l[0] + 0.587 * rgba_l[1] + 0.114 * rgba_l[2]) < 0.52 else "#1E293B"
    txt_r = "#FFFFFF" if (0.299 * rgba_r[0] + 0.587 * rgba_r[1] + 0.114 * rgba_r[2]) < 0.52 else "#1E293B"

    # Textos DENTRO de los semicírculos izquierdo (verde) y derecho (rojo/amarillo)
    ax_venn.text(vx - r_nodo * 0.45, vy + 0.14, f"{fp_c}", ha="center", va="center", fontsize=11.0, fontweight="bold", color=txt_l, zorder=6)
    ax_venn.text(vx - r_nodo * 0.45, vy - 0.19, f"#{rk_fp}", ha="center", va="center", fontsize=8.6, fontweight="bold", color=txt_l, zorder=6)
    ax_venn.text(vx + r_nodo * 0.45, vy + 0.14, f"{far_c}F", ha="center", va="center", fontsize=11.0, fontweight="bold", color=txt_r, zorder=6)
    ax_venn.text(vx + r_nodo * 0.45, vy - 0.19, f"#{rk_far}", ha="center", va="center", fontsize=8.6, fontweight="bold", color=txt_r, zorder=6)

    # Título del dominio ENCIMA del círculo (sin recuadro debajo)
    ax_venn.text(vx, vy + r_nodo + 0.34, lbl_dom, ha="center", va="center", fontsize=9.6, fontweight="bold", color="#1E293B", linespacing=1.12, zorder=7)

cax_l = fig_venn.add_axes([0.07, 0.055, 0.40, 0.020])
cb_l = fig_venn.colorbar(cm.ScalarMappable(norm=norm_fp_venn, cmap=cmap_fp_venn), cax=cax_l, orientation="horizontal")
cb_l.ax.tick_params(labelsize=8.5, colors="#334155")
cb_l.set_label("Left Semicircle: Systemic False Positives (Intruders in 2N)", fontsize=8.8, fontweight="bold", color="#1E293B")

cax_r = fig_venn.add_axes([0.53, 0.055, 0.40, 0.020])
cb_r = fig_venn.colorbar(cm.ScalarMappable(norm=norm_far_venn, cmap=cmap_far_venn), cax=cax_r, orientation="horizontal")
cb_r.ax.tick_params(labelsize=8.5, colors="#334155")
cb_r.set_label("Right Semicircle: Far-Miss Severity (Critical Expulsions)", fontsize=8.8, fontweight="bold", color="#1E293B")

buf_venn = io.BytesIO()
fig_venn.savefig(buf_venn, format="png", dpi=180, bbox_inches="tight", facecolor=fig_venn.get_facecolor())
# Exportación independiente en alta resolución
fig_venn.savefig(
    output_path(FIGURES_DIR, "6_Error_Mixed_Committee_K5.png"),
    format="png",
    dpi=DPI_QUALITY,
    bbox_inches="tight",
    facecolor=fig_venn.get_facecolor(),
)
plt.close(fig_venn)
venn_b64 = base64.b64encode(buf_venn.getvalue()).decode("utf-8")

html_report = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Error Analysis Bias (Mixed Committee K=5)</title>
    <style>
        body {{ 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
            background-color: #FFF0F5;
            padding: 30px; 
            color: #4A1525; 
        }}
        h2 {{ 
            color: #B03060;
            text-align: center; 
            font-size: 2.2em; 
            margin-bottom: 5px; 
            letter-spacing: 0.5px;
        }}
        .summary {{ 
            background-color: #B03060;
            color: white; 
            padding: 20px; 
            border-radius: 8px; 
            text-align: center; 
            margin-bottom: 20px; 
            font-size: 1.2em; 
            box-shadow: 0 4px 10px rgba(176, 48, 96, 0.22);
        }}
        .time-badge {{ 
            font-size: 0.85em; 
            color: #FADADD; 
            margin-top: 5px; 
            display: block; 
            font-style: italic;
        }}
        .grid {{ display: flex; gap: 20px; margin-bottom: 30px; }}
        .card {{ 
            flex: 1; 
            background: white; 
            padding: 25px; 
            border-radius: 8px; 
            box-shadow: 0 4px 15px rgba(176, 48, 96, 0.08); 
        }}
        h3 {{ margin-top: 0; border-bottom: 2px solid #F8D7E0; padding-bottom: 10px; }}
        table {{ 
            width: 100%; 
            border-collapse: collapse; 
            background: white; 
            box-shadow: 0 4px 15px rgba(176, 48, 96, 0.08); 
            border-radius: 8px;
            overflow: hidden;
        }}
        th {{ 
            background-color: #DB7093;
            color: white; 
            padding: 14px; 
            text-align: left; 
            position: sticky; 
            top: 0; 
        }}
        td {{ 
            padding: 12px; 
            border-bottom: 1px solid #F8D7E0; 
            vertical-align: top; 
            text-align: center;
        }}
        tbody tr:nth-child(odd) {{ background-color: #ffffff; }}
        tbody tr:nth-child(even) {{ background-color: #FFF7FA; }}
        tbody tr:hover {{ background-color: #FCE4EC; }}
        .legend {{ 
            background-color: #ffffff; 
            padding: 20px; 
            border-radius: 8px; 
            box-shadow: 0 4px 15px rgba(176, 48, 96, 0.08); 
            margin-bottom: 20px; 
            font-size: 1.05em; 
            color: #4A1525; 
            line-height: 1.6;
            border-left: 5px solid #C2185B;
        }}
    </style>
</head>
<body>
    <h2>Error Analysis Bias (Mixed Committee K=5)</h2>
    <div class="summary">
        <b>Committee Accuracy:</b> Max Fold: <b>{accuracy_max:.4f}%</b> | Min Fold: <b>{accuracy_min:.4f}%</b> | Mean: <b>{accuracy_mean:.4f}%</b><br>
        Total Controls Analyzed: <b>{total_valid}</b> | Perfect Match @ 2N: <b>{successful_matches}</b> | Failed (Outside 2N): <b>{total_valid - successful_matches}</b>
        <span class="time-badge">Execution Time: {execution_time_str}</span>
    </div>

    <div class="card" style="border-top: 4px solid #C2185B; margin-bottom: 30px;">
        <h3 style="color: #880E4F;">Ensemble Configuration (K=5)</h3>
        <ul style="color: #4A1525; line-height: 1.4; list-style-type: square;">
            {html_model_config}
        </ul>
    </div>

    {html_timing_breakdown}

    <div class="grid" style="align-items: stretch; gap: 16px;">
        <div class="card" style="flex: 2.35; min-width: 315px; border-top: 4px solid #DB7093; padding: 18px; display: flex; flex-direction: column;">
            <h3 style="color: #AD1457; font-size: 1.24em; line-height: 1.3; margin-bottom: 14px;">Systemic False Positives<br><span style="font-size: 0.92em;">(All Intruders)</span></h3>
            <ul style="color: #4A1525; font-size: 0.88em; padding-left: 18px; margin: 0; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 8px;">{html_top_false_positives}</ul>
        </div>
        <div class="card" style="flex: 7.3; border-top: 4px solid #B03060; display: flex; flex-direction: column; justify-content: center; align-items: center; padding: 12px;">
            <h3 style="color: #B03060; width: 100%; text-align: center; margin-bottom: 10px;">AIM Triad Structural Error Map — Mixed Committee K=5</h3>
            <img src="data:image/png;base64,{venn_b64}" alt="AIM Triad Structural Error Mapping" style="width: 100%; max-width: 100%; height: auto; border-radius: 6px; border: 1px solid #F8D7E0;">
        </div>
        <div class="card" style="flex: 2.35; min-width: 315px; border-top: 4px solid #880E4F; padding: 18px; display: flex; flex-direction: column;">
            <h3 style="color: #880E4F; font-size: 1.24em; line-height: 1.3; margin-bottom: 14px;">Systemic False Negatives<br><span style="font-size: 0.92em;">(All Expelled)</span></h3>
            <ul style="color: #4A1525; font-size: 0.88em; padding-left: 18px; margin: 0; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 8px;">{html_top_false_negatives}</ul>
        </div>
    </div>

    <div class="legend">
        <b style="color: #880E4F; font-size: 1.1em;">Diagnostic Framework & Tactical Severity:</b> This report classifies the ensemble's errors to define the domains for tactical optimization. A <b>False Positive</b> is an "intruder" domain that saturates the 2N window; high frequencies here indicate the need for a <i>Penalty</i>. A <b>False Negative</b> is the expulsion of a legitimate domain. To evaluate the model's blindness, we divide the severity: a <span style='background-color:#FCE4EC; color:#880E4F; border:1px solid #F48FB1; padding:1px 6px; border-radius:4px; font-weight:bold;'>Near-Miss</span> means the domain landed in the upper half of the remaining positions (close to entering the window), while a <span style='background-color:#6A1B9A; color:#FFFFFF; border:1px solid #4A148C; padding:1px 6px; border-radius:4px; font-weight:bold;'>Far-Miss</span> occurs when it is thrown to the absolute bottom of the ranking. Domains with a high concentration of <i>Far-Misses</i> evidence a critical structural bias and are priority candidates for <i>Boosting</i>.
    </div>

    <table>
        <thead>
            <tr>
                <th style="width: 10%; text-align: center;">Control ID</th>
                <th style="width: 7%; text-align: center;">Metric Bounds</th>
                <th style="width: 18%;">Ground Truth (Expected)</th>
                <th style="width: 29%;">Full 13-Domain Ranking (Score %)</th>
                <th style="width: 18%;">False Positives inside 2N (Rank)</th>
                <th style="width: 18%;">False Negatives outside 2N (Rank & Severity)</th>
            </tr>
        </thead>
        <tbody>
            {html_diagnostic_rows}
        </tbody>
    </table>
</body>
</html>
"""

html_out = output_path(AUDITS_DIR, "6_Error_Analysis_Bias_K5.html")
with open(html_out, "w", encoding="utf-8") as f:
    f.write(html_report)

print("HTML diagnostic report ('6_Error_Analysis_Bias_K5.html') generated successfully.")


# ==============================================================================
# 6. BENCHMARK OMNIBUS: LAS 12 MÉTRICAS DEL PAPER + 14 MÉTRICAS MODERNAS
# ==============================================================================
print("\n" + "=" * 88)
print(" EJECUTANDO BENCHMARK OMNIBUS (26 MÉTRICAS MULTI-ETIQUETA) PARA EL COMITÉ K=5")
print("=" * 88)

Y_true_all = np.zeros((total_controls, total_domains), dtype=int)
Z_pred_2N = np.zeros((total_controls, total_domains), dtype=int)
Z_pred_1N = np.zeros((total_controls, total_domains), dtype=int)
Z_pred_th = (base_matrix >= 0.5).astype(int)

valid_rows = []
for i, id_c in enumerate(test_ids):
    gt = c2m2_ground_truth.get(id_c, [])
    if not gt:
        continue
    valid_rows.append(i)
    for dom in gt:
        if dom in domain_names_list:
            Y_true_all[i, domain_names_list.index(dom)] = 1

    N_size = len(gt)
    ranked_idxs = np.argsort(base_matrix[i])[::-1]

    Z_pred_2N[i, ranked_idxs[: N_size * 2]] = 1
    Z_pred_1N[i, ranked_idxs[:N_size]] = 1

    if np.sum(Z_pred_th[i]) == 0:
        Z_pred_th[i, ranked_idxs[0]] = 1

Y_true = Y_true_all[valid_rows]
S_mat = base_matrix[valid_rows]
Z_2N = Z_pred_2N[valid_rows]
Z_1N = Z_pred_1N[valid_rows]
Z_TH = Z_pred_th[valid_rows]

# ------------------------------------------------------------------------------
# BLOQUE A: MÉTRICAS PURAS DE RANKING Y CURVAS CONTINUAS
# ------------------------------------------------------------------------------
lrap_val = label_ranking_average_precision_score(Y_true, S_mat)
cov_err = coverage_error(Y_true, S_mat)
ideal_cov = np.mean(np.sum(Y_true, axis=1))
rank_loss = label_ranking_loss(Y_true, S_mat)

top1_preds = np.argmax(S_mat, axis=1)
one_error = np.mean([Y_true[r, top1_preds[r]] == 0 for r in range(len(Y_true))])

ndcg_all = ndcg_score(Y_true, S_mat)
ndcg_k3 = ndcg_score(Y_true, S_mat, k=3)
ndcg_k5 = ndcg_score(Y_true, S_mat, k=5)

roc_auc_micro = roc_auc_score(Y_true, S_mat, average="micro")
roc_auc_macro = roc_auc_score(Y_true, S_mat, average="macro")
roc_auc_weighted = roc_auc_score(Y_true, S_mat, average="weighted")

pr_auc_micro = average_precision_score(Y_true, S_mat, average="micro")
pr_auc_macro = average_precision_score(Y_true, S_mat, average="macro")
pr_auc_weighted = average_precision_score(Y_true, S_mat, average="weighted")

df_ranking = pd.DataFrame(
    [
        {"Familia": "Paper MAEB 2015 (Ranking)", "Métrica": "Average Precision (LRAP) (↑)", "Valor Comité K=5": f"{lrap_val:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Paper MAEB 2015 (Curvas)", "Métrica": "ROC-AUC Micro (↑)", "Valor Comité K=5": f"{roc_auc_micro:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Ranking)", "Métrica": "One-Error (Top-1 Fallido) (↓)", "Valor Comité K=5": f"{one_error:.4f}", "Referencia Ideal": "0.0000"},
        {"Familia": "Moderna (Ranking)", "Métrica": "Ranking Loss (Pares Invertidos) (↓)", "Valor Comité K=5": f"{rank_loss:.4f}", "Referencia Ideal": "0.0000"},
        {"Familia": "Moderna (Ranking)", "Métrica": "Coverage Error (Profundidad Media) (↓)", "Valor Comité K=5": f"{cov_err:.4f}", "Referencia Ideal": f"{ideal_cov:.4f} (Card. Media)"},
        {"Familia": "Moderna (Info. Retrieval)", "Métrica": "nDCG Global (Todos los dominios) (↑)", "Valor Comité K=5": f"{ndcg_all:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Info. Retrieval)", "Métrica": "nDCG @ K=3 (↑)", "Valor Comité K=5": f"{ndcg_k3:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Info. Retrieval)", "Métrica": "nDCG @ K=5 (↑)", "Valor Comité K=5": f"{ndcg_k5:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Curvas ROC)", "Métrica": "ROC-AUC Macro (↑)", "Valor Comité K=5": f"{roc_auc_macro:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Curvas ROC)", "Métrica": "ROC-AUC Weighted (↑)", "Valor Comité K=5": f"{roc_auc_weighted:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Curvas PR / mAP)", "Métrica": "PR-AUC Micro (↑)", "Valor Comité K=5": f"{pr_auc_micro:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Curvas PR / mAP)", "Métrica": "PR-AUC Macro (mAP) (↑)", "Valor Comité K=5": f"{pr_auc_macro:.4f}", "Referencia Ideal": "1.0000"},
        {"Familia": "Moderna (Curvas PR / mAP)", "Métrica": "PR-AUC Weighted (↑)", "Valor Comité K=5": f"{pr_auc_weighted:.4f}", "Referencia Ideal": "1.0000"},
    ]
)

print("\n--- PARTE 1: MÉTRICAS DE RANKING Y CURVAS (SOBRE LA MATRIZ CONTINUA SIN CORTE) ---")
print(df_ranking.to_string(index=False))


# ------------------------------------------------------------------------------
# BLOQUE B: MÉTRICAS DE BIPARTICIÓN (EVALUADAS EN TOP-2N, TOP-1N Y UMBRAL 0.5)
# ------------------------------------------------------------------------------
def evaluar_biparticion_completa(y_true, y_pred):
    mcm = multilabel_confusion_matrix(y_true, y_pred)
    tn, fp, fn, tp = mcm[:, 0, 0], mcm[:, 0, 1], mcm[:, 1, 0], mcm[:, 1, 1]

    cov_match = np.mean(
        [
            set(np.where(y_true[r] == 1)[0]).issubset(set(np.where(y_pred[r] == 1)[0]))
            for r in range(len(y_true))
        ]
    )

    # 5-Fold Macro-Average de la Métrica Propia (76.1463% oficial en K=5)
    kf_tmp = KFold(n_splits=5, shuffle=True, random_state=random_state)
    fold_covs = []
    for _, te_idx in kf_tmp.split(y_true):
        f_m = [
            set(np.where(y_true[r] == 1)[0]).issubset(set(np.where(y_pred[r] == 1)[0]))
            for r in te_idx
        ]
        fold_covs.append(np.mean(f_m))
    cov_match_kfold = np.mean(fold_covs)

    h_loss = hamming_loss(y_true, y_pred)
    sub_acc = accuracy_score(y_true, y_pred)
    jac_samples = jaccard_score(y_true, y_pred, average="samples", zero_division=0)
    rec_samples = recall_score(y_true, y_pred, average="samples", zero_division=0)
    pre_samples = precision_score(y_true, y_pred, average="samples", zero_division=0)
    f1_samples = f1_score(y_true, y_pred, average="samples", zero_division=0)

    rec_micro = recall_score(y_true, y_pred, average="micro", zero_division=0)
    pre_micro = precision_score(y_true, y_pred, average="micro", zero_division=0)
    f1_micro = f1_score(y_true, y_pred, average="micro", zero_division=0)
    spec_micro = np.sum(tn) / (np.sum(tn) + np.sum(fp))
    jac_micro = jaccard_score(y_true, y_pred, average="micro", zero_division=0)

    rec_macro = recall_score(y_true, y_pred, average="macro", zero_division=0)
    pre_macro = precision_score(y_true, y_pred, average="macro", zero_division=0)
    f1_macro_paper = (
        (2 * pre_macro * rec_macro) / (pre_macro + rec_macro)
        if (pre_macro + rec_macro) > 0
        else 0.0
    )
    f1_macro_sk = f1_score(y_true, y_pred, average="macro", zero_division=0)
    spec_macro = np.mean(
        np.divide(tn, tn + fp, out=np.zeros_like(tn, dtype=float), where=(tn + fp) != 0)
    )
    jac_macro = jaccard_score(y_true, y_pred, average="macro", zero_division=0)

    f1_weighted = f1_score(y_true, y_pred, average="weighted", zero_division=0)
    mcc_per_dom = [matthews_corrcoef(y_true[:, j], y_pred[:, j]) for j in range(y_true.shape[1])]
    mcc_macro = np.mean(mcc_per_dom)

    return {
        "★ TESIS: Coverage Accuracy (5-Fold Mean) (↑)": cov_match_kfold,
        "★ TESIS: Coverage Accuracy (Global) (↑)": cov_match,
        "[Ejemplos - Paper] Hamming Loss (↓)": h_loss,
        "[Ejemplos - Paper] Subset Accuracy (Z=Y) (↑)": sub_acc,
        "[Ejemplos - Mod.] Jaccard Accuracy (IoU) (↑)": jac_samples,
        "[Ejemplos - Mod.] Recall Samples (↑)": rec_samples,
        "[Ejemplos - Mod.] Precision Samples (↑)": pre_samples,
        "[Ejemplos - Mod.] F1-Score Samples (↑)": f1_samples,
        "[Etiquetas - Paper] Recall Micro (↑)": rec_micro,
        "[Etiquetas - Paper] Precision Micro (↑)": pre_micro,
        "[Etiquetas - Paper] F-measure Micro (↑)": f1_micro,
        "[Etiquetas - Paper] Specificity Micro (↑)": spec_micro,
        "[Etiquetas - Mod.] Jaccard Micro (↑)": jac_micro,
        "[Etiquetas - Paper] Recall Macro (↑)": rec_macro,
        "[Etiquetas - Paper] Precision Macro (↑)": pre_macro,
        "[Etiquetas - Paper] F-measure Macro (Paper)(↑)": f1_macro_paper,
        "[Etiquetas - Mod.] F1-Score Macro (Sklearn)(↑)": f1_macro_sk,
        "[Etiquetas - Paper] Specificity Macro (↑)": spec_macro,
        "[Etiquetas - Mod.] Jaccard Macro (↑)": jac_macro,
        "[Etiquetas - Mod.] F1-Score Weighted (↑)": f1_weighted,
        "[Etiquetas - Mod.] Matthews Corr. (MCC) (↑)": mcc_macro,
    }, mcm


b_2N, mcm_2N = evaluar_biparticion_completa(Y_true, Z_2N)
b_1N, mcm_1N = evaluar_biparticion_completa(Y_true, Z_1N)
b_TH, mcm_TH = evaluar_biparticion_completa(Y_true, Z_TH)

df_biparticion = pd.DataFrame(
    {
        "Métrica de Bipartición": list(b_2N.keys()),
        "Corte Top-2N (Cobertura)": [f"{v:.4f}" for v in b_2N.values()],
        "Corte Top-1N (Exact Card.)": [f"{v:.4f}" for v in b_1N.values()],
        "Corte Umbral >= 0.5": [f"{v:.4f}" for v in b_TH.values()],
    }
)

print("\nPARTE 2: MÉTRICAS DE BIPARTICIÓN EN 3 REGÍMENES DE CORTE")
print(df_biparticion.to_string(index=False))


# ------------------------------------------------------------------------------
# BLOQUE C: DESGLOSE DE MATRICES DE CONFUSIÓN 2x2 POR DOMINIO (TOP-2N vs TOP-1N)
# ------------------------------------------------------------------------------
rows_dom = []
for j, dom in enumerate(domain_names_list):
    tn2, fp2, fn2, tp2 = mcm_2N[j].ravel()
    tn1, fp1, fn1, tp1 = mcm_1N[j].ravel()

    rec2 = tp2 / (tp2 + fn2) if (tp2 + fn2) > 0 else 0.0
    pre2 = tp2 / (tp2 + fp2) if (tp2 + fp2) > 0 else 0.0
    f1_2 = (2 * pre2 * rec2) / (pre2 + rec2) if (pre2 + rec2) > 0 else 0.0

    rec1 = tp1 / (tp1 + fn1) if (tp1 + fn1) > 0 else 0.0
    pre1 = tp1 / (tp1 + fp1) if (tp1 + fp1) > 0 else 0.0
    f1_1 = (2 * pre1 * rec1) / (pre1 + rec1) if (pre1 + rec1) > 0 else 0.0

    auc_d = roc_auc_score(Y_true[:, j], S_mat[:, j])

    rows_dom.append(
        {
            "Dominio C2M2": dom,
            "Soporte": tp2 + fn2,
            "TP(2N)": tp2,
            "FP(2N)": fp2,
            "FN(2N)": fn2,
            "TN(2N)": tn2,
            "Recall(2N)": round(rec2, 4),
            "F1(2N)": round(f1_2, 4),
            "TP(1N)": tp1,
            "FP(1N)": fp1,
            "FN(1N)": fn1,
            "Prec=Rec=F1(1N)": round(f1_1, 4),
            "ROC-AUC": round(auc_d, 4),
        }
    )

df_dominios = pd.DataFrame(rows_dom)
print("\n--- PARTE 3: MATRICES DE CONFUSIÓN 2x2 POR DOMINIO (TOP-2N Y TOP-1N) ---")
print(df_dominios.to_string(index=False))

excel_out = output_path(METRICS_DIR, "6_Omnibus_26_MultiLabel_Metrics_K5.xlsx")
with pd.ExcelWriter(excel_out) as writer:
    df_ranking.to_excel(writer, sheet_name="1_Ranking_y_Curvas", index=False)
    df_biparticion.to_excel(writer, sheet_name="2_Biparticion_Comparada", index=False)
    df_dominios.to_excel(writer, sheet_name="3_Matrices_Confusion_13Dom", index=False)

print(f"\n¡Benchmark completo exportado exitosamente a '{excel_out}'!")