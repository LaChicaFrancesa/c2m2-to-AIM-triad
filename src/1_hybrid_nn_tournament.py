#1_hybrid_nn_tournament.py
#last version: 07 dec 12:30
import os
import sys
import pandas as pd
import numpy as np
from tqdm import tqdm
import torch
import time
import datetime
import gc 
import random
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import KFold
from sklearn.metrics import label_ranking_average_precision_score, label_ranking_loss


sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))

from output_paths import AUDITS_DIR, FIGURES_DIR, METRICS_DIR, ensure_output_dirs, output_path

ensure_output_dirs()

print('\n\nDual Evaluation (Original vs Obfuscated) with 13 Neural Networks, Metric Triad and Chart Generation\n\n')

SOLO_GRAFICOS = True  # Cambia a False si necesitas correr la evaluación completa
csv_filename = output_path(METRICS_DIR, "1_3_13_Models_Metrics_Summary.csv")

if not SOLO_GRAFICOS:
    # ==========================================
    # 1. CARGA DE DATOS Y BINDEO K-FOLD
    # ==========================================
    print("Importing data from datos.py...")
    try:
        from datos import raw_descripcion_c2m2, descripcion_c2m2_ofuscada_temp, base_dominios_ampliados, c2m2_ground_truth
        from configuration import (MODELS_PHASE_1, inferencia_nli, inferencia_sbert, 
                                inferencia_lexica_tfidf, inferencia_lexica_jaccard, 
                                inferencia_lexica_bm25, inferencia_lexica_bow, 
                                inferencia_lexica_tfidf_char, inferencia_lexica_dice, 
                                inferencia_lexica_overlap, inferencia_lexica_lsa,
                                random_state)
        print("Data imported successfully.")
    except ImportError as e:
        print(f"ERROR: datos.py not found or dictionary missing: {e}")
        exit()

    # ==========================================
    # 2. PREPARACIÓN, HELPERS Y GENERACIÓN K-FOLD
    # ==========================================
    random.seed(random_state)
    np.random.seed(random_state)
    torch.manual_seed(random_state)
    if torch.cuda.is_available(): torch.cuda.manual_seed_all(random_state)

    test_ids = sorted(list(raw_descripcion_c2m2.keys()))
    definition_to_name_map = {v: k for k, v in base_dominios_ampliados.items()}
    lista_definiciones_texto = list(base_dominios_ampliados.values())
    lista_nombres_dominios = [definition_to_name_map[d] for d in lista_definiciones_texto]

    descripcion_procesada_orig = {}
    for id_acc, cont in raw_descripcion_c2m2.items():
        titulo = cont.get("titulo", "").strip()
        aclaracion = cont.get("aclaracion", "").strip()
        descripcion_procesada_orig[id_acc] = f"{titulo}\n\n{aclaracion}".strip() if aclaracion else titulo

    descripcion_procesada_ofus = {}
    for id_acc, cont in descripcion_c2m2_ofuscada_temp.items():
        titulo = cont.get("titulo", "").strip()
        aclaracion = cont.get("aclaracion", "").strip()
        descripcion_procesada_ofus[id_acc] = f"{titulo}\n\n{aclaracion}".strip() if aclaracion else titulo

    df_global = pd.DataFrame({'id_ctrl': test_ids})
    kf = KFold(n_splits=5, shuffle=True, random_state=random_state)
    folds_indices = list(kf.split(df_global))

    def limpiar_para_bart(texto):
        if "Maturity Progression" in texto:
            return texto.split("Maturity Progression")[0].strip()
        return texto[:1000]

    def format_duration(seconds):
        return str(datetime.timedelta(seconds=int(seconds)))

    # ==========================================
    # 3. CONFIGURACIÓN DE LOS MODELOS
    # ==========================================
    models_registry = MODELS_PHASE_1

    # ==========================================
    # 4. FUNCIÓN GENERADORA DE CELDAS
    # ==========================================
    def generate_html_cell(id_ctrl, ranked_labels, ranked_scores, fmt):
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
                weight, icon, color, bg = ("bold", "✅", "#004d40", "#b2dfdb") if is_hit else ("bold", "⬜", "#00796b", "#fff")
            else:
                weight, bg = "normal", "transparent"
                icon, color = ("⚠️", "#4db6ac") if is_hit else ("▪️", "#757575")
                if is_hit: weight = "bold"

            score_str = f"{score:.1%}" if fmt == "percent" else f"{score:.3f}"
            line = f"<div style='color:{color}; font-weight:{weight}; background-color:{bg}; font-size:0.95em; padding:1px;'>{icon} {i+1}. {domain_name} ({score_str})</div>"
            if i == limit - 1: line += f"<div style='border-bottom: 2px dashed #008080; margin:4px 0; text-align:center; font-size:0.7em; color:#008080;'>WINDOW 2N (N={n})</div>"
            html_lines.append(line)
            
        badge = "<div style='background:#00695c; color:white; font-size:0.8em; font-weight:bold; text-align:center; border-radius:3px; margin-bottom:3px;'>★ PERFECT MATCH @ 2N</div>" if is_perfect else "<div style='background:#e0f2f1; color:#00796b; font-size:0.75em; text-align:center; border-radius:3px; margin-bottom:3px;'>FAIL</div>"
        return badge + "".join(html_lines), is_perfect

    # ==========================================
    # 5. EJECUCIÓN DUAL (METODOLOGÍA 5-FOLD CV Y HOT-SAVING)
    # ==========================================
    audit_orig = {}
    audit_ofus = {}
    stats_orig = {m['name']: {'total': 0, 'perfect_matches': 0, 'time': 0, 'y_true': [], 'y_score': []} for m in models_registry}
    stats_ofus = {m['name']: {'total': 0, 'perfect_matches': 0, 'time': 0, 'y_true': [], 'y_score': []} for m in models_registry}

    device_id = 0 if torch.cuda.is_available() else -1
    script_start_time = time.time()
    total_modelos = len(models_registry)
    modelos_procesados_hasta_ahora = []

    print('\n\nStarting evaluation under 5-Fold Cross Validation scheme with Hot-Saving...\n\n')

    def guardar_html_incremental(modelos_procesados, runtime_actual, d_name, d_audit, d_stats, d_dict):
        summary_rows = ""
        for m_info in modelos_procesados:
            m_name_local = m_info['name']
            s = d_stats[m_name_local]
            acc = (s['perfect_matches']/s['total']*100) if s['total']>0 else 0
            
            if len(s['y_true']) > 0:
                lrap = label_ranking_average_precision_score(s['y_true'], s['y_score'])
                rloss = label_ranking_loss(s['y_true'], s['y_score'])
            else:
                lrap, rloss = 0.0, 0.0

            t_item = (s['time'] / s['total']) if s['total'] > 0 else 0
                
            summary_rows += f"<tr><td>{m_name_local}</td><td>{acc:.2f}%</td><td>{lrap:.4f}</td><td>{rloss:.4f}</td><td>{format_duration(s['time'])}</td><td>{t_item:.4f} sec</td></tr>"

        rows_html = ""
        for num, pid in enumerate(test_ids, 1):
            data = d_audit.get(pid, {"HTML_Cols": {}})
            gt = c2m2_ground_truth.get(pid, [])
            
            texto_formateado = d_dict[pid].replace('\n', '<br>')
            row = f"<tr><td class='col-num'>{num}</td><td class='col-id' style='font-weight:bold;'>{pid}</td><td class='col-texto'>{texto_formateado}</td>"

            gt_formateado = "<br><br>".join(gt)
            row += f"<td class='col-gt'><b>({len(gt)})</b><br><br>{gt_formateado}</td>"
            
            for m_info in modelos_procesados:
                row += f"<td>{data['HTML_Cols'].get(m_info['name'], 'Processing...')}</td>"
            rows_html += row + "</tr>"

        headers_redes = "".join([f"<th class='col-red'>{m_info['name']}</th>" for m_info in modelos_procesados])

        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head><meta charset="UTF-8">
        <style>
            body {{ font-family: 'Segoe UI', sans-serif; margin: 20px; background-color: #f0f4f4; color: #004d40; }}
            h1 {{ color: #00695c; border-bottom: 4px solid #008080; padding-bottom: 10px; }}
            .table-wrapper {{ width: 98vw; max-height: 80vh; overflow: auto; border: 1px solid #b2dfdb; background: white; }}
            .main-table {{ border-collapse: collapse; min-width: 4800px; }}
            .main-table th {{ background-color: #008080; color: white; padding: 15px; position: sticky; top: 0; z-index: 10; border-right: 1px solid #004d40; }}
            .main-table td {{ border: 1px solid #b2dfdb; padding: 8px; vertical-align: top; }}
            .main-table tbody tr:nth-child(even) td {{ background-color: #e0f2f1; }}
            .col-num {{ position: sticky; left: 0; z-index: 5; width: 40px; min-width: 40px; border-right: 1px solid #b2dfdb; text-align: center; font-weight: bold; color: #00695c; }}
            .col-id {{ position: sticky; left: 57px; z-index: 5; width: 80px; min-width: 80px; border-right: 1px solid #b2dfdb; }}
            .col-texto {{ position: sticky; left: 154px; z-index: 5; width: 350px; min-width: 350px; max-width: 350px; font-size: 0.75em; border-right: 1px solid #b2dfdb; text-align: justify; padding-right: 12px; }}
            .col-gt {{ position: sticky; left: 521px; z-index: 5; width: 130px; min-width: 130px; font-size: 0.85em; border-right: 3px solid #00695c !important; }}
            th.col-num, th.col-id, th.col-texto, th.col-gt {{ z-index: 15; background-color: #008080 !important; color: white !important; }}
            th.col-gt {{ border-right: 3px solid #004d40 !important; }}
            .main-table tbody tr:nth-child(odd) > .col-num,
            .main-table tbody tr:nth-child(odd) > .col-id,
            .main-table tbody tr:nth-child(odd) > .col-texto,
            .main-table tbody tr:nth-child(odd) > .col-gt {{ background-color: #ffffff; }}
            .main-table tbody tr:nth-child(even) > .col-num,
            .main-table tbody tr:nth-child(even) > .col-id,
            .main-table tbody tr:nth-child(even) > .col-texto,
            .main-table tbody tr:nth-child(even) > .col-gt {{ background-color: #e0f2f1; }}
            .col-red {{ width: 440px; min-width: 440px; }}
            .sum-table {{ width: 60%; border: 2px solid #00695c; margin-bottom: 20px; background: white; border-collapse: collapse; }}
            .sum-table th {{ background-color: #00695c; color: white; padding: 10px; }}
            .sum-table td {{ padding: 8px; border: 1px solid #b2dfdb; text-align: center; }}
        </style>
        </head>
        <body>
            <h1>Cybersecurity ML-expert's commitee: An AIM driven maturity assessment ({d_name})</h1>
            <div style="background:#b2dfdb; padding:10px; margin-bottom:20px;">⏱️ Current Runtime (Incremental): {format_duration(runtime_actual)}</div>
            <table class="sum-table">
                <thead><tr><th>Model</th><th>Perfect Match @ 2N</th><th>LRAP (↑)</th><th>Ranking Loss (↓)</th><th>Total Time</th><th>Time/Item</th></tr></thead>
                <tbody>{summary_rows}</tbody>
            </table>
            <div class="table-wrapper">
                <table class="main-table">
                    <thead>
                        <tr>
                            <th class="col-num">#</th>
                            <th class="col-id">ID</th>
                            <th class="col-texto">Control Text (Title + Clarification)</th>
                            <th class="col-gt">Ground Truth</th>
                            {headers_redes}
                        </tr>
                    </thead>
                    <tbody>{rows_html}</tbody>
                </table>
            </div>
        </body>
        </html>
        """
        prefijo = "1_1" if d_name == "Original" else "1_2"
        nombre_archivo = output_path(AUDITS_DIR, f"{prefijo}_{total_modelos}_NN_{d_name}_3_Metrics.html")
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write(html_template)

    datasets = [
        ("Original", descripcion_procesada_orig, stats_orig, audit_orig),
        ("Obfuscated", descripcion_procesada_ofus, stats_ofus, audit_ofus)
    ]

    for idx, model_cfg in enumerate(models_registry, 1):
        m_name = model_cfg['name']
        m_type = model_cfg['type']
        print(f"\n[ {idx} / {total_modelos} ] Loading model: {m_name}")

        try:
            # 1. RUTEADOR: ¿Qué función atómica debemos usar?
            if m_type == "nli":
                func_inferencia = lambda d: inferencia_nli(model_cfg, test_ids, d, lista_definiciones_texto, device_id)
            elif m_type == "sbert":
                func_inferencia = lambda d: inferencia_sbert(model_cfg, test_ids, d, lista_definiciones_texto, device_id)
            elif m_type == "lexical":
                metodo = model_cfg['method']
                if metodo == "tfidf": func_inferencia = lambda d: inferencia_lexica_tfidf(test_ids, d, lista_definiciones_texto)
                elif metodo == "jaccard": func_inferencia = lambda d: inferencia_lexica_jaccard(test_ids, d, lista_definiciones_texto)
                elif metodo == "bm25": func_inferencia = lambda d: inferencia_lexica_bm25(test_ids, d, lista_definiciones_texto)
                elif metodo == "bow": func_inferencia = lambda d: inferencia_lexica_bow(test_ids, d, lista_definiciones_texto)
                elif metodo == "tfidf_char": func_inferencia = lambda d: inferencia_lexica_tfidf_char(test_ids, d, lista_definiciones_texto)
                elif metodo == "dice": func_inferencia = lambda d: inferencia_lexica_dice(test_ids, d, lista_definiciones_texto)
                elif metodo == "overlap": func_inferencia = lambda d: inferencia_lexica_overlap(test_ids, d, lista_definiciones_texto)
                elif metodo == "lsa": func_inferencia = lambda d: inferencia_lexica_lsa(test_ids, d, lista_definiciones_texto)

            # 2. EVALUACIÓN Y K-FOLD UNIFICADO
            for d_name, d_dict, d_stats, d_audit in datasets:
                start_time_ds = time.time()
                
                # Llamamos a la herramienta matemática externa:
                mat_actual = func_inferencia(d_dict)
                
                for fold_idx, (train_index, test_index) in enumerate(folds_indices):
                    test_ids_fold = [test_ids[i] for i in test_index]
                    # Mantenemos tu tqdm original para las barras de progreso
                    for id_c in tqdm(test_ids_fold, desc=f"   {m_name} ({d_name}Fold {fold_idx+1}/5)", leave=False):
                        original_i = test_ids.index(id_c)
                        scores = mat_actual[original_i, :]
                        
                        y_true_row = [1 if dom in c2m2_ground_truth.get(id_c, []) else 0 for dom in lista_nombres_dominios]
                        d_stats[m_name]['y_true'].append(y_true_row)
                        d_stats[m_name]['y_score'].append(scores.tolist())

                        if id_c not in d_audit: d_audit[id_c] = {"HTML_Cols": {}}
                        if "Expert_Vectors" not in d_audit[id_c]: d_audit[id_c]["Expert_Vectors"] = []
                        d_audit[id_c]["Expert_Vectors"].append(scores)
                        
                        idxs = np.argsort(scores)[::-1]
                        html, perf = generate_html_cell(id_c, [lista_definiciones_texto[idx_s] for idx_s in idxs], [scores[idx_s] for idx_s in idxs], "decimal")
                        d_audit[id_c]["HTML_Cols"][m_name] = html
                        if perf: d_stats[m_name]['perfect_matches'] += 1
                        d_stats[m_name]['total'] += 1
                
                d_stats[m_name]['time'] = time.time() - start_time_ds

        except Exception as e:
            print(f"Error in {m_name}: {e}")
            for d_name, d_dict, d_stats, d_audit in datasets:
                for id_c in test_ids:
                    if id_c not in d_audit: d_audit[id_c] = {"HTML_Cols": {}}
                    d_audit[id_c]["HTML_Cols"][m_name] = f"<div style='color:white; background-color:#d32f2f; font-size:0.8em; padding:4px; border-radius:4px;'>⚠️ Error</div>"

        # 3. LIMPIEZA DE MEMORIA Y GUARDADO INCREMENTAL ORIGINALES
        gc.collect()
        if torch.cuda.is_available(): torch.cuda.empty_cache()

        modelos_procesados_hasta_ahora.append(model_cfg)
        for d_name, d_dict, d_stats, d_audit in datasets:
            guardar_html_incremental(modelos_procesados_hasta_ahora, time.time() - script_start_time, d_name, d_audit, d_stats, d_dict)

    # ==========================================
    # 6. CONSOLIDACIÓN FINAL (Por mantener compatibilidad)
    # ==========================================
    print("\nConsolidating committee decisions...")
    for id_c in test_ids:
        if "Expert_Vectors" in audit_orig[id_c] and len(audit_orig[id_c]["Expert_Vectors"]) > 0:
            v_orig = np.mean(audit_orig[id_c]["Expert_Vectors"], axis=0)
            audit_orig[id_c]["Vector_13_Final"] = (np.exp(v_orig - np.max(v_orig)) / np.exp(v_orig - np.max(v_orig)).sum())
        if "Expert_Vectors" in audit_ofus[id_c] and len(audit_ofus[id_c]["Expert_Vectors"]) > 0:
            v_ofus = np.mean(audit_ofus[id_c]["Expert_Vectors"], axis=0)
            audit_ofus[id_c]["Vector_13_Final"] = (np.exp(v_ofus - np.max(v_ofus)) / np.exp(v_ofus - np.max(v_ofus)).sum())

    # ==========================================
    # 7. EXTRACCIÓN DE MÉTRICAS Y GRÁFICOS (CSV Y PNG)
    # ==========================================
    print("\nGenerating CSV storage matrix...")

    res_data = []

    # Extraer datos manteniendo el ORDEN ORIGINAL del registro
    for m_info in models_registry:
        m_name = m_info['name']
        
        # --- Datos Originales ---
        s_o = stats_orig[m_name]
        acc_o = (s_o['perfect_matches'] / s_o['total'] * 100) if s_o['total'] > 0 else 0
        lrap_o = label_ranking_average_precision_score(s_o['y_true'], s_o['y_score']) if s_o['y_true'] else 0
        rloss_o = label_ranking_loss(s_o['y_true'], s_o['y_score']) if s_o['y_true'] else 0
        
        # --- Datos Ofuscados ---
        s_f = stats_ofus[m_name]
        acc_f = (s_f['perfect_matches'] / s_f['total'] * 100) if s_f['total'] > 0 else 0
        lrap_f = label_ranking_average_precision_score(s_f['y_true'], s_f['y_score']) if s_f['y_true'] else 0
        rloss_f = label_ranking_loss(s_f['y_true'], s_f['y_score']) if s_f['y_true'] else 0
        
        # Almacenar en diccionario para el CSV
        res_data.append({
            "Model": m_name,
            "Orig_PerfectMatch": round(acc_o, 2),
            "Orig_LRAP": round(lrap_o, 4),
            "Orig_RankingLoss": round(rloss_o, 4),
            "Ofus_PerfectMatch": round(acc_f, 2),
            "Ofus_LRAP": round(lrap_f, 4),
            "Ofus_RankingLoss": round(rloss_f, 4),
            "Delta_PerfectMatch": round(acc_f - acc_o, 2)
        })

    # 1. Guardar CSV consolidado
    df_metrics = pd.DataFrame(res_data)
    df_metrics.to_csv(csv_filename, index=False)
    print(f"CSV saved successfully: {csv_filename}")

# ==========================================
# 8. LECTURA DESDE EL CSV COMO FAIL-SAFE Y GRAFICADO
# ==========================================
print("Generating chart from CSV...")

# Leemos directamente desde disco
df = pd.read_csv(csv_filename)

# Limpiar los nombres de los modelos
model_names = [str(name).replace("_Unlimited", "").replace("_8k", "").replace("_2k", "").replace("_Base", "") for name in df['Model']]

# Extraer las listas
acc_orig_list = df['Orig_PerfectMatch'].values
acc_ofus_list = df['Ofus_PerfectMatch'].values
lrap_orig_list = df['Orig_LRAP'].values
lrap_ofus_list = df['Ofus_LRAP'].values
rloss_orig_list = df['Orig_RankingLoss'].values
rloss_ofus_list = df['Ofus_RankingLoss'].values

# GENERACIÓN DE 3 GRÁFICOS SEPARADOS (1_4, 1_5, 1_6)
sns.set_theme(style="whitegrid", rc={"axes.facecolor": "#ffffff", "figure.facecolor": "#f0f4f4"})

x = np.arange(len(model_names))
ancho_barra = 0.35
color_orig = '#008080'
color_ofus = '#b2dfdb'

graficos_config = [
    {
        "filename": "1_4_13_Models_PerfectMatch_Teal.png",
        "orig": acc_orig_list,
        "ofus": acc_ofus_list,
        "ylabel": "Perfect Match @ 2N (%)",
        "title": "Top-K Accuracy (Higher is Better)",
        "ylim": (0, max(max(acc_orig_list), max(acc_ofus_list)) + 15),
        "offset": 1.5,
        "fmt": "{:+.2f}%",
        "es_loss": False
    },
    {
        "filename": "1_5_13_Models_LRAP_Teal.png",
        "orig": lrap_orig_list,
        "ofus": lrap_ofus_list,
        "ylabel": "LRAP Score",
        "title": "Label Ranking Average Precision (Higher is Better)",
        "ylim": (0, 1.1),
        "offset": 0.02,
        "fmt": "{:+.3f}",
        "es_loss": False
    },
    {
        "filename": "1_6_13_Models_RankingLoss_Teal.png",
        "orig": rloss_orig_list,
        "ofus": rloss_ofus_list,
        "ylabel": "Ranking Loss",
        "title": "Label Ranking Loss (Lower is Better)",
        "ylim": (0, 1.1),
        "offset": 0.02,
        "fmt": "{:+.3f}",
        "es_loss": True
    }
]

for cfg in graficos_config:
    fig, ax = plt.subplots(figsize=(8.5, 6.5))
    fig.suptitle('Impact of Domain Obfuscation (Lexical Data Leakage Mitigation)', fontsize=14, fontweight='bold', color='#00695c', y=0.98)

    ax.bar(x - ancho_barra/2, cfg["orig"], ancho_barra, label='Original Context (Lexical Data Leakage)', color=color_orig)
    ax.bar(x + ancho_barra/2, cfg["ofus"], ancho_barra, label='Obfuscated Context ([HIDDEN DOMAIN] and [HIDDEN REFERENCE])', color=color_ofus)

    ax.set_ylabel(cfg["ylabel"], fontsize=12, fontweight='bold', color='#004d40')
    ax.set_title(cfg["title"], fontsize=13, color='#004d40', pad=12)
    ax.set_ylim(*cfg["ylim"])
    ax.legend(fontsize=10, loc='upper right', facecolor='#ffffff', edgecolor='#b2dfdb')

    ax.set_xticks(x)
    ax.set_xticklabels(model_names, rotation=60, ha='right', fontsize=11, color='#004d40')
    ax.tick_params(axis='x', labelbottom=True)

    for i in range(len(model_names)):
        delta = cfg["ofus"][i] - cfg["orig"][i]
        es_empeoramiento = (delta > 0) if cfg["es_loss"] else (delta < 0)
        color_delta = '#e53935' if es_empeoramiento else '#00796b'
        ax.text(x[i] + ancho_barra/2, cfg["ofus"][i] + cfg["offset"], cfg["fmt"].format(delta),
                va='bottom', ha='center', fontsize=10, fontweight='bold', color=color_delta, rotation=90)

    # ==========================================
    # 9. EXPORTACIÓN
    # ==========================================
    plt.tight_layout()
    plt.savefig(output_path(FIGURES_DIR, cfg["filename"]), dpi=800, bbox_inches='tight')
    plt.close(fig)
    print(f"Chart saved as: {cfg['filename']}")

print("\nExecution and Results Extraction Fully Completed!")
