# 4_Rigorous_Model_Qualification.py
#last version: 09 dec 08:35

"""
====================================================================================================
Estabilidad de Hiperparamétros, Frontera de Pareto y Selección de los candidatos a formar el Comité
====================================================================================================

1. PROPÓSITO GENERAL DEL SCRIPT
-------------------------------
Este script constituye la cuarta etapa del pipeline experimental de clasificación
multietiqueta. Su objetivo es evaluar de forma rigurosa todos los modelos candidatos
previamente entrenados —tanto modelos neuronales/léxicos deterministas como modelos de
Gradient Boosting y arquitecturas tabulares (TabNet) ajustados mediante validación cruzada
de 5 pliegues (5-fold CV)— para decidir cuáles son suficientemente estables, precisos y
rápidos para integrar el comité final de expertos.

A diferencia de una selección basada únicamente en el puntaje promedio de precisión, este
módulo aplica primero una "guillotina de varianza" (filtro de estabilidad) para descartar
modelos cuyos hiperparámetros óptimos cambian erráticamente entre pliegues, evitando así
el sobreajuste al ruido particular de cada partición de datos.

2. ARCHIVOS DE ENTRADA (INPUTS)
-------------------------------
El script extrae automáticamente métricas, tiempos de inferencia por ítem e
hiperparámetros por pliegue desde los reportes generados en las etapas previas:
  - HTML_NN   ("1_2_13_NN_Obfuscated_3_Metrics.html") y "1_3_13_Models_Metrics_Summary.csv":
              Resultados de modelos neuronales y léxicos (deterministas; se aprueban
              automáticamente en estabilidad al no depender de búsqueda estocástica por fold).
  - HTML_BOOST ("3_2_14_Boosting_Obfuscated_3_Metrics.html") y
               "3_3_14_Boosting_Metrics_Summary.csv":
              Resultados y diccionarios de hiperparámetros ganadores en cada uno de los
              5 folds para los modelos Boosting (con y sin aumento de datos por
              Back-Translation, "+ BT").

3. SALIDAS GENERADAS (OUTPUTS)
------------------------------
  A) Reporte completo en texto plano (REPORT_TXT = "4_5_Qualification_Report.txt"):
     Captura exactamente toda la salida impresa en consola mediante un duplicador de flujo
     (TeeLogger). Este archivo contiene tres bloques fundamentales:
       1. Auditoría de variabilidad hiperparamétrica fold a fold: muestra los valores
          elegidos en cada pliegue, la media, desviación estándar, Coeficiente de Variación
          (CV) y el veredicto ([APPROVED] o [REJECTED]) para cada modelo Boosting.
       2. Bloque de texto y lista en formato LaTeX: resumen metodológico listo para
          compilar en Overleaf con la justificación cuantitativa de cada modelo conservado
          ("Decision: Keep") o descartado ("Decision: Discard").
       3. Diccionarios de configuración (PARAMS_*): extrae los hiperparámetros del mejor
          pliegue (menor Validation Loss) únicamente de los modelos que superaron tanto
          el filtro de estabilidad como el umbral de eficiencia (>= 50.0), listos para
          copiarse en `v2_configuration.py`.

  B) Cinco gráficos de alta resolución (800 DPI, con márgenes y etiquetas dinámicas):
       - "4_0_Stability_Quadrants.png"       : Mapa de cuadrantes de dispersión normalizada
                                               (Complejidad Estructural vs. Esfuerzo).
       - "4_1_Validation_PM_vs_LRAP.png"     : Correlación de Spearman entre Perfect Match
                                               @ 2N y LRAP (sobre todos los modelos).
       - "4_2_Validation_PM_vs_RankingLoss.png": Correlación de Spearman entre Perfect Match
                                               @ 2N y Ranking Loss (sobre todos los modelos).
       - "4_3_Pareto_Frontier.png"           : Frontera de Pareto entre precisión (PM @ 2N)
                                               y latencia de inferencia en escala logarítmica
                                               (solo de aquellos modelos estables).
       - "4_4_Efficiency_Ranking.png"        : Ranking horizontal del puntaje de eficiencia
                                               normalizado (70% precisión + 30% velocidad)
                                               con línea de corte en 50.0 puntos.

4. FUNDAMENTACIÓN DE LOS UMBRALES DE ESTABILIDAD (COEFICIENTE DE VARIACIÓN)
---------------------------------------------------------------------------
Para medir la sensibilidad de cada modelo Boosting ante cambios en los datos de
entrenamiento, se calcula el Coeficiente de Variación porcentual a través de los 5 folds:
    CV = (Desviación Estándar / Media) * 100

Si un modelo requiere cambiar drásticamente su estructura interna o su tiempo de
entrenamiento de un fold a otro, significa que está memorizando patrones específicos de
cada subconjunto y no generalizará de forma confiable. Se establecieron tres umbrales
máximos permitidos según la naturaleza matemática de cada hiperparámetro:

  1) THRESH_DEPTH = 35.0%  (Complejidad Estructural: `max_depth`, `depth` o ancho `n_d`):
     - Qué mide: La profundidad máxima de los árboles de decisión (o el ancho de la capa
       de atención `n_d` en TabNet), lo que determina el orden de interacción entre
       variables que el modelo es capaz de capturar.
     - Por qué 35.0%: En conjuntos de texto multietiqueta de tamaño acotado, es natural
       que la profundidad óptima oscile levemente entre pliegues (por ejemplo, entre
       profundidades 4 y 6, lo que produce un CV cercano al 20%-30%). Un techo de 35.0%
       tolera esa adaptación orgánica sin penalizar modelos robustos, pero rechaza
       arquitecturas erráticas que saltan entre árboles muy superficiales (subajuste) y
       árboles excesivamente profundos (sobreajuste severo).

  2) THRESH_LR = 25.0%  (Tasa de Aprendizaje: `learning_rate`, cuando no se ajusta depth):
     - Qué mide: El tamaño del paso de actualización en cada iteración del gradiente.
     - Por qué 25.0%: A diferencia de la profundidad (que es discreta y lineal), el
       `learning_rate` opera en una escala multiplicativa/logarítmica: pequeñas
       variaciones numéricas alteran drásticamente la dinámica de convergencia y la
       regularización implícita del modelo. Por ello exige una cota más estricta (25.0%)
       para garantizar que todos los folds converjan bajo un régimen de aprendizaje
       equivalente.

  3) THRESH_EFFORT = 40.0%  (Esfuerzo de Entrenamiento: `n_estimators`, `iterations`,
                             `max_iter` o pasos de decisión `n_steps` en TabNet):
     - Qué mide: La cantidad de árboles secuenciales o pasos de refinamiento necesarios
       para minimizar la pérdida de validación.
     - Por qué 40.0%: El número de iteraciones es naturalmente más sensible a la
       dificultad particular de cada partición y a los criterios de detención temprana
       (early stopping): un fold con ejemplos ligeramente más ruidosos puede requerir
       más árboles sin que ello degrade la estabilidad estructural del modelo. Permitir
       hasta un 40.0% de dispersión evita descartar buenos ensambles por fluctuaciones
       normales en el punto de parada, filtrando únicamente aquellos cuyo esfuerzo de
       cómputo resulta impredecible.
=========================================================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import spearmanr
import numpy as np
import os
import re
import ast
import sys
import atexit
from adjustText import adjust_text
from output_paths import AUDITS_DIR, FIGURES_DIR, METRICS_DIR, LOGS_DIR, ensure_output_dirs, output_path

ensure_output_dirs()

# ==========================================
# 0. GLOBAL CONFIGURATION
# ==========================================
DPI_QUALITY = 800
BG_COLOR = "#f0f4f4"
COLOR_NN = "#008080"      # Teal for Neural/Lexical
COLOR_BOOST = "#558b2f"   # Green for Boosting
PALETTE = {'Neural & Lexical': COLOR_NN, 'Boosting': COLOR_BOOST}

# STABILITY THRESHOLDS
THRESH_DEPTH = 35.0
THRESH_EFFORT = 40.0
THRESH_LR = 25.0

# FILE PATHS
HTML_BOOST = output_path(AUDITS_DIR, "3_2_14_Boosting_Obfuscated_3_Metrics.html")
HTML_NN = output_path(AUDITS_DIR, "1_2_13_NN_Obfuscated_3_Metrics.html")
REPORT_TXT = output_path(LOGS_DIR, "4_5_Qualification_Report.txt")

class TeeLogger:
    def __init__(self, filepath):
        self.terminal = sys.stdout
        self.log_file = open(filepath, "w", encoding="utf-8")

    def write(self, message):
        self.terminal.write(message)
        self.log_file.write(message)
        self.log_file.flush()

    def flush(self):
        self.terminal.flush()
        self.log_file.flush()

    def close(self):
        if not self.log_file.closed:
            self.log_file.close()

    def __getattr__(self, attr):
        return getattr(self.terminal, attr)

logger = TeeLogger(REPORT_TXT)
sys.stdout = logger
atexit.register(logger.close)

# ==========================================
# 1. DYNAMIC DATA EXTRACTION FRON HTMLS
# ==========================================
print("Extracting dynamic inference times from HTML reports for making report...")
time_mapping = {}

def extract_times_from_html(html_path):
    try:
        with open(html_path, "r", encoding="utf-8") as f:
            content = f.read()
        # Extracts Model Name and the value just before "sec"
        matches = re.findall(r"<tr>\s*<td>(.*?)</td>.*?<td>([\d.]+)\s*sec</td>.*?", content, re.DOTALL | re.IGNORECASE)
        for model_raw, time_str in matches:
            # Clean model names to match the CSVs
            clean_name = str(model_raw).strip().replace("_Unlimited", "").replace("_Ilimitado", "").replace("_8k", "").replace("_2k", "").replace("_Base", "")
            time_mapping[clean_name] = float(time_str)
    except FileNotFoundError:
        print(f"WARNING: File '{html_path}' not found. Times for these models will not be extracted.")

extract_times_from_html(HTML_BOOST)
extract_times_from_html(HTML_NN)

if not time_mapping:
    print("CRITICAL ERROR: Could not extract any times from HTMLs. Exiting.")
    exit()

print("Loading CSV files...")
try:
    df_nn = pd.read_csv(output_path(METRICS_DIR, '1_3_13_Models_Metrics_Summary.csv'))
    df_nn['Family'] = 'Neural & Lexical'
    
    df_boost = pd.read_csv(output_path(METRICS_DIR, '3_3_14_Boosting_Metrics_Summary.csv'))
    df_boost['Family'] = 'Boosting'
    
    df_all = pd.concat([df_nn, df_boost], ignore_index=True)
except FileNotFoundError as e:
    print(f"ERROR: Could not find CSV files. Ensure they exist. Details: {e}")
    exit()

df_all['Model_Clean'] = df_all['Model'].apply(lambda x: str(x).replace("_Unlimited", "").replace("_Ilimitado", "").replace("_8k", "").replace("_2k", "").replace("_Base", ""))
df_all['time_per_item'] = df_all['Model_Clean'].map(time_mapping)

if df_all['time_per_item'].isnull().any():
    missing = df_all[df_all['time_per_item'].isnull()]['Model_Clean'].tolist()
    print(f"WARNING: Missing time data for models: {missing}. Check HTML parsing.")


# ==========================================
# 2. STABILITY FILTERING (VARIANCE GUILLOTINE)
# ==========================================
print("\nGenerating stability analysis (Strict reading from HTML)...\n\n")

print("STABILITY CRITERIA LEGEND (Cross-Fold Dispersion):")
print("  * Formula  : CV = (SD / Mean) * 100 across the 5 folds")
print(f"  * Structure: Consistency of tree depth (max_depth/depth <= {THRESH_DEPTH:.1f}%),")
print(f"               network width (n_d <= {THRESH_DEPTH:.1f}%), or learning_rate (<= {THRESH_LR:.1f}%)")
print(f"  * Effort   : Consistency of boosting iterations (n_estimators/iterations/max_iter)")
print(f"               or TabNet decision steps (n_steps) (Limit: <= {THRESH_EFFORT:.1f}%)\n\n")


approved_models = set(df_nn['Model'].unique()) # NN/Lexical are deterministic, automatically approved
stability_details = {}

def check_stability(values, threshold, label):
    mean_val = np.mean(values)
    std_val = np.std(values)
    cv = (std_val / mean_val) * 100 if mean_val > 0 else 0.0
    vals_str = ", ".join(f"{v:.4f}" if isinstance(v, float) else str(v) for v in values)
    stats_str = f"Values: [{vals_str}] | Mean: {mean_val:.2f}, SD: {std_val:.2f} | CV: {cv:.1f}% (Limit: <= {threshold:.1f}%)"

    if cv > threshold:
        return False, cv, f"  - {label} -> UNSTABLE [FAIL] | {stats_str}"
    elif cv >= (threshold - 1.0):
        return True, cv, f"  - {label} -> NEAR LIMIT [PASS] | {stats_str}"
    else:
        return True, cv, f"  - {label} -> STABLE [PASS] | {stats_str}"

def describir_dispersion(cv, threshold, nombre_param):
    if cv < 15.0:
        return f"Stable {nombre_param} ($\\mathrm{{CV}}={cv:.1f}\\%$)."
    elif cv <= threshold:
        return f"Moderate dispersion in {nombre_param} ($\\mathrm{{CV}}={cv:.1f}\\%$)."
    else:
        return f"Unstable {nombre_param} ($\\mathrm{{CV}}={cv:.1f}\\%$)."

try:
    with open(HTML_BOOST, "r", encoding="utf-8") as f:
        html_content = f.read()

    rows = re.findall(r"<tr><td>(.*?)</td>.*?<td.*?>(<b>Fold 1.*?)</td></tr>", html_content, re.DOTALL | re.IGNORECASE)

    print("\nSTABILITY FILTER VERDICT (FOLD-BY-FOLD & CV):\n")

    for model_raw, params_td in rows:
        model_name = str(model_raw).strip()
        display_name = re.sub(r"\s*\+\s*backtranslation", " + BT", model_name, flags=re.IGNORECASE).replace(" Puro", "")

        folds_matches = re.findall(r"<b>Fold (\d+) \(Loss: ([\d.]+)\):</b> (\{.*?\})", params_td)
        folds_info = [
            {"fold": int(f_num), "loss": float(f_loss), "params": ast.literal_eval(f_dict_str.strip())}
            for f_num, f_loss, f_dict_str in folds_matches
        ]
        lista_params = [item["params"] for item in folds_info]
        best_fold = min(folds_info, key=lambda x: x["loss"])

        depths = [d.get('max_depth', d.get('depth')) for d in lista_params if 'max_depth' in d or 'depth' in d]
        l_rates = [d.get('learning_rate') for d in lista_params if 'learning_rate' in d]
        estimators = [d.get('n_estimators', d.get('iterations', d.get('max_iter'))) for d in lista_params if 'n_estimators' in d or 'iterations' in d or 'max_iter' in d]
        tabnet_nd = [d.get('n_d') for d in lista_params if 'n_d' in d]
        tabnet_steps = [d.get('n_steps') for d in lista_params if 'n_steps' in d]

        is_approved = True
        report_lines = []
        struct_latex = ""
        effort_latex = ""
        struct_ratio = 0.0
        effort_ratio = 0.0

        # Check Structure / Learning / TabNet Width
        if depths:
            passed, cv_d, msg = check_stability(depths, THRESH_DEPTH, "Tree Depth (max_depth)")
            report_lines.append(msg)
            struct_latex = f"\\textbf{{Structure:}} {describir_dispersion(cv_d, THRESH_DEPTH, 'depth')}"
            struct_ratio = (cv_d / THRESH_DEPTH) * 100
            if not passed: is_approved = False
        elif tabnet_nd:
            passed, cv_nd, msg = check_stability(tabnet_nd, THRESH_DEPTH, "Network Width (n_d)")
            report_lines.append(msg)
            struct_latex = f"\\textbf{{Structure:}} {describir_dispersion(cv_nd, THRESH_DEPTH, 'width $n_d$')}"
            struct_ratio = (cv_nd / THRESH_DEPTH) * 100
            if not passed: is_approved = False
        elif l_rates:
            passed, cv_lr, msg = check_stability(l_rates, THRESH_LR, "Step Size (learning_rate)")
            report_lines.append(msg)
            struct_latex = f"\\textbf{{Learning Rate:}} {describir_dispersion(cv_lr, THRESH_LR, 'learning rate')}"
            struct_ratio = (cv_lr / THRESH_LR) * 100
            if not passed: is_approved = False

        # Check Effort (Estimators or TabNet Steps)
        if estimators:
            passed, cv_e, msg = check_stability(estimators, THRESH_EFFORT, "Num. Trees (n_estimators)")
            report_lines.append(msg)
            effort_latex = f"\\textbf{{Effort:}} {describir_dispersion(cv_e, THRESH_EFFORT, 'estimators')}"
            effort_ratio = (cv_e / THRESH_EFFORT) * 100
            if not passed: is_approved = False
        elif tabnet_steps:
            passed, cv_st, msg = check_stability(tabnet_steps, THRESH_EFFORT, "Decision Steps (n_steps)")
            report_lines.append(msg)
            effort_latex = f"\\textbf{{Effort:}} {describir_dispersion(cv_st, THRESH_EFFORT, 'decision steps')}"
            effort_ratio = (cv_st / THRESH_EFFORT) * 100
            if not passed: is_approved = False

        status_tag = "[APPROVED]" if is_approved else "[REJECTED]"
        print(f"{status_tag} {display_name}")

        # Imprimir resumen limpio fold a fold solo con parámetros clave
        claves_clave = {'max_depth', 'depth', 'n_estimators', 'iterations', 'max_iter', 'learning_rate', 'n_d', 'n_steps'}
        for item in folds_info:
            sub_p = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in item["params"].items() if k in claves_clave}
            if item["fold"] == best_fold["fold"]:
                marca = "  <-- BEST FOLD (Min Loss)" if is_approved else " *"
            else:
                marca = ""
            print(f"    Fold {item['fold']} | Loss: {item['loss']:.4f} | {sub_p}{marca}")

        for line in report_lines:
            print(line)
        print("")

        stability_details[model_name] = {
            "display_name": display_name,
            "is_approved": is_approved,
            "struct_latex": struct_latex,
            "effort_latex": effort_latex,
            "best_fold": best_fold,
            "struct_ratio": struct_ratio,
            "effort_ratio": effort_ratio
        }

        if is_approved:
            approved_models.add(model_name)

except FileNotFoundError:
    print(f"ERROR: File '{HTML_BOOST}' not found for stability filtering.")
    exit()

# APPLY THE GUILLOTINE
df = df_all[df_all['Model'].isin(approved_models)].copy()
print(f"Filter Complete: {len(df_all)} initial models -> {len(df)} stable models passed to Pareto Frontier.\n")

# ==========================================
# CHART 0: NORMALIZED STABILITY QUADRANT MAP
# ==========================================
print("Generating Normalized Stability Quadrant Map (Chart 0)...")
df_stab = pd.DataFrame(stability_details.values())
max_x = max(130.0, df_stab["struct_ratio"].max() * 1.32)
max_y = max(130.0, df_stab["effort_ratio"].max() * 1.28)

fig, ax = plt.subplots(figsize=(11.5, 7.5))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor("#ffffff")

# Shaded quadrants (normalized at 100% of allowed threshold)
ax.axvspan(0, 100, ymin=0, ymax=100/max_y, color="#e8f5e9", alpha=0.65, zorder=0)
ax.axvspan(100, max_x, ymin=0, ymax=100/max_y, color="#ffebee", alpha=0.45, zorder=0)
ax.axvspan(0, 100, ymin=100/max_y, ymax=1, color="#fff3e0", alpha=0.55, zorder=0)
ax.axvspan(100, max_x, ymin=100/max_y, ymax=1, color="#fce4ec", alpha=0.45, zorder=0)

ax.axvline(100, color="#37474f", linestyle="--", linewidth=1.6, zorder=2)
ax.axhline(100, color="#37474f", linestyle="--", linewidth=1.6, zorder=2)

# Quadrant labels
ax.text(max_x * 0.02, max_y * 0.96, f"REJECTED: Training Effort Unstable\n(Estimators / Steps CV > {THRESH_EFFORT:.0f}%)",
        fontsize=13, fontweight="bold", color="#e65100", va="top")
ax.text(max_x * 0.98, max_y * 0.96, "REJECTED: Dual Instability",
        fontsize=13, fontweight="bold", color="#ad1457", ha="right", va="top")
ax.text(max_x * 0.02, max_y * 0.03, "APPROVED ZONE\n(Both CV <= 100% of Limit)",
        fontsize=13, fontweight="bold", color="#2e7d32", va="bottom")
ax.text(max_x * 0.98, max_y * 0.03, f"REJECTED: Structural / LR Unstable\n(Depth/Width CV > {THRESH_DEPTH:.0f}% or LR CV > {THRESH_LR:.0f}%)",
        fontsize=13, fontweight="bold", color="#c62828", ha="right", va="bottom")

app_df = df_stab[df_stab["is_approved"]]
rej_df = df_stab[~df_stab["is_approved"]]

ax.scatter(app_df["struct_ratio"], app_df["effort_ratio"], color=COLOR_BOOST, s=180,
           edgecolor="black", linewidth=1.1, zorder=5, label=f"Approved ({len(app_df)} models)")
ax.scatter(rej_df["struct_ratio"], rej_df["effort_ratio"], color="#d32f2f", marker="X", s=170,
           edgecolor="black", linewidth=0.9, zorder=5, label=f"Rejected ({len(rej_df)} models)")

ax.set_xlim(0, max_x)
ax.set_ylim(0, max_y)
ax.tick_params(axis='both', labelsize=14)
ax.set_xlabel("Normalized Structural / LR Dispersion (% of Max Allowed CV)", fontsize=16, fontweight="bold", color="#004d40")
ax.set_ylabel("Normalized Training Effort Dispersion (% of Max Allowed CV)", fontsize=16, fontweight="bold", color="#004d40")
ax.set_title("Normalized Cross-Fold Stability Quadrant Map (Boosting Models)", fontsize=18, fontweight="bold", color="#004d40", pad=14)
ax.legend(loc="upper right", bbox_to_anchor=(0.985, 0.88), frameon=True, facecolor="white", framealpha=0.95, fontsize=13.5)
ax.grid(True, linestyle=":", alpha=0.5)

# (dx, dy, alineación): desplazamiento en PUNTOS desde el marcador. dy > 0 sube, dx > 0 va a la derecha.
# Valores iniciales calculados a ojo desde tu imagen; los nombres deben coincidir con display_name.
DEFAULT_LABEL = (11, 0, "left")
LABEL_OFFSETS = {
    "ExtraTrees":        (11,   5, "left"),    # sube un poco para no tocar el marcador de CatBoost
    "XGBoost":           (-11,  0, "right"),   # a la izquierda del marcador
    "CatBoost + BT":     (0,   16, "center"),  # encima del marcador (no cruza la línea de 100%)
    "HistGradient + BT": (40, -15, "right"),   # debajo, terminando antes de la línea de 100%
    "LightGBM":          (-11,  8, "right"),   # arriba a la izquierda (fuera de ambas líneas punteadas)
    "HistGradient":      (11,   5, "left"),
    "LightGBM + BT":     (11,  -4, "left"),
    #"NGBoost + BT":      (12,   8, "left"),
    #"NGBoost":           (12,  -8, "left"),
}

_ng = df_stab[df_stab["display_name"].isin(["NGBoost", "NGBoost + BT"])] \
        .sort_values("struct_ratio")["display_name"].tolist()
LABEL_OFFSETS[_ng[0]] = (-11, 0, "right")   # marcador izquierdo -> etiqueta a su izquierda
LABEL_OFFSETS[_ng[1]] = (11,  0, "left")    # marcador derecho  -> etiqueta a su derecha

for _, r in df_stab.iterrows():
    dx, dy, ha = LABEL_OFFSETS.get(r["display_name"], DEFAULT_LABEL)
    ax.annotate(
        r["display_name"],
        xy=(r["struct_ratio"], r["effort_ratio"]),
        xytext=(dx, dy), textcoords="offset points",
        fontsize=13,
        fontweight="bold" if r["is_approved"] else "normal",
        color="#1b5e20" if r["is_approved"] else "#b71c1c",
        ha=ha, va="center", zorder=6,
    )

plt.savefig(output_path(FIGURES_DIR, "4_0_Stability_Quadrants.png"), dpi=DPI_QUALITY, bbox_inches='tight')
plt.close(fig)

# ==========================================
# 3. CHART 1 & 2: STATISTICAL VALIDATION WITH ALL MODELS AND BOOSTS
# ==========================================
print("Generating Statistical Validation Charts (4_1 and 4_2)...")
# Usamos df_all para no inflar la correlación con los filtrados
rho_lrap, _ = spearmanr(df_all['Ofus_PerfectMatch'], df_all['Ofus_LRAP'])
rho_rloss, _ = spearmanr(df_all['Ofus_PerfectMatch'], df_all['Ofus_RankingLoss'])

sns.set_theme(style="whitegrid", rc={"axes.facecolor": "#ffffff", "figure.facecolor": BG_COLOR})

# Márgenes dinámicos para que adjust_text tenga espacio incluso si cambian los resultados
min_x = df_all['Ofus_PerfectMatch'].min() - 4
max_x = df_all['Ofus_PerfectMatch'].max() + 4

def dodge_markers(ax, x, y, diam_pt, iters=400):
    """Separa lo mínimo necesario los marcadores que se solapan (distancias en puntos de impresión)."""
    k = ax.figure.dpi / 72.0
    P0 = ax.transData.transform(np.column_stack([x, y])) / k     # posiciones reales, en puntos
    P = P0.copy()
    n = len(P)
    for _ in range(iters):
        moved = False
        for i in range(n):
            for j in range(i + 1, n):
                d = P[j] - P[i]
                dist = np.hypot(d[0], d[1])
                if dist < diam_pt:
                    u = d / dist if dist > 1e-9 else np.array([1.0, 0.0])   # empate exacto: separa en horizontal
                    shift = (diam_pt - dist) / 4
                    P[i] -= u * shift
                    P[j] += u * shift
                    moved = True
        if not moved:
            break
        P += (P0 - P) * 0.01 # tira suave hacia la posición real
    out = ax.transData.inverted().transform(P * k)
    return out[:, 0], out[:, 1]

import matplotlib.patches as mpatches

def draw_model_key(ax, df, x_right, y_top, ncols=3, fontsize=7.0):
    """Clave 'número  modelo' dentro del eje, con la leyenda de familias sobre el borde superior.
    x_right, y_top: esquina superior derecha de la caja, en fracción del eje (crece hacia la izquierda y hacia abajo)."""
    fig = ax.figure
    renderer = fig.canvas.get_renderer()
    pt = 72.0 / fig.dpi                                       # píxeles -> puntos
    ax_w, ax_h = ax.bbox.width * pt, ax.bbox.height * pt      # tamaño del eje en puntos

    def text_w(s):                                            # ancho real del texto en puntos (+3% de margen)
        t = ax.text(0, 0, s, fontsize=fontsize, fontweight='bold')
        w = t.get_window_extent(renderer).width * pt * 1.03
        t.remove()
        return w

    def fam_color(f):
        return COLOR_BOOST if f == 'Boosting' else COLOR_NN

    d = df.sort_values('Fig_ID')
    items = [f"{r.Fig_ID}  {r.Fig_Label}" for r in d.itertuples()]
    nrows = int(np.ceil(len(items) / ncols))
    cols = [items[i:i + nrows] for i in range(0, len(items), nrows)]
    col_w = [max(text_w(s) for s in c) for c in cols]
    line_h, pad, pad_top, gap = fontsize * 1.4, 5, 8, 10     # alto de fila, márgenes y espacio entre columnas (pt)

    fams = list(dict.fromkeys(d['Family']))                   # familias en orden de aparición
    hdr_w = [9 + text_w(f) for f in fams]                     # punto (6 pt) + espacio (3 pt) + texto
    hdr_total = sum(hdr_w) + 12 * (len(fams) - 1)
    body_w = sum(col_w) + gap * (len(col_w) - 1)
    box_w = max(body_w, hdr_total + 8) + 2 * pad
    box_h = nrows * line_h + pad + pad_top
    x_left, y_bot = x_right - box_w / ax_w, y_top - box_h / ax_h
    if y_bot < 0:
        print(f"Aviso: la clave se sale por abajo del eje; sube y_top (ahora {y_top:.2f}).")

    ax.add_patch(mpatches.Rectangle((x_left, y_bot), box_w / ax_w, box_h / ax_h, transform=ax.transAxes,
                                    facecolor='white', edgecolor='#b0bec5', linewidth=0.8, alpha=0.95, zorder=8))

    x_cols = [x_left + (pad + sum(col_w[:c]) + gap * c) / ax_w for c in range(len(cols))]
    for k, row in enumerate(d.itertuples()):
        c, r = divmod(k, nrows)                               # llena por columnas: 1, 2, 3... hacia abajo
        ax.text(x_cols[c], y_top - (pad_top + (r + 0.5) * line_h) / ax_h, items[k], transform=ax.transAxes,
                ha='left', va='center', fontsize=fontsize, fontweight='bold',
                color=fam_color(row.Family), zorder=10)

    # Leyenda de familias integrada, centrada sobre el borde superior de la caja
    hx = x_left + (pad + 4) / ax_w
    ax.add_patch(mpatches.Rectangle((hx - 3 / ax_w, y_top - 0.5 * line_h / ax_h), (hdr_total + 6) / ax_w,
                                    line_h / ax_h, transform=ax.transAxes, facecolor='white',
                                    edgecolor='none', zorder=9))
    for f, w in zip(fams, hdr_w):
        ax.scatter([hx + 3 / ax_w], [y_top], transform=ax.transAxes, s=36, c=[fam_color(f)],
                   edgecolor='black', linewidth=0.6, zorder=11, clip_on=False)
        ax.text(hx + 9 / ax_w, y_top, f, transform=ax.transAxes, ha='left', va='center',
                fontsize=fontsize, fontweight='bold', color='#37474f', zorder=11)
        hx += (w + 12) / ax_w

# ==========================================
# CHART 4_1: PERFECT MATCH VS LRAP
# ==========================================
# IDs numéricos para las figuras (1 = mayor Perfect Match)
df_all['Fig_ID'] = df_all['Ofus_PerfectMatch'].rank(ascending=False, method='first').astype(int)
df_all['Fig_Label'] = (df_all['Model_Clean'].astype(str)
                       .str.replace(" + backtranslation", " + BT", regex=False)
                       .str.replace(" Puro", "", regex=False))

# IDs numéricos (1 = mayor Perfect Match); los empates se desempatan por nombre, así que no cambian entre ejecuciones
order = df_all.sort_values(['Ofus_PerfectMatch', 'Fig_Label'], ascending=[False, True]).index
df_all.loc[order, 'Fig_ID'] = np.arange(1, len(order) + 1)
df_all['Fig_ID'] = df_all['Fig_ID'].astype(int)

key_text = "; ".join(f"{r.Fig_ID} = {r.Fig_Label}" for r in df_all.sort_values('Fig_ID').itertuples())
print("Clave para el pie de figura:\n" + key_text)

FIG_W, FIG_H = 7.0, 6.0
fig1, ax1 = plt.subplots(figsize=(FIG_W, FIG_H))
fig1.subplots_adjust(left=0.11, right=0.97, bottom=0.10, top=0.93) 
fig1.patch.set_facecolor(BG_COLOR)

y_min_lrap, y_max_lrap = df_all['Ofus_LRAP'].min(), df_all['Ofus_LRAP'].max() 
pad_lrap = (y_max_lrap - y_min_lrap) * 0.08                                     
ax1.set_xlim(min_x, max_x)                                                      
ax1.set_ylim(y_min_lrap - pad_lrap, y_max_lrap + pad_lrap)                     

# CAMBIO: posiciones de dibujo sin solapamiento
MARKER_S = 140                      
DIAM_PT = np.sqrt(MARKER_S) - 1.5
df_all['x_plot'], df_all['y_plot'] = dodge_markers(ax1, df_all['Ofus_PerfectMatch'].values,
                                                   df_all['Ofus_LRAP'].values, DIAM_PT)
print(f"4_1 - desplazamiento máx.: {np.abs(df_all['x_plot'] - df_all['Ofus_PerfectMatch']).max():.2f} pts de Perfect Match, "
      f"{np.abs(df_all['y_plot'] - df_all['Ofus_LRAP']).max():.3f} de LRAP")

sns.regplot(ax=ax1, data=df_all, x='Ofus_PerfectMatch', y='Ofus_LRAP', scatter=False,
            color='#455a64', line_kws={'linestyle': '--', 'linewidth': 1.2})
sns.scatterplot(ax=ax1, data=df_all, x='x_plot', y='y_plot', hue='Family',    
                palette=PALETTE, s=MARKER_S, alpha=1.0, edgecolor='black', linewidth=0.7, legend=False, zorder=5)

ax1.set_title(f"Perfect Match @ 2N vs LRAP (Spearman's Rho = {rho_lrap:.3f})",
              fontsize=10, fontweight='bold', color='#004d40', pad=8)
ax1.set_xlabel('Perfect Match @ 2N (%)', fontsize=9, fontweight='bold', color='#004d40')
ax1.set_ylabel('LRAP Score (Global Precision)', fontsize=9, fontweight='bold', color='#004d40')
ax1.tick_params(axis='both', labelsize=8)

for row in df_all.itertuples():
    ax1.text(row.x_plot, row.y_plot, str(row.Fig_ID),                           
             ha='center', va='center', fontsize=6.5, fontweight='bold', color='white', zorder=7)

draw_model_key(ax1, df_all, x_right=0.985, y_top=0.31, ncols=3, fontsize=7.0)

plt.savefig(output_path(FIGURES_DIR, "4_1_Validation_PM_vs_LRAP.png"), dpi=DPI_QUALITY, bbox_inches='tight')   
plt.close(fig1)
print("Saved: 4_1_Validation_PM_vs_LRPAP.png")

# ==========================================
# CHART 4_2: PERFECT MATCH VS RANKING LOSS
# ==========================================
fig2, ax2 = plt.subplots(figsize=(FIG_W, FIG_H))
fig2.subplots_adjust(left=0.11, right=0.97, bottom=0.10, top=0.93)
fig2.patch.set_facecolor(BG_COLOR)

y_min_rl, y_max_rl = df_all['Ofus_RankingLoss'].min(), df_all['Ofus_RankingLoss'].max()
pad_rl = (y_max_rl - y_min_rl) * 0.08
ax2.set_xlim(min_x, max_x)
ax2.set_ylim(y_min_rl - pad_rl, y_max_rl + pad_rl)

# Posiciones de dibujo sin solapamiento (columnas propias para no pisar las del 4_1)
df_all['x_plot2'], df_all['y_plot2'] = dodge_markers(ax2, df_all['Ofus_PerfectMatch'].values,
                                                     df_all['Ofus_RankingLoss'].values, DIAM_PT)
print(f"4_2 - desplazamiento máx.: {np.abs(df_all['x_plot2'] - df_all['Ofus_PerfectMatch']).max():.2f} pts de Perfect Match, "
      f"{np.abs(df_all['y_plot2'] - df_all['Ofus_RankingLoss']).max():.3f} de Ranking Loss")

sns.regplot(ax=ax2, data=df_all, x='Ofus_PerfectMatch', y='Ofus_RankingLoss', scatter=False,
            color='#455a64', line_kws={'linestyle': '--', 'linewidth': 1.2})
sns.scatterplot(ax=ax2, data=df_all, x='x_plot2', y='y_plot2', hue='Family',
                palette=PALETTE, s=MARKER_S, alpha=1.0, edgecolor='black', linewidth=0.7, legend=False, zorder=5)

ax2.set_title(f"Perfect Match @ 2N vs Ranking Loss (Spearman's Rho = {rho_rloss:.3f})",
              fontsize=10, fontweight='bold', color='#004d40', pad=8)
ax2.set_xlabel('Perfect Match @ 2N (%)', fontsize=9, fontweight='bold', color='#004d40')
ax2.set_ylabel('Ranking Loss (Ordering Error)', fontsize=9, fontweight='bold', color='#004d40')
ax2.tick_params(axis='both', labelsize=8)

for row in df_all.itertuples():
    ax2.text(row.x_plot2, row.y_plot2, str(row.Fig_ID),
             ha='center', va='center', fontsize=6.5, fontweight='bold', color='white', zorder=7)

draw_model_key(ax2, df_all, x_right=0.985, y_top=0.975, ncols=3, fontsize=7.0)

plt.savefig(output_path(FIGURES_DIR, "4_2_Validation_PM_vs_RankingLoss.png"), dpi=DPI_QUALITY, bbox_inches='tight')
plt.close(fig2)
print("Saved: 4_2_Validation_PM_vs_RankingLoss.png")

# ==========================================
# 4. CHART 3: PARETO FRONTIER
# ==========================================
print("Generating Pareto Frontier Chart (4_3)...")
def identify_pareto(df_p):
    pareto_efficient = []
    for i, row_i in df_p.iterrows():
        dominated = False
        for j, row_j in df_p.iterrows():
            if i != j:
                if (row_j['Ofus_PerfectMatch'] >= row_i['Ofus_PerfectMatch'] and row_j['time_per_item'] <= row_i['time_per_item']) and \
                   (row_j['Ofus_PerfectMatch'] > row_i['Ofus_PerfectMatch'] or row_j['time_per_item'] < row_i['time_per_item']):
                    dominated = True
                    break
        pareto_efficient.append(not dominated)
    df_p['pareto'] = pareto_efficient
    return df_p

df = identify_pareto(df)

fig, ax = plt.subplots(figsize=(12.5, 8.5))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor("#ffffff")

sns.scatterplot(data=df[~df['pareto']], x='time_per_item', y='Ofus_PerfectMatch', hue='Family',
                palette=PALETTE, s=140, alpha=0.72, edgecolor='black', linewidth=0.8, legend=True, ax=ax)
sns.scatterplot(data=df[df['pareto']], x='time_per_item', y='Ofus_PerfectMatch', hue='Family',
                palette=PALETTE, s=280, alpha=0.98, edgecolor='black', linewidth=1.3, legend=False, zorder=5, ax=ax)

pareto_df = df[df['pareto']].sort_values(by='time_per_item')
ax.plot(pareto_df['time_per_item'], pareto_df['Ofus_PerfectMatch'], color='#546e7a', linestyle='--', alpha=0.85, linewidth=2.2, zorder=2)

# Límites dinámicos en espacio logarítmico (elimina el bloque vacío en 10^-7 y se adapta a corridas futuras)
min_t = max(df['time_per_item'].min(), 1e-9)
max_t = df['time_per_item'].max()
span_log = max(np.log10(max_t) - np.log10(min_t), 1.0)
x_min_dyn = 10 ** (np.log10(min_t) - 0.08 * span_log)
x_max_dyn = 10 ** (np.log10(max_t) + 0.28 * span_log)

y_min_dyn = df['Ofus_PerfectMatch'].min() - 5
y_max_dyn = df['Ofus_PerfectMatch'].max() + 8

ax.set_xscale('log')
ax.set_xlim(x_min_dyn, x_max_dyn)
ax.set_ylim(y_min_dyn, y_max_dyn)

ax.tick_params(axis='both', labelsize=14)
ax.set_xlabel("Time per Item (seconds, logarithmic scale)", fontsize=16, fontweight='bold', color='#004d40')
ax.set_ylabel("Perfect Match @ 2N (%)", fontsize=16, fontweight='bold', color='#004d40')
ax.set_title("Pareto Frontier: Accuracy vs. Inference Latency (Stable Models Only)", fontsize=18, fontweight='bold', color='#004d40', pad=14)
ax.legend(title="Model Family", loc='lower right', frameon=True, facecolor='white', framealpha=0.95, fontsize=13.5, title_fontsize=14)
ax.grid(True, which="major", linestyle="-", alpha=0.45)
ax.grid(True, which="minor", linestyle=":", alpha=0.25)

x_off_f = 10 ** (0.012 * (np.log10(x_max_dyn) - np.log10(x_min_dyn))) # ~1.2% del ancho del eje, en escala log
# Etiquetas con posición manual para no cruzar la línea de la frontera y para separar pares pegados
manual = {
    'ExtraTrees': (0, 20, 'center'), # encima del marcador, fuera de la línea punteada
    'TFIDF_Lex':  (-6, 20, 'left'), # idem
}
par = df[df['Model_Clean'].isin(['Dice_Lex', 'Jaccard_Lex'])].sort_values('time_per_item')['Model_Clean'].tolist()
if len(par) == 2:
    manual[par[0]] = (-11, 0, 'right')   # marcador izquierdo, etiqueta a su izquierda
    manual[par[1]] = (11, 0, 'left')     # marcador derecho, etiqueta a su derecha
texts_pareto = []
for _, row in df.iterrows():
    c_text = PALETTE[row['Family']]
    weight = 'bold' if row['pareto'] else 'normal'
    fsize = 13.5 if row['pareto'] else 12.5
    nombre_corto = str(row['Model_Clean']).replace(" + backtranslation", " + BT").replace(" Puro", "")
    if nombre_corto in manual:
        dx, dy, ha = manual[nombre_corto]
        ax.annotate(nombre_corto, xy=(row['time_per_item'], row['Ofus_PerfectMatch']),
                    xytext=(dx, dy), textcoords='offset points', ha=ha, va='center',
                    fontsize=fsize, fontweight=weight, color=c_text, zorder=6)
    else:
        texts_pareto.append(
            ax.text(row['time_per_item'] * x_off_f, row['Ofus_PerfectMatch'], nombre_corto,
                    fontsize=fsize, fontweight=weight, color=c_text,
                    ha='left', va='center', zorder=6)
        )

adjust_text(
    texts_pareto,
    x=df['time_per_item'].values,
    y=df['Ofus_PerfectMatch'].values,
    ax=ax,
    expand_text=(1.35, 1.5),
    expand_points=(1.8, 2.0),
    force_text=(0.75, 0.9),
    force_points=(0.8, 0.95),
    lim=1500
)

fig.savefig(output_path(FIGURES_DIR, "4_3_Pareto_Frontier.png"), dpi=DPI_QUALITY, bbox_inches='tight')
plt.close(fig)
print("Saved: 4_3_Pareto_Frontier.png")

# ==========================================
# 5. CHART 4: NORMALIZED EFFICIENCY RANKING
# ==========================================
print("Generating Efficiency Ranking Chart (4_4)...")
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

# Altura dinámica para adaptarse a cualquier cantidad de modelos sobrevivientes
fig_height = max(8.5, len(df) * 0.58)
fig, ax = plt.subplots(figsize=(12.5, fig_height))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor("#ffffff")

denom_acc = df['Ofus_PerfectMatch'].max() - df['Ofus_PerfectMatch'].min()
acc_norm = (df['Ofus_PerfectMatch'] - df['Ofus_PerfectMatch'].min()) / denom_acc if denom_acc > 0 else 1.0

time_log = np.log10(df['time_per_item'] + 1)
denom_time = time_log.max() - time_log.min()
time_norm = 1.0 - ((time_log - time_log.min()) / denom_time) if denom_time > 0 else 1.0

df['efficiency_score'] = (0.7 * acc_norm + 0.3 * time_norm) * 100
df_ranked = df.sort_values(by='efficiency_score', ascending=True)

labels_clean = [
    str(m).replace(" + backtranslation", " + BT").replace(" Puro", "")
    for m in df_ranked['Model_Clean']
]
bar_colors = [PALETTE[row['Family']] for _, row in df_ranked.iterrows()]

bars = ax.barh(labels_clean, df_ranked['efficiency_score'], color=bar_colors, alpha=0.88, height=0.72, edgecolor='black', linewidth=0.6)

cutoff_score = 50.0
ax.axvline(cutoff_score, color='#263238', linestyle='--', linewidth=1.8, zorder=4)

for bar in bars:
    width = bar.get_width()
    ax.annotate(
        f"{width:.1f}",
        (width, bar.get_y() + bar.get_height() / 2),
        xytext=(8, 0),
        textcoords="offset points",
        ha='left',
        va='center',
        fontsize=13.5,
        fontweight='bold',
        color='#1b262c',
        zorder=5
    )

ax.tick_params(axis='y', labelsize=14, colors='#004d40')
ax.tick_params(axis='x', labelsize=14, colors='#004d40')
ax.set_xlabel("Efficiency Score (0 = Worst, 100 = Ideal)", fontsize=16, fontweight='bold', color='#004d40')
ax.set_title("Normalized Efficiency Ranking (Stable Models Only)", fontsize=18, fontweight='bold', color='#004d40', pad=14)
ax.set_xlim(0, 115)
ax.grid(True, axis='x', linestyle=':', alpha=0.5)

legend_elements = [
    Patch(facecolor=PALETTE['Neural & Lexical'], edgecolor='black', alpha=0.88, label='Neural & Lexical'),
    Patch(facecolor=PALETTE['Boosting'], edgecolor='black', alpha=0.88, label='Boosting'),
    Line2D([0], [0], color='#263238', linestyle='--', linewidth=1.8, label=f'Cutoff Line (Score = {cutoff_score:.0f})')
]
ax.legend(handles=legend_elements, loc='lower right', fontsize=13.5, frameon=True, facecolor='white', framealpha=0.95)

plt.tight_layout()
plt.savefig(output_path(FIGURES_DIR, "4_4_Efficiency_Ranking.png"), dpi=DPI_QUALITY, bbox_inches='tight')
plt.close(fig)
print("Saved: 4_4_Efficiency_Ranking.png")

# ==========================================
# 6. LATEX EXPORT & BEST-FOLD PARAMS FOR v2_configuration.py
# ==========================================

print("\n\nLATEX BLOCK READY FOR OVERLEAF (Committee Selection):\n\n")
print(
    "Beyond standard efficiency metrics, we evaluated the cross-fold hyperparameter stability of the Boosting candidates "
    "using the Coefficient of Variation ($\\mathrm{CV} = (\\sigma / \\mu) \\times 100$) across the 5 validation folds. "
    "Two stability dimensions were enforced: (i) \\textbf{Structural Complexity}, measuring consistency in tree depth "
    "(\\texttt{max\\_depth}/\\texttt{depth}) or network width ($n_d$) with a maximum dispersion threshold of "
    f"${THRESH_DEPTH:.1f}\\%$ (or ${THRESH_LR:.1f}\\%$ for \\texttt{{learning\\_rate}} when depth is not tuned), and "
    "(ii) \\textbf{Training Effort}, measuring consistency in boosting iterations (\\texttt{n\\_estimators}/\\texttt{iterations}/\\texttt{max\\_iter}) "
    f"or decision steps ($n_{{\\text{{steps}}}}$) with a maximum threshold of ${THRESH_EFFORT:.1f}\\%$. "
    "Any candidate exceeding these dispersion limits was pruned prior to committee assembly:\n"
)
print("\\begin{itemize}[noitemsep,topsep=0pt]")

survivors_for_config = []

for model_name, info in stability_details.items():
    disp = info["display_name"]
    s_txt = info["struct_latex"]
    e_txt = info["effort_latex"]

    if not info["is_approved"]:
        print(f"    \\item \\emph{{{disp}}} $\\rightarrow$ \\textbf{{Decision: Discard.}} {s_txt} {e_txt} Rejected by cross-fold variance guillotine.")
    else:
        row_df = df[df['Model'] == model_name]
        eff = float(row_df['efficiency_score'].values[0]) if not row_df.empty else 0.0
        is_pareto = bool(row_df['pareto'].values[0]) if not row_df.empty else False
        pareto_note = " Lies on the Pareto frontier." if is_pareto else ""

        if eff >= cutoff_score:
            print(f"    \\item \\emph{{{disp}}} $\\rightarrow$ \\textbf{{Decision: Keep.}} {s_txt} {e_txt} Normalized efficiency score: ${eff:.1f}$.{pareto_note}")
            survivors_for_config.append((model_name, info, eff))
        else:
            print(f"    \\item \\emph{{{disp}}} $\\rightarrow$ \\textbf{{Decision: Discard.}} {s_txt} {e_txt} Efficiency score (${eff:.1f}$) fell below the $50.0$ cutoff.")

print("\\end{itemize}\n")

print("=" * 75)
print("BEST-FOLD HYPERPARAMETERS FOR v2_configuration.py (Min Validation Loss):")
print("=" * 75)
for model_name, info, eff in survivors_for_config:
    bf = info["best_fold"]
    print(f"# {info['display_name']} | Efficiency: {eff:.1f} | Best Fold: {bf['fold']} (Val Loss: {bf['loss']:.4f})")
    print(f"PARAMS_{model_name.upper().replace(' ', '_').replace('+', 'BT')} = {bf['params']}\n")


print(f"Saved: {REPORT_TXT}")
print("\nProcess completed successfully! All charts reflect only robust models.")
sys.stdout = logger.terminal
logger.close()