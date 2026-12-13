#2_c2m2_data_augmentation.py
# #last version: 08 dec 13:00
"""
================================================================================
ADVERTENCIA DE REPRODUCIBILIDAD Y METODOLOGÍA — 2_c2m2_data_augmentation.py
================================================================================
1. NO RE-EJECUTAR PARA EXPERIMENTOS REPLICABLES (CONGELAR SALIDA):
   Este script construye el dataset sintético ('datos_sinteticos_backtranslation.py')
   y NO forma parte del pipeline determinista de entrenamiento. Para garantizar
   replicabilidad exacta en las fases posteriores (Boosting, Optuna y Comités), NO se
   debe volver a ejecutar; se debe utilizar directamente el archivo .py ya generado y
   congelado como insumo estático (al igual que 'datos.py').

2. POR QUÉ ESTE SCRIPT NO ES 100 % DETERMINISTA:
   - Dependencia de API externa en vivo (GoogleTranslator): Las peticiones HTTP se
     procesan en los servidores externos de Google Translate. Debido a actualizaciones
     continuas en sus modelos de traducción, balanceo de carga y pruebas A/B, una misma
     oración puede retornar ligeras variaciones de sinónimos, conectores o puntuación
     entre distintas ejecuciones. Fijar una semilla local (random.seed) NO congela ni
     afecta las respuestas de la API externa.
   - Respaldo silencioso ante fallos de red (try / except): Si durante una corrida
     ocurre un microcorte de conexión o un bloqueo temporal por límite de consultas
     (rate limit), el bloque 'except' captura el error y guarda 'texto_original' sin
     detener el proceso. Esto puede hacer que un control quede sin traducir en una
     ejecución y sí se traduzca en otra, alterando el diccionario resultante.

3. DETERMINISMO DE LA SELECCIÓN Y CRITERIO DE CORTE:
   - La selección de controles SÍ es 100 % determinista mientras 'datos.py' no cambie.
   - Con UMBRAL_MINORIAS = 30 (justificado mediante Análisis Exploratorio de Datos (EDA)
     dada la discontinuidad empírica entre los dominios minoritarios <= 18 y el bloque
     intermedio >= 41), se aíslan exactamente 2 dominios ('CULTURE AND SOCIETY' con 18
     controles y 'LEGAL AND REGULATORY FRAMEWORK' con 15), obteniendo 31 controles
     únicos tras la unión multietiqueta.
   - Nota para futuras ediciones: Para calcular este umbral de forma analítica sin
     constantes empíricas en nuevas versiones del Ground Truth, reemplazar este corte
     por el criterio de desbalance multietiqueta de Charte et al. (2015) [MLSMOTE]:
     IRLbl(y) > MeanIR (equivalente a frecuencia < media armónica H de frecuencias).
================================================================================
"""

import os
import sys
import time
import json
import random
import importlib.util
from collections import Counter
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from output_paths import DATA_DIR, FIGURES_DIR, ensure_output_dirs, output_path

ensure_output_dirs()
# Permite importar datos.py (data/) y el diccionario congelado (outputs/data/)
# desde cualquier directorio de trabajo.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))
sys.path.insert(0, DATA_DIR)

print('\n\nC2M2 Selective Back-Translation & Distribution Analysis\n\n')

SOLO_GRAFICOS = True   # Cambia a False solo si necesitas regenerar datos_sinteticos_backtranslation.py
DPI_GRAFICOS = 800     # Resolución de exportación para figuras (800 DPI)
UMBRAL_MINORIAS = 30   # Dominios con menos de 30 controles reciben aumento de datos
nombre_archivo = output_path(DATA_DIR, "datos_sinteticos_backtranslation.py")

# ==========================================
# 1. CARGA DE DATOS DESDE datos.py
# ==========================================
print("Importing Ground Truth and control texts from datos.py...")
from datos import c2m2_ground_truth, raw_descripcion_c2m2

if not SOLO_GRAFICOS:

    # ==========================================
    # 2. ANÁLISIS Y SELECCIÓN DE CONTROLES CRÍTICOS
    # ==========================================
    print("Analyzing pure class imbalance...")

    todos_los_dominios = []
    for dominios in c2m2_ground_truth.values():
        todos_los_dominios.extend(dominios)

    frecuencia_dominios = Counter(todos_los_dominios)

    # Definimos el umbral: Dominios con menos de 30 controles necesitan aumento
    dominios_minoritarios = {dom for dom, count in frecuencia_dominios.items() if count < UMBRAL_MINORIAS}

    # Extraemos los IDs exactos que vamos a parafrasear
    controles_a_parafrasear = []
    for id_c, dominios in c2m2_ground_truth.items():
        if any(d in dominios_minoritarios for d in dominios):
            controles_a_parafrasear.append(id_c)

    print(f"Identified {len(controles_a_parafrasear)} critical controls for Data Augmentation.")

    # ==========================================
    # 3. TRADUCCIÓN INVERSA (BACK-TRANSLATION)
    # ==========================================
    print("\nSTARTING DATA AUGMENTATION VIA BACK-TRANSLATION...")
    tiempo_inicio = time.time()

    # ------------------------------------------
    # Network safeguard for Google Translate
    #
    # The HTML endpoint used by deep-translator (translate.google.com/m) answers
    # 429 + CAPTCHA when it detects automated traffic and does not accept a
    # timeout (it can hang forever). We use Google's JSON endpoint instead,
    # which returns the translation in structured form, with:
    #
    #   * rate limit: Google tolerates ~5 requests/second; every back-translation
    #     costs 2 requests (en->es, es->en), so each request is spaced 1/MAX_RPS
    #     plus a small jitter to avoid bursts.
    #   * per-request timeout
    #   * retries with exponential backoff + jitter
    #   * two alternative endpoints
    #   * recovery of the previous run's dictionary + incremental save
    # ------------------------------------------
    MAX_RPS = 5
    _INTERVALO_MIN = 1.0 / MAX_RPS
    _JITTER = 0.15
    _REQUEST_TIMEOUT = 20
    MAX_REINTENTOS = 6
    ESPERA_BASE = 5
    ESPERA_MAXIMA = 120

    import requests

    _ultima_peticion = 0.0
    _sesion = requests.Session()
    _sesion.headers.update({
        "User-Agent": ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"),
        "Accept-Language": "en-US,en;q=0.9,es;q=0.8",
    })

    _ENDPOINTS = (
        "https://translate.googleapis.com/translate_a/single",
        "https://clients5.google.com/translate_a/t",
    )

    def _respetar_limite():
        """Space requests so MAX_RPS (5 req/s) is never exceeded."""
        global _ultima_peticion
        espera = _INTERVALO_MIN + random.uniform(0, _JITTER)
        transcurrido = time.time() - _ultima_peticion
        if transcurrido < espera:
            time.sleep(espera - transcurrido)
        _ultima_peticion = time.time()

    def _extraer_traduccion(payload):
        """Normalize the response of the two Google JSON endpoints."""
        if isinstance(payload, list) and payload:
            if isinstance(payload[0], list):
                # translate_a/single: [[[texto, original, ...], ...], ...]
                return "".join(seg[0] for seg in payload[0] if seg and seg[0])
            if isinstance(payload[0], str):
                # translate_a/t: ["texto traducido"]
                return payload[0]
        raise ValueError(f"Unexpected Google Translate response: {str(payload)[:200]}")

    def traducir_con_limites(texto, source, target):
        """Translate with timeout, rate limit (<= 5 req/s) and retries.

        If an endpoint fails (429, CAPTCHA, timeout...), the next one is tried.
        After exhausting the retries it raises RuntimeError so the main loop
        keeps the previous translation or the original text.
        """
        if not texto or not texto.strip():
            return texto

        ultimo_error = None
        for intento in range(1, MAX_REINTENTOS + 1):
            for endpoint in _ENDPOINTS:
                _respetar_limite()
                try:
                    respuesta = _sesion.get(
                        endpoint,
                        params={"client": "gtx", "sl": source, "tl": target,
                                "dt": "t", "q": texto},
                        timeout=_REQUEST_TIMEOUT,
                    )
                    if respuesta.status_code == 429:
                        raise RuntimeError("HTTP 429 (too many requests / CAPTCHA)")
                    respuesta.raise_for_status()
                    traduccion = _extraer_traduccion(respuesta.json())
                    if traduccion and traduccion.strip():
                        return traduccion.strip()
                    raise ValueError("empty translation")
                except (requests.RequestException, RuntimeError, ValueError, KeyError, TypeError) as e:
                    ultimo_error = f"{endpoint}: {e}"

            if intento < MAX_REINTENTOS:
                espera = min(ESPERA_MAXIMA, ESPERA_BASE * (2 ** (intento - 1)))
                espera += random.uniform(0, 2)
                print(f"   ⚠️  Retry {intento}/{MAX_REINTENTOS} in {espera:.1f}s... ({ultimo_error})")
                time.sleep(espera)

        raise RuntimeError(f"Could not translate after {MAX_REINTENTOS} attempts: {ultimo_error}")

    def cargar_diccionario_previo(ruta):
        """Recovers translations from a previous run, if the file exists."""
        if not os.path.exists(ruta):
            return {}
        try:
            spec = importlib.util.spec_from_file_location("datos_sinteticos_previos", ruta)
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            datos_previos = getattr(modulo, "diccionario_sintetico", {})
            return datos_previos if isinstance(datos_previos, dict) else {}
        except Exception as e:
            print(f"   ⚠️  Could not read previous dictionary: {e}")
            return {}

    def guardar_diccionario(ruta, diccionario):
        """Saves the full dictionary (called after every control)."""
        with open(ruta, "w", encoding="utf-8") as f:
            f.write("# Datos sintéticos generados por Traducción Inversa (Back-translation)\n")
            f.write(f"diccionario_sintetico = {json.dumps(diccionario, indent=4, ensure_ascii=False)}\n")

    diccionario_previo = cargar_diccionario_previo(nombre_archivo)
    diccionario_sintetico = {}

    for id_c in controles_a_parafrasear:
        # Reconstruimos el texto original tal como en el script de CatBoost
        texto_original = raw_descripcion_c2m2[id_c].get('titulo', '') + " " + raw_descripcion_c2m2[id_c].get('aclaracion', '')

        try:
            # Paso 1: Traducimos al español
            texto_es = traducir_con_limites(texto_original, 'en', 'es')

            # Paso 2: Traducimos de vuelta al inglés (generando la paráfrasis)
            texto_parafraseado = traducir_con_limites(texto_es, 'es', 'en')

            diccionario_sintetico[id_c] = texto_parafraseado
            print(f"✅ {id_c} processed successfully.")

        except Exception as e:
            print(f"❌ Error processing {id_c}: {e}")
            # Respaldo: conservamos la traducción previa o el texto original para
            # que el diccionario nunca quede incompleto.
            if id_c in diccionario_previo:
                diccionario_sintetico[id_c] = diccionario_previo[id_c]
                print("   ↳ Keeping the previous run's translation.")
            else:
                diccionario_sintetico[id_c] = texto_original
                print("   ↳ Using the original text as fallback.")
        finally:
            # Guardado incremental: una interrupción no pierde el progreso.
            guardar_diccionario(nombre_archivo, diccionario_sintetico)

    # ==========================================
    # 4. GUARDADO DE ARCHIVO
    # ==========================================
    # Guardamos el diccionario como un archivo .py listo para que lo lea tu script de CatBoost
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        f.write("# Datos sintéticos generados por Traducción Inversa (Back-translation)\n")
        f.write(f"diccionario_sintetico = {json.dumps(diccionario_sintetico, indent=4, ensure_ascii=False)}\n")

    # Cálculo de tiempos
    tiempo_total_segundos = time.time() - tiempo_inicio
    minutos = int(tiempo_total_segundos // 60)
    segundos = int(tiempo_total_segundos % 60)

    print(f"Process completed in {minutos} minutes and {segundos} seconds!")
    print(f"Synthetic dictionary saved successfully to: {nombre_archivo}")

# ==========================================
# 5. LECTURA DESDE DISCO Y GRAFICADO COMPARATIVO (800 DPI)
# ==========================================
print("\nLoading frozen synthetic dictionary from disk for comparative charts...")
from datos_sinteticos_backtranslation import diccionario_sintetico

# Reconstrucción de listas de etiquetas: Original vs. Aumentado (Original + Sintéticos)
etiquetas_orig = list(c2m2_ground_truth.values())
etiquetas_aug = etiquetas_orig + [c2m2_ground_truth[id_c] for id_c in diccionario_sintetico.keys() if id_c in c2m2_ground_truth]

total_controles_orig = len(etiquetas_orig)
total_controles_aug = len(etiquetas_aug)

# Paleta institucional rosa / frambuesa
sns.set_theme(style="whitegrid", rc={"axes.facecolor": "#ffffff", "figure.facecolor": "#fdf2f6"})
color_orig = "#ad285d"   # Frambuesa intenso (Original)
color_aug = "#f2a6c2"    # Rosa pastel (Aumentado)
color_texto = "#6a0d36"  # Borgoña oscuro

# ------------------------------------------------------------------
# GRÁFICO 2_1: CANTIDAD DE DOMINIOS ASIGNADOS POR CONTROL (CARDINALIDAD)
# ------------------------------------------------------------------
conteo_card_orig = Counter(len(doms) for doms in etiquetas_orig)
conteo_card_aug = Counter(len(doms) for doms in etiquetas_aug)

niveles_card = sorted(set(conteo_card_orig.keys()) | set(conteo_card_aug.keys()))
vals_card_orig = [conteo_card_orig.get(k, 0) for k in niveles_card]
vals_card_aug = [conteo_card_aug.get(k, 0) for k in niveles_card]

x_card = np.arange(len(niveles_card))
ancho_v = 0.36

fig1, ax1 = plt.subplots(figsize=(8.5, 6.2))
fig1.suptitle("Impact of Selective Back-Translation on Label Cardinality", fontsize=14, fontweight="bold", color=color_texto, y=0.98)

ax1.bar(x_card - ancho_v/2, vals_card_orig, ancho_v, label=f"Original Ground Truth (N = {total_controles_orig})", color=color_orig)
ax1.bar(x_card + ancho_v/2, vals_card_aug, ancho_v, label=f"Augmented Dataset (N = {total_controles_aug})", color=color_aug)

ax1.set_xlabel("Number of Assigned AIM Domains per Control", fontsize=12, fontweight="bold", color=color_texto, labelpad=8)
ax1.set_ylabel("Number of Controls", fontsize=12, fontweight="bold", color=color_texto)
ax1.set_title("Multi-Label Density Comparison (Original vs. Augmented)", fontsize=12.5, color=color_texto, pad=12)
ax1.set_ylim(0, max(vals_card_aug) + 22)
ax1.set_xticks(x_card)
ax1.set_xticklabels([str(k) for k in niveles_card], fontsize=11, color=color_texto)
ax1.legend(fontsize=10, loc="upper right", facecolor="#ffffff", edgecolor="#e69db8")

for i in range(len(niveles_card)):
    v_o = vals_card_orig[i]
    v_a = vals_card_aug[i]
    delta = v_a - v_o
    color_delta = "#880e4f" if delta > 0 else "#757575"
    
    # Valor original sobre barra izquierda
    ax1.text(x_card[i] - ancho_v/2, v_o + 1.8, f"{v_o}",
             va="bottom", ha="center", fontsize=10, fontweight="bold", color=color_texto)
    # Valor aumentado + incremento sobre barra derecha
    ax1.text(x_card[i] + ancho_v/2, v_a + 1.8, f"{v_a}\n({delta:+d})",
             va="bottom", ha="center", fontsize=9.5, fontweight="bold", color=color_delta)

filename_2_1 = output_path(FIGURES_DIR, "2_1_C2M2_Domains_Per_Control.png")
plt.tight_layout()
plt.savefig(filename_2_1, dpi=DPI_GRAFICOS, bbox_inches="tight")
plt.close(fig1)
print(f"Chart saved as: {filename_2_1} ({DPI_GRAFICOS} DPI)")

# ------------------------------------------------------------------
# GRÁFICO 2_2: FRECUENCIA ABSOLUTA POR DOMINIO (ANTES VS. DESPUÉS)
# ------------------------------------------------------------------
freq_dom_orig = Counter(d for doms in etiquetas_orig for d in doms)
freq_dom_aug = Counter(d for doms in etiquetas_aug for d in doms)

# Ordenar ascendente para que el dominio más frecuente quede arriba en el gráfico horizontal
dominios_ordenados = sorted(freq_dom_orig.keys(), key=lambda d: (freq_dom_orig[d], d))
vals_dom_orig = [freq_dom_orig[d] for d in dominios_ordenados]
vals_dom_aug = [freq_dom_aug[d] for d in dominios_ordenados]

y_dom = np.arange(len(dominios_ordenados))
alto_h = 0.38

fig2, ax2 = plt.subplots(figsize=(10.5, 7.5))
fig2.suptitle("Impact of Selective Back-Translation on Class Imbalance", fontsize=14, fontweight="bold", color=color_texto, y=0.98)

# Barra superior de cada par = Original; barra inferior = Aumentado
ax2.barh(y_dom + alto_h/2, vals_dom_orig, alto_h, label=f"Original Ground Truth (N = {total_controles_orig})", color=color_orig)
ax2.barh(y_dom - alto_h/2, vals_dom_aug, alto_h, label=f"Augmented Dataset (N = {total_controles_aug})", color=color_aug)

# Línea de corte de minorías
ax2.axvline(UMBRAL_MINORIAS, color="#880e4f", linestyle="--", linewidth=1.6, label=f"Minority Threshold (τ = {UMBRAL_MINORIAS})")

ax2.set_xlabel("Number of Controls Containing the Domain", fontsize=12, fontweight="bold", color=color_texto, labelpad=8)
ax2.set_title("Absolute Frequency per AIM Triad Domain (Original vs. Augmented)", fontsize=12.5, color=color_texto, pad=12)
ax2.set_xlim(0, max(vals_dom_aug) + 24)
ax2.set_yticks(y_dom)
ax2.set_yticklabels(dominios_ordenados, fontsize=10, fontweight="bold", color=color_texto)
ax2.legend(fontsize=10, loc="lower right", facecolor="#ffffff", edgecolor="#e69db8")

for i in range(len(dominios_ordenados)):
    v_o = vals_dom_orig[i]
    v_a = vals_dom_aug[i]
    delta = v_a - v_o
    color_delta = "#880e4f" if delta > 0 else "#757575"
    
    # Conteo original a la derecha de la barra superior
    ax2.text(v_o + 1.2, y_dom[i] + alto_h/2, f"{v_o}",
             va="center", ha="left", fontsize=9.5, fontweight="bold", color=color_texto)
    # Conteo aumentado + delta a la derecha de la barra inferior
    ax2.text(v_a + 1.2, y_dom[i] - alto_h/2, f"{v_a} ({delta:+d})",
             va="center", ha="left", fontsize=9.5, fontweight="bold", color=color_delta)

filename_2_2 = output_path(FIGURES_DIR, "2_2_C2M2_Domain_Frequency.png")
plt.tight_layout()
plt.savefig(filename_2_2, dpi=DPI_GRAFICOS, bbox_inches="tight")
plt.close(fig2)
print(f"Chart saved as: {filename_2_2} ({DPI_GRAFICOS} DPI)")

print("\nDistribution Charts Generation Fully Completed!")

# ==========================================
# 6. AUDITORÍA DE INTEGRIDAD DEL BACK-TRANSLATION
# ==========================================
print("\nAuditing back-translation integrity against original texts...")

# 1. Recalculamos los IDs esperados según UMBRAL_MINORIAS (para validar incluso en modo SOLO_GRAFICOS)
freq_audit = Counter(d for doms in c2m2_ground_truth.values() for d in doms)
doms_min_audit = {dom for dom, count in freq_audit.items() if count < UMBRAL_MINORIAS}
controles_esperados = [
    id_c for id_c, doms in c2m2_ground_truth.items()
    if any(d in doms_min_audit for d in doms)
]

faltantes = set(controles_esperados) - set(diccionario_sintetico.keys())
sobrantes = set(diccionario_sintetico.keys()) - set(controles_esperados)

# 2. Comparamos cada texto sintetizado contra su texto original exacto
traducidos_ok = []
identicos_al_original = []
vacios_o_nulos = []

for id_c, texto_sint in diccionario_sintetico.items():
    texto_orig = (
        raw_descripcion_c2m2[id_c].get('titulo', '') + " " +
        raw_descripcion_c2m2[id_c].get('aclaracion', '')
    )
    if not texto_sint or not str(texto_sint).strip():
        vacios_o_nulos.append(id_c)
    elif str(texto_sint).strip() == texto_orig.strip():
        identicos_al_original.append(id_c)
    else:
        traducidos_ok.append(id_c)

# 3. Reporte de verificación por consola

print(f"Expected critical controls (threshold < {UMBRAL_MINORIAS}): {len(controles_esperados)}")
print(f"Controls present in synthetic dictionary:   {len(diccionario_sintetico)}")
print(f"Genuinely paraphrased (modified text):      {len(traducidos_ok)} / {len(diccionario_sintetico)}")
print(f"Identical to original (fallback/no change): {len(identicos_al_original)}")
print(f"Empty or null entries:                      {len(vacios_o_nulos)}")

if faltantes:
    print(f"Missing IDs: {sorted(faltantes)}")
if sobrantes:
    print(f"Extra IDs: {sorted(sobrantes)}")
if identicos_al_original:
    print(f"Unchanged IDs (check network fallback): {identicos_al_original}")
if not faltantes and not sobrantes and not identicos_al_original and not vacios_o_nulos:
    print("100% VERIFIED: All critical controls were properly back-translated.")
