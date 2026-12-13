# 3_hybrid_boosting_tournament.py
#last version: 08 dec 18:00

"""
================================================================================
DOCUMENTACIÓN DE REPRODUCIBILIDAD, ARQUITECTURA PARALELA Y GESTIÓN DE MEMORIA
================================================================================
1. DETERMINISMO Y ARQUITECTURA DE PARALELISMO HÍBRIDO (N_HILOS vs. WORKERS):
   Este torneo garantiza reproducibilidad bit a bit en CPU mediante semilla fija
   (random_state = 42), KFold determinista, TPESampler sembrado y separación estricta
   de dos niveles de concurrencia:
   - Paralelismo intra-modelo (N_HILOS = 1): Controla los hilos internos de álgebra
     lineal (OMP, OpenBLAS, MKL, NumExpr, PyTorch) y de construcción de árboles. Se
     mantiene en 1 para evitar el no-determinismo de punto flotante en reducciones
     paralelas dentro de un mismo modelo.
   - Paralelismo inter-dominio (N_WORKERS_DOMINIOS = 4): Aplicado exclusivamente a
     MultiOutputClassifier para entrenar en paralelo 4 de los 13 clasificadores
     binarios independientes (uno por dominio AIM), usando 1 hilo por trabajador.
     Como los 13 dominios son matemáticamente independientes entre sí, este esquema
     reduce el tiempo de ejecución sin alterar ningún resultado.
   - Perfil esperado de uso de CPU:
     * 1 núcleo activo: CatBoost (MultiCrossEntropy nativo), TabNet (MultiTask
       nativo), NGBoost (forzado a 1 worker por estabilidad de memoria), TF-IDF y
       pasos de sugerencia de Optuna.
     * 4 núcleos activos: XGBoost, LightGBM, ExtraTrees e HistGradient durante el
       ajuste paralelo de sus 13 clasificadores binarios.

2. GESTIÓN EXPLÍCITA DE MEMORIA RAM (TABNET Y OPTUNA):
   - Dado que TabNet (basado en PyTorch) instancia redes y matrices densas en cada
     trial de búsqueda de hiperparámetros, retener referencias temporales entre
     iteraciones puede elevar innecesariamente el consumo de memoria RAM.
   - Para mantener una huella de memoria estable en cualquier entorno de ejecución
     sin alterar hiperparámetros, semillas ni pesos, se fuerza la liberación explícita
     de objetos temporales (del model, preds + gc.collect()) al cierre de cada trial
     dentro de objective(trial) y al finalizar cada pliegue (fold).
================================================================================
"""

import os
import gc
# ==========================================
# 0. CONTROL DE RECURSOS GLOBALES
# ==========================================
N_HILOS = 1  # Dejar estrictamente en 1 para determinismo bit a bit dentro de cada modelo
N_WORKERS_DOMINIOS = 4  # Procesos paralelos sobre los 13 dominios independientes 
SOLO_GRAFICOS = True  # Cambiar a True para regenerar gráficos al instante desde el CSV sin re-entrenar
DPI_GRAFICOS = 800     # Resolución de exportación para las figuras (800 DPI)

os.environ["OMP_NUM_THREADS"] = str(N_HILOS)
os.environ["OPENBLAS_NUM_THREADS"] = str(N_HILOS)
os.environ["MKL_NUM_THREADS"] = str(N_HILOS)
os.environ["VECLIB_MAXIMUM_THREADS"] = str(N_HILOS)
os.environ["NUMEXPR_NUM_THREADS"] = str(N_HILOS)

import optuna
import pandas as pd
import numpy as np
import time
import datetime
import glob
import importlib.util
import matplotlib.pyplot as plt
import seaborn as sns
import copy
import sys

from catboost import CatBoostClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.ensemble import ExtraTreesClassifier, HistGradientBoostingClassifier
from ngboost import NGBClassifier
import torch
from pytorch_tabnet.multitask import TabNetMultiTaskClassifier
torch.set_num_threads(N_HILOS)

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.multioutput import MultiOutputClassifier
from sklearn.metrics import label_ranking_average_precision_score, label_ranking_loss, hamming_loss
from sklearn.model_selection import KFold
from sklearn.preprocessing import MultiLabelBinarizer

# Permite importar datos.py desde cualquier directorio de trabajo.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))

from output_paths import (
    AUDITS_DIR,
    CATBOOST_LOG_DIR,
    DATA_DIR,
    FIGURES_DIR,
    METRICS_DIR,
    ensure_output_dirs,
    output_path,
)

ensure_output_dirs()

# Parche estructural para compatibilidad estricta con Scikit-Learn (NGBoost)
class CustomNGB(NGBClassifier):
    def fit(self, X, y, **kwargs):
        super().fit(X, y, **kwargs)
        self.classes_ = np.unique(y)
        return self

optuna.logging.set_verbosity(optuna.logging.WARNING)

print("\n\n STARTING VERSION FULL: 1 core, 10*params Optuna , 356 controls\n\n")

# ==========================================
# 1. CARGA DE DATOS Y DICCIONARIOS
# ==========================================
print("Importing data from datos.py...")
try:
    from datos import raw_descripcion_c2m2, descripcion_c2m2_ofuscada_temp, base_dominios_ampliados, c2m2_ground_truth
    from configuration import (MODELS_PHASE_2, OPTUNA_BASE_TRIALS, random_state,
                               build_optuna_catboost, build_optuna_xgboost, 
                               build_optuna_lightgbm, build_optuna_extratrees, 
                               build_optuna_histgradient, build_optuna_ngboost, 
                               build_optuna_tabnet)
    import random
    random.seed(random_state)
    np.random.seed(random_state)
    print("Data imported successfully.")
except ImportError as e:
    print(f"ERROR: datos.py not found: {e}")
    exit()

print("Loading Data Augmentation dictionary...")
diccionarios_sinteticos = {}

archivo_sintetico = output_path(DATA_DIR, "datos_sinteticos_backtranslation.py")

if os.path.exists(archivo_sintetico):
    spec = importlib.util.spec_from_file_location("module.name", archivo_sintetico)
    modulo_sintetico = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo_sintetico)
    diccionarios_sinteticos["backtranslation"] = modulo_sintetico.diccionario_sintetico
    print("Synthetic dictionary 'backtranslation' loaded successfully.")
else:
    print(f"WARNING: File '{archivo_sintetico}' not found.")

# ==========================================
# 2. CONFIGURACIÓN DEL TORNEO
# ==========================================

models_registry = MODELS_PHASE_2


test_ids = sorted(list(raw_descripcion_c2m2.keys()))
##################################################################################
# --- INICIO MODO PRUEBA ACOTADA (Cambiar a False o borrar para corrida final) ---
##################################################################################
MODO_PRUEBA_ACOTADA = False
if MODO_PRUEBA_ACOTADA:
    ids_seleccionados = set()
    for dom in sorted(base_dominios_ampliados.keys()):
        candidatos = [cid for cid in test_ids if dom in c2m2_ground_truth.get(cid, [])]
        ids_seleccionados.update(candidatos[:6])
    test_ids = sorted(ids_seleccionados)
    OPTUNA_BASE_TRIALS = 2
    print(f"EL MODO PRUEBA ACOTADA ESTA ACTIVO: {len(test_ids)} controles seleccionados, OPTUNA_BASE_TRIALS={OPTUNA_BASE_TRIALS}")
##################################################################################
# --- FIN MODO PRUEBA ACOTADA ---
##################################################################################

definition_to_name_map = {v: k for k, v in base_dominios_ampliados.items()}
lista_definiciones_texto = list(base_dominios_ampliados.values())
lista_nombres_dominios = [definition_to_name_map[d] for d in lista_definiciones_texto]
mlb = MultiLabelBinarizer(classes=lista_nombres_dominios)

# PREPARACIÓN DUAL DE TEXTOS
def preprocesar_textos(diccionario):
    textos = {}
    for id_acc, cont in diccionario.items():
        titulo = cont.get("titulo", "") if cont.get("titulo") else ""
        aclaracion = cont.get("aclaracion", "") if cont.get("aclaracion") else ""
        textos[id_acc] = f"{titulo.strip()}\n\n{aclaracion.strip()}".strip() if aclaracion.strip() else titulo.strip()
    return textos

dict_original = preprocesar_textos(raw_descripcion_c2m2)
dict_ofuscado = preprocesar_textos(descripcion_c2m2_ofuscada_temp)

def format_duration(seconds): return str(datetime.timedelta(seconds=int(seconds)))


def generate_html_cell(id_ctrl, ranked_labels, ranked_scores):
    verdades = c2m2_ground_truth.get(id_ctrl, [])
    n = len(verdades)
    limit = n * 2 
    
    top_preds_names = [definition_to_name_map.get(lbl, lbl) for lbl in ranked_labels[:limit]]
    is_perfect = set(verdades).issubset(set(top_preds_names)) and (n > 0)
    
    html_lines = []
    for i, label in enumerate(ranked_labels):
        score = ranked_scores[i]
        domain_name = definition_to_name_map.get(label, label)
        is_hit = domain_name in verdades
        in_zone = i < limit
        
        if in_zone:
            # Verde Hit y Fondo Verde Claro
            weight, icon, color, bg = ("bold", "✅", "#33691e", "#dcedc8") if is_hit else ("bold", "⬜", "#558b2f", "#fff")
        else:
            weight, bg = "normal", "transparent"
            # Verde Medio para advertencias
            icon, color = ("⚠️", "#8bc34a") if is_hit else ("▪️", "#757575")
            if is_hit: weight = "bold"

        line = f"<div style='color:{color}; font-weight:{weight}; background-color:{bg}; font-size:0.95em; padding:1px;'>{icon} {i+1}. {domain_name} ({score:.1%})</div>"
        if i == limit - 1: line += f"<div style='border-bottom: 2px dashed #8bc34a; margin:4px 0; text-align:center; font-size:0.7em; color:#8bc34a;'>WINDOW 2N (N={n})</div>"
        html_lines.append(line)
        
    # Badges con Verdes Oscuros y Claros
    badge = "<div style='background:#558b2f; color:white; font-size:0.8em; font-weight:bold; text-align:center; border-radius:3px; margin-bottom:3px;'>★ PERFECT MATCH @ 2N</div>" if is_perfect else "<div style='background:#f1f8e9; color:#558b2f; font-size:0.75em; text-align:center; border-radius:3px; margin-bottom:3px;'>FAIL</div>"
    return badge + "".join(html_lines), is_perfect

# ==========================================
# 3. GENERADOR DE HTML 
# ==========================================

def guardar_html_incremental(titulo_html, dict_textos, audit_res, stats, procesados, runtime, name_file):
    summary_rows = ""
    for m in procesados:
        s = stats[m]
        acc = (s['perfect_matches']/s['total']*100) if s['total']>0 else 0
        lrap_val = label_ranking_average_precision_score(s['y_true'], s['y_score']) if len(s['y_true']) > 0 else 0
        rl_val = label_ranking_loss(s['y_true'], s['y_score']) if len(s['y_true']) > 0 else 0
        t_item = (s['time']/s['total']) if s['total']>0 else 0
        params_html = "<br>".join(s['best_params'])
        summary_rows += f"<tr><td>{m}</td><td>{acc:.2f}%</td><td>{lrap_val:.4f}</td><td>{rl_val:.4f}</td><td>{format_duration(s['time'])}</td><td>{t_item:.4f} sec</td><td style='text-align:left; font-size:0.75em; min-width:900px; white-space: nowrap;'>{params_html}</td></tr>"

    rows_html = ""
    for num, pid in enumerate(test_ids, 1):
        data = audit_res.get(pid, {"HTML_Cols": {}})
        gt = c2m2_ground_truth.get(pid, [])
        texto_formateado = dict_textos[pid].replace('\n', '<br>')
        row = f"<tr><td class='col-num'>{num}</td><td class='col-id' style='font-weight:bold;'>{pid}</td><td class='col-texto'>{texto_formateado}</td>"
        row += f"<td class='col-gt'><b>({len(gt)})</b><br><br>{'<br><br>'.join(gt)}</td>"
        for m in procesados: row += f"<td>{data['HTML_Cols'].get(m, 'Procesando...')}</td>"
        rows_html += row + "</tr>"

    headers = "".join([f"<th class='col-red'>{m}</th>" for m in procesados])

    html_template = f"""<!DOCTYPE html>
    <html><head><meta charset="UTF-8">
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; margin: 20px; background-color: #f9faf4; color: #33691e; }}
        h1 {{ color: #558b2f; border-bottom: 4px solid #8bc34a; padding-bottom: 10px; }}
        .table-wrapper {{ width: 98vw; max-height: 80vh; overflow: auto; border: 1px solid #c5e1a5; background: white; }}
        
        /* CORRECCIÓN CRÍTICA: max-content evita que las columnas se estiren deformes */
        .main-table {{ border-collapse: collapse; min-width: max-content; }}
        
        .main-table th {{ background-color: #8bc34a; color: white; padding: 15px; position: sticky; top: 0; z-index: 10; border-right: 1px solid #558b2f; }}
        .main-table td {{ border: 1px solid #dcedc8; padding: 8px; vertical-align: top; }}
        .main-table tbody tr:nth-child(even) td {{ background-color: #f1f8e9; }}
        .col-num {{ position: sticky; left: 0; z-index: 5; width: 40px; min-width: 40px; border-right: 1px solid #c5e1a5; text-align: center; font-weight: bold; color: #558b2f; }}
        .col-id {{ position: sticky; left: 57px; z-index: 5; width: 80px; min-width: 80px; border-right: 1px solid #c5e1a5; }}
        .col-texto {{ position: sticky; left: 154px; z-index: 5; width: 350px; min-width: 350px; max-width: 350px; font-size: 0.75em; border-right: 1px solid #c5e1a5; text-align: justify; padding-right: 12px; }}
        .col-gt {{ position: sticky; left: 521px; z-index: 5; width: 130px; min-width: 130px; font-size: 0.85em; border-right: 3px solid #558b2f !important; }}
        th.col-num, th.col-id, th.col-texto, th.col-gt {{ z-index: 15; background-color: #8bc34a !important; color: white !important; }}
        th.col-gt {{ border-right: 3px solid #558b2f !important; }}
        .main-table tbody tr:nth-child(odd) > .col-num, .main-table tbody tr:nth-child(odd) > .col-id, .main-table tbody tr:nth-child(odd) > .col-texto, .main-table tbody tr:nth-child(odd) > .col-gt {{ background-color: #ffffff; }}
        .main-table tbody tr:nth-child(even) > .col-num, .main-table tbody tr:nth-child(even) > .col-id, .main-table tbody tr:nth-child(even) > .col-texto, .main-table tbody tr:nth-child(even) > .col-gt {{ background-color: #f1f8e9; }}
        .col-red {{ width: 440px; min-width: 440px; }}
        .sum-table {{ width: 95%; border: 2px solid #558b2f; margin-bottom: 20px; background: white; border-collapse: collapse; }}
        .sum-table th {{ background-color: #558b2f; color: white; padding: 10px; }}
        .sum-table td {{ padding: 8px; border: 1px solid #c5e1a5; text-align: center; }}
    </style></head>
    <body><h1>{titulo_html}</h1>
        <div style="background:#dcedc8; padding:10px; margin-bottom:20px;">⏱️ Current Runtime (Incremental): {format_duration(runtime)}</div>
        <table class="sum-table">
            <thead><tr><th>Model</th><th>Perfect Match @ 2N</th><th>LRAP (↑)</th><th>Ranking Loss (↓)</th><th>Total Time</th><th>Time/Item</th><th>Best Parameters Found</th></tr></thead>
            <tbody>{summary_rows}</tbody>
        </table>
        <div class="table-wrapper">
            <table class="main-table">
                <thead><tr><th class="col-num">N°</th><th class="col-id">ID</th><th class="col-texto">Control Text (Title + Clarification)</th><th class="col-gt">Ground Truth</th>{headers}</tr></thead>
                <tbody>{rows_html}</tbody>
            </table>
        </div>
    </body></html>"""
    with open(name_file, "w", encoding="utf-8") as f: f.write(html_template)
    print(f"    Hot-Save: {name_file}")

# ==========================================
# 4. MOTOR DE TORNEO (K-FOLD)
# ==========================================
kf = KFold(n_splits=5, shuffle=True, random_state=random_state)

def run_tournament(dict_escenario, titulo_escenario, file_escenario):
    print(f"\n======================================")
    print(f"STARTING SCENARIO: {titulo_escenario}")
    print(f"======================================")
    
    df = pd.DataFrame([{'id_ctrl': id_c, 'texto_control': dict_escenario[id_c], 'dominios_objetivo': c2m2_ground_truth.get(id_c, [])} for id_c in test_ids])
    y_bin_global = mlb.fit_transform(df['dominios_objetivo'])
    clases_oficiales = mlb.classes_
    
    # Reinicio forzado de memoria para evitar duplicación de columnas HTML
    audit_results = {id_c: {"HTML_Cols": {}} for id_c in test_ids}
    
    stats_escenario = {}
    for m in models_registry:
        stats_escenario[m['name']] = {
            'total': 0, 'perfect_matches': 0, 'time': 0.0, 
            'y_true': [], 'y_score': [], 'best_params': []
        }
    procesados = []
    start_run = time.time()
    
    for idx, model_cfg in enumerate(models_registry, 1):
        m_name = model_cfg['name']
        algo_name = model_cfg['algo']
        fuente_name = model_cfg['fuente']
        diccionario_actual = diccionarios_sinteticos.get(fuente_name, {})
        
        if algo_name == 'CatBoost': func_build_model = build_optuna_catboost
        elif algo_name == 'XGBoost': func_build_model = build_optuna_xgboost
        elif algo_name == 'LightGBM': func_build_model = build_optuna_lightgbm
        elif algo_name == 'ExtraTrees': func_build_model = build_optuna_extratrees
        elif algo_name == 'HistGradient': func_build_model = build_optuna_histgradient
        elif algo_name == 'NGBoost': func_build_model = build_optuna_ngboost
        elif algo_name == 'TabNet': func_build_model = build_optuna_tabnet

        if algo_name == 'NGBoost':
            num_params = 2
        elif algo_name == 'ExtraTrees':
            num_params = 3
        else:
            num_params = 4
            
        dinamic_trials = OPTUNA_BASE_TRIALS * num_params
        # Ajuste manual a hora de Chile (UTC-3)
        hora_inicio = (datetime.datetime.utcnow() - datetime.timedelta(hours=3)).strftime("%H:%M:%S")
        print(f"\n[ {idx} / {len(models_registry)} ] Training: {m_name} (Optuna Trials: {dinamic_trials}) - Started at: {hora_inicio}")
        start_model = time.time()
        
        y_true_acum = []
        y_score_acum = []
        #mejor_loss_fold = float('inf') # NUEVA 
        
        for fold_idx, (train_index, test_index) in enumerate(kf.split(df)):
            start_fold = time.time()
            X_train_fold = df.iloc[train_index].copy()
            y_train_fold = y_bin_global[train_index].copy()
            X_test_fold = df.iloc[test_index].copy()
            y_test_fold = y_bin_global[test_index].copy()
            
            # INYECCIÓN DE DATOS SINTÉTICOS
            if fuente_name != 'Puro':
                nuevos_X, nuevos_y = [], []
                for i, (_, row) in enumerate(X_train_fold.iterrows()):
                    id_c = row['id_ctrl']
                    if id_c in diccionario_actual:
                        nuevos_X.append({'id_ctrl': f"{id_c}_s", 'texto_control': diccionario_actual[id_c]})
                        nuevos_y.append(y_train_fold[i])
                if nuevos_X:
                    X_train_fold = pd.concat([X_train_fold, pd.DataFrame(nuevos_X)], ignore_index=True)
                    y_train_fold = np.vstack([y_train_fold, np.array(nuevos_y)])

            # VECTORIZACIÓN
            vec = TfidfVectorizer(max_features=25000, ngram_range=(1, 3))
            X_train_fold_model = vec.fit_transform(X_train_fold['texto_control'])
            X_test_fold_model = vec.transform(X_test_fold['texto_control'])

            if algo_name in ['TabNet', 'HistGradient', 'NGBoost']:
                X_train_fold_model = X_train_fold_model.toarray().astype(np.float32)
                X_test_fold_model = X_test_fold_model.toarray().astype(np.float32)

            # OPTIMIZACIÓN OPTUNA 
            def objective(trial):
                if algo_name == 'CatBoost':
                    model = func_build_model(trial, random_state, N_HILOS)
                elif algo_name in ['XGBoost', 'LightGBM', 'ExtraTrees']:
                    model = func_build_model(trial, random_state, N_HILOS, N_WORKERS_DOMINIOS)
                elif algo_name == 'HistGradient':
                    model = func_build_model(trial, random_state, N_WORKERS_DOMINIOS)
                elif algo_name == 'NGBoost':
                    model = func_build_model(trial, random_state, 1)
                else:
                    model = func_build_model(trial, random_state)

                # Ajuste (Fit) y Predicción dependiendo de la arquitectura
                if algo_name == 'CatBoost':
                    model.fit(X_train_fold_model, y_train_fold, eval_set=(X_test_fold_model, y_test_fold), early_stopping_rounds=30, verbose=0)
                    preds = (model.predict_proba(X_test_fold_model) > 0.5).astype(int)
                elif algo_name == 'TabNet':
                    model.fit(X_train_fold_model, y_train_fold, max_epochs=20, patience=5)
                    preds_raw = model.predict(X_test_fold_model)
                    if isinstance(preds_raw, list): preds = np.vstack(preds_raw).T
                    else: preds = preds_raw
                    preds = np.array(preds, dtype=int)
                    del preds_raw
                else:
                    model.fit(X_train_fold_model, y_train_fold)
                    preds = model.predict(X_test_fold_model)

                loss_val = hamming_loss(y_test_fold, preds)
                del model, preds
                gc.collect()
                return loss_val

            # TPESampler sembrado: la secuencia de hiperparámetros queda determinada
            # por random_state (42). Combinado con n_jobs=1, la trayectoria completa
            # de la búsqueda es determinista entre corridas y máquinas.
            estudio = optuna.create_study(
                direction='minimize',
                sampler=optuna.samplers.TPESampler(seed=random_state),
            )
            # ACA ESTA ES LA PARTE CRÍTICA
            estudio.optimize(objective, n_trials=dinamic_trials, n_jobs=1)

            # ENTRENAMIENTO FINAL FOLD (Refactorizado sin repetición)
            mejores_params = estudio.best_params
            stats_escenario[m_name]['best_params'].append(f"<b>Fold {fold_idx + 1} (Loss: {estudio.best_value:.4f}):</b> {mejores_params}")
            print(f"   Best parameters selected: {mejores_params}")

            if algo_name == 'CatBoost':
                mejores_params.update({'loss_function': 'MultiCrossEntropy', 'eval_metric': 'HammingLoss', 'random_seed': random_state, 'verbose': 0, 'thread_count': N_HILOS})
                modelo_final = CatBoostClassifier(**mejores_params)
                modelo_final.fit(X_train_fold_model, y_train_fold, eval_set=(X_test_fold_model, y_test_fold), verbose=0)
                y_probs = modelo_final.predict_proba(X_test_fold_model)

            elif algo_name == 'TabNet':
                mejores_params.update({'verbose': 0, 'seed': random_state, 'device_name': 'cpu'})
                modelo_final = TabNetMultiTaskClassifier(**mejores_params)
                modelo_final.fit(X_train_fold_model, y_train_fold, max_epochs=30)
                y_probs_list = modelo_final.predict_proba(X_test_fold_model)
                y_probs = np.array([prob[:, 1] if prob.shape[1] > 1 else np.zeros(len(prob)) for prob in y_probs_list]).T

            else:
                # Lógica unificada para todos los modelos MultiOutput (XGBoost, LightGBM, ExtraTrees, HistGradient, NGBoost)
                mejores_params.update({'random_state': random_state})
                if algo_name == 'XGBoost': mejores_params.update({'n_jobs': N_HILOS, 'eval_metric': 'logloss'}); base_cls = XGBClassifier
                elif algo_name == 'LightGBM': mejores_params.update({'n_jobs': N_HILOS, 'verbose': -1}); base_cls = LGBMClassifier
                elif algo_name == 'ExtraTrees': mejores_params.update({'n_jobs': N_HILOS}); base_cls = ExtraTreesClassifier
                elif algo_name == 'HistGradient': base_cls = HistGradientBoostingClassifier
                elif algo_name == 'NGBoost': mejores_params.update({'verbose': False}); base_cls = CustomNGB

                workers_dom = 1 if algo_name == 'NGBoost' else N_WORKERS_DOMINIOS
                modelo_final = MultiOutputClassifier(base_cls(**mejores_params), n_jobs=workers_dom)
                modelo_final.fit(X_train_fold_model, y_train_fold)
                y_probs_list = modelo_final.predict_proba(X_test_fold_model)
                # Manejo dinámico de la forma de las probabilidades (NGBoost vs el resto)
                y_probs = np.array([prob[:, 1] if prob.shape[1] > 1 else prob[:, 0] for prob in y_probs_list]).T

            # PREDICCIONES
            for i_test, (_, row) in enumerate(X_test_fold.iterrows()):
                id_real = row['id_ctrl']
                scores = y_probs[i_test]
                idxs = np.argsort(scores)[::-1]

                y_true_acum.append(y_test_fold[i_test])
                y_score_acum.append(scores)

                html, perf = generate_html_cell(id_real, [clases_oficiales[i] for i in idxs], [scores[i] for i in idxs])
                if id_real not in audit_results: audit_results[id_real] = {"HTML_Cols": {}}
                audit_results[id_real]["HTML_Cols"][m_name] = html
                if perf: stats_escenario[m_name]['perfect_matches'] += 1
                stats_escenario[m_name]['total'] += 1

            
            tiempo_fold = time.time() - start_fold
            if tiempo_fold < 60:
                str_tiempo = f"{tiempo_fold:.2f} segundos"
            else:
                str_tiempo = f"{int(tiempo_fold // 60)} min {int(tiempo_fold % 60)} seg"
            print(f"   ↳ Fold {fold_idx + 1} finished in {str_tiempo}")
            del modelo_final, estudio, X_train_fold_model, X_test_fold_model, vec
            gc.collect()

        stats_escenario[m_name]['time'] = time.time() - start_model
        stats_escenario[m_name]['y_true'] = np.array(y_true_acum)
        stats_escenario[m_name]['y_score'] = np.array(y_score_acum)

        procesados.append(m_name)
        guardar_html_incremental(titulo_escenario, dict_escenario, audit_results, stats_escenario, procesados, time.time() - start_run, file_escenario)

    return stats_escenario

num_modelos = len(models_registry)
csv_filename = output_path(METRICS_DIR, f"3_3_{num_modelos}_Boosting_Metrics_Summary.csv")

if not SOLO_GRAFICOS:
    print("\n\nSTARTING DUAL EXECUTION (TRIAL MODE)...")
    # INVERTI EL ORDEN DE LOS DOCUMENTOS CREADOS PARA VER PRIMERO LOS RESULTADOS DE LA VERSIÓN OFUSCADA, QUE ES LA QUE INTERESA CONOCER
    stats_ofus = run_tournament(dict_ofuscado, "Boosting Models: AIM driven maturity assessment (Obfuscated)", output_path(AUDITS_DIR, f"3_2_{num_modelos}_Boosting_Obfuscated_3_Metrics.html"))
    gc.collect()
    stats_orig = run_tournament(dict_original, "Boosting Models: AIM driven maturity assessment (Original)", output_path(AUDITS_DIR, f"3_1_{num_modelos}_Boosting_Original_3_Metrics.html"))

    # ==========================================
    # EXTRA: EXPORTAR MÉTRICAS A CSV 
    # ==========================================
    print("\nExtracting metrics for CSV...")
    filas_csv = []

    for m_name in stats_orig.keys():
        s_orig = stats_orig[m_name]
        s_ofus = stats_ofus[m_name]
        
        # Cálculos Originales
        pm_orig = (s_orig['perfect_matches'] / s_orig['total'] * 100) if s_orig['total'] > 0 else 0
        lrap_orig = label_ranking_average_precision_score(s_orig['y_true'], s_orig['y_score']) if len(s_orig['y_true']) > 0 else 0
        rl_orig = label_ranking_loss(s_orig['y_true'], s_orig['y_score']) if len(s_orig['y_true']) > 0 else 0
        
        # Cálculos Ofuscados
        pm_ofus = (s_ofus['perfect_matches'] / s_ofus['total'] * 100) if s_ofus['total'] > 0 else 0
        lrap_ofus = label_ranking_average_precision_score(s_ofus['y_true'], s_ofus['y_score']) if len(s_ofus['y_true']) > 0 else 0
        rl_ofus = label_ranking_loss(s_ofus['y_true'], s_ofus['y_score']) if len(s_ofus['y_true']) > 0 else 0
        
        filas_csv.append({
            'Model': m_name,
            'Orig_PerfectMatch': pm_orig,
            'Orig_LRAP': lrap_orig,
            'Orig_RankingLoss': rl_orig,
            'Ofus_PerfectMatch': pm_ofus,
            'Ofus_LRAP': lrap_ofus,
            'Ofus_RankingLoss': rl_ofus
        })
        
    df_csv = pd.DataFrame(filas_csv)
    df_csv.to_csv(csv_filename, index=False)
    print(f"CSV saved successfully: {csv_filename}")

    print("\nEXECUTION FINISHED. HTML FILES HOT-SAVED.")

# ==========================================
# GENERACIÓN DE GRÁFICO (FAIL-SAFE DESDE CSV)
# ==========================================
print("Generating chart from CSV...")

# Leemos directamente desde disco
df = pd.read_csv(csv_filename)

# NO ordenamos para mantener el orden de Optuna, al igual que las NN
model_names = [m.replace("backtranslation", "BT") for m in df["Model"].tolist()]

acc_orig_list = df['Orig_PerfectMatch'].values
acc_ofus_list = df['Ofus_PerfectMatch'].values
lrap_orig_list = df['Orig_LRAP'].values
lrap_ofus_list = df['Ofus_LRAP'].values
rloss_orig_list = df['Orig_RankingLoss'].values
rloss_ofus_list = df['Ofus_RankingLoss'].values

# ==========================================
# PLOT CONFIGURATION (GREEN PALETTE — 3 SEPARATE CHARTS)
# ==========================================
sns.set_theme(style="whitegrid", rc={"axes.facecolor": "#ffffff", "figure.facecolor": "#f0f4f4"})

x = np.arange(len(model_names))
ancho_barra = 0.35

color_orig = '#388e3c'
color_ofus = '#a5d6a7'
color_text = '#1b5e20'

# ------------------------------------------
# CHART 3_4: Perfect Match @ 2N
# ------------------------------------------
fig1, ax1 = plt.subplots(figsize=(9.5, 6.8))
fig1.suptitle('Impact of Domain Obfuscation — Boosting Family', fontsize=15, fontweight='bold', color=color_text, y=0.98)

ax1.bar(x - ancho_barra/2, acc_orig_list, ancho_barra, label='Original Context (Lexical Data Leakage)', color=color_orig)
ax1.bar(x + ancho_barra/2, acc_ofus_list, ancho_barra, label='Obfuscated Context ([HIDDEN DOMAIN] and [HIDDEN REFERENCE])', color=color_ofus)
ax1.set_ylabel('Perfect Match @ 2N (%)', fontsize=12, fontweight='bold', color=color_text)
ax1.set_title('Top-K Accuracy (Higher is Better)', fontsize=13, color=color_text, pad=10)
ax1.set_ylim(0, max(max(acc_orig_list), max(acc_ofus_list)) + 18)
ax1.set_xticks(x)
ax1.set_xticklabels(model_names, rotation=60, ha='right', fontsize=10.5, color=color_text)
ax1.legend(fontsize=10, loc='upper right', facecolor='#ffffff', edgecolor=color_ofus)

for i in range(len(model_names)):
    delta_pm = acc_ofus_list[i] - acc_orig_list[i]
    c_pm = '#d32f2f' if delta_pm < 0 else '#2e7d32'
    ax1.text(x[i] + ancho_barra/2, acc_ofus_list[i] + 1.5, f'{delta_pm:+.2f}%', va='bottom', ha='center', fontsize=9.5, fontweight='bold', color=c_pm, rotation=90)

plt.tight_layout()
grafico_pm = output_path(FIGURES_DIR, f"3_4_{num_modelos}_Boosting_PerfectMatch_Green.png")
plt.savefig(grafico_pm, dpi=DPI_GRAFICOS, bbox_inches='tight')
plt.close(fig1)
print(f"Chart saved as: {grafico_pm} ({DPI_GRAFICOS} DPI)")

# ------------------------------------------
# CHART 3_5: LRAP
# ------------------------------------------
fig2, ax2 = plt.subplots(figsize=(9.5, 6.8))
fig2.suptitle('Impact of Domain Obfuscation — Boosting Family', fontsize=15, fontweight='bold', color=color_text, y=0.98)

ax2.bar(x - ancho_barra/2, lrap_orig_list, ancho_barra, label='Original Context (Lexical Data Leakage)', color=color_orig)
ax2.bar(x + ancho_barra/2, lrap_ofus_list, ancho_barra, label='Obfuscated Context ([HIDDEN DOMAIN] and [HIDDEN REFERENCE])', color=color_ofus)
ax2.set_ylabel('LRAP Score', fontsize=12, fontweight='bold', color=color_text)
ax2.set_title('Label Ranking Average Precision (Higher is Better)', fontsize=13, color=color_text, pad=10)
ax2.set_ylim(0, 1.18)
ax2.set_xticks(x)
ax2.set_xticklabels(model_names, rotation=60, ha='right', fontsize=10.5, color=color_text)
ax2.legend(fontsize=10, loc='upper right', facecolor='#ffffff', edgecolor=color_ofus)

for i in range(len(model_names)):
    delta_lrap = lrap_ofus_list[i] - lrap_orig_list[i]
    c_lrap = '#d32f2f' if delta_lrap < 0 else '#2e7d32'
    ax2.text(x[i] + ancho_barra/2, lrap_ofus_list[i] + 0.02, f'{delta_lrap:+.3f}', va='bottom', ha='center', fontsize=9.5, fontweight='bold', color=c_lrap, rotation=90)

plt.tight_layout()
grafico_lrap = output_path(FIGURES_DIR, f"3_5_{num_modelos}_Boosting_LRAP_Green.png")
plt.savefig(grafico_lrap, dpi=DPI_GRAFICOS, bbox_inches='tight')
plt.close(fig2)
print(f"Chart saved as: {grafico_lrap} ({DPI_GRAFICOS} DPI)")

# ------------------------------------------
# CHART 3_6: Ranking Loss
# ------------------------------------------
fig3, ax3 = plt.subplots(figsize=(9.5, 6.8))
fig3.suptitle('Impact of Domain Obfuscation — Boosting Family', fontsize=15, fontweight='bold', color=color_text, y=0.98)

ax3.bar(x - ancho_barra/2, rloss_orig_list, ancho_barra, label='Original Context (Lexical Data Leakage)', color=color_orig)
ax3.bar(x + ancho_barra/2, rloss_ofus_list, ancho_barra, label='Obfuscated Context ([HIDDEN DOMAIN] and [HIDDEN REFERENCE])', color=color_ofus)
ax3.set_ylabel('Ranking Loss', fontsize=12, fontweight='bold', color=color_text)
ax3.set_title('Label Ranking Loss (Lower is Better)', fontsize=13, color=color_text, pad=10)
ax3.set_ylim(0, 1.18)
ax3.set_xticks(x)
ax3.set_xticklabels(model_names, rotation=60, ha='right', fontsize=10.5, color=color_text)
ax3.legend(fontsize=10, loc='upper right', facecolor='#ffffff', edgecolor=color_ofus)

for i in range(len(model_names)):
    delta_rl = rloss_ofus_list[i] - rloss_orig_list[i]
    c_rl = '#d32f2f' if delta_rl > 0 else '#2e7d32'
    ax3.text(x[i] + ancho_barra/2, rloss_ofus_list[i] + 0.02, f'{delta_rl:+.3f}', va='bottom', ha='center', fontsize=9.5, fontweight='bold', color=c_rl, rotation=90)

plt.tight_layout()
grafico_rl = output_path(FIGURES_DIR, f"3_6_{num_modelos}_Boosting_RankingLoss_Green.png")
plt.savefig(grafico_rl, dpi=DPI_GRAFICOS, bbox_inches='tight')
plt.close(fig3)
print(f"Chart saved as: {grafico_rl} ({DPI_GRAFICOS} DPI)")

print("\nExecution and Results Extraction Fully Completed!")