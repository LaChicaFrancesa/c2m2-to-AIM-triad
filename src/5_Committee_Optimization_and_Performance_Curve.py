# 5_Committee_Optimization_and_Performance_Curve.py
#last version: 10 dec 03:00

"""
=========================================================================================
Optimización Estocástica de Comités Ponderados (Top-K) y Curva de Compromiso (Trade-Off)
=========================================================================================

1. PROPÓSITO GENERAL DEL SCRIPT
-------------------------------
Este script corresponde a la quinta etapa del pipeline experimental de clasificación
multietiqueta. Su objetivo es ensamblar los mejores modelos individuales previamente
filtrados por estabilidad y eficiencia (definidos en `v2_configuration.py`) para formar
comités híbridos ponderados de tamaño creciente K (desde K = 2 hasta K = N expertos),
optimizar los pesos continuos de cada integrante mediante validación cruzada de 5
pliegues (5-fold CV) y sintetizar una curva global de rendimiento frente a estabilidad.

A diferencia de una búsqueda combinatoria exhaustiva por fuerza bruta —que evaluaría
de forma aislada las C(N, K) combinaciones posibles—, este módulo utiliza optimización
bayesiana (Optuna TPE) con enmascaramiento dinámico Top-K: en un mismo proceso de
búsqueda descubre simultáneamente qué subconjunto de K modelos ("sociedad") coopera
mejor y qué distribución exacta de pesos maximiza la precisión promedio entre pliegues.

2. MODOS DE EJECUCIÓN (`EJECUTAR_OPTIMIZACION`)
-----------------------------------------------
El flujo del script se controla mediante una bandera booleana en la cabecera:
  - `EJECUTAR_OPTIMIZACION = True` : Ejecuta el pipeline completo de extremo a extremo
    (carga de datos, inferencia y normalización de cada experto, búsqueda con Optuna
    para cada tamaño K, generación de los reportes HTML individuales y renderizado de la
    gráfica final).
  - `EJECUTAR_OPTIMIZACION = False`: Omite la inferencia y la búsqueda estocástica;
    escanea directamente la carpeta de trabajo buscando los reportes HTML ya generados
    (`5_Committee_Mixed_Size_*.html`) para reconstruir o ajustar visualmente la gráfica
    `5_Committee_Performance_Curve.png` en segundos.

3. ARCHIVOS DE ENTRADA (INPUTS)
-------------------------------
Cuando `EJECUTAR_OPTIMIZACION = True`, el script requiere:
  - `v2_configuration.py`:
      * `MODELS_PHASE_3_ALL`: Registro maestro (lista de diccionarios) con todos los
        expertos seleccionados para el ensamble (modelos neuronales SBERT, modelos
        léxicos deterministas y modelos de Gradient Boosting que superaron la guillotina
        de varianza y el corte de eficiencia de la Etapa 4, junto con sus hiperparámetros
        óptimos `params` y su fuente de datos `fuente`).
      * `random_state`: Semilla global para garantizar reproducibilidad estricta en las
        particiones K-Fold, algoritmos de Boosting y muestreo TPE de Optuna.
      * Funciones de inferencia base: `inferencia_sbert`, `inferencia_lexica_tfidf`,
        `inferencia_lexica_bow`, `inferencia_lexica_tfidf_char` e `inferencia_lexica_lsa`.
  - `datos.py`:
      * `raw_descripcion_c2m2`: Diccionario base del cual se extraen los identificadores
        ordenados de los controles (`test_ids`).
      * `descripcion_c2m2_ofuscada_temp`: Textos ofuscados (`titulo` + `aclaracion`)
        utilizados para entrenar y evaluar el ensamble sin sobreajustar a palabras clave
        literales del dominio.
      * `base_dominios_ampliados`: Definiciones textuales ampliadas de los 13 dominios
        objetivo (`lista_nombres_dominios`, `lista_definiciones_texto`).
      * `c2m2_ground_truth`: Etiquetas reales multietiqueta binarizadas mediante
        `MultiLabelBinarizer`.
  - `datos_sinteticos_*.py` (específicamente `datos_sinteticos_backtranslation.py`):
      * Diccionarios de paráfrasis sintéticas inyectadas únicamente dentro de cada
        pliegue de entrenamiento (`X_train_f`, con sufijo `_s`) para las expertas Boosting
        configuradas con `fuente == "backtranslation"`, evitando fuga de datos hacia los
        pliegues de validación (`X_test_f`).

4. ARQUITECTURA Y FUNCIONAMIENTO INTERNO
----------------------------------------
  A) Control de Recursos y Determinismo (Sección 0):
     Fija `N_HILOS = 1` en las librerías numéricas (`OMP`, `OPENBLAS`, `MKL`, `VECLIB`,
     `NUMEXPR` y `torch`) para asegurar determinismo bit a bit dentro de cada modelo,
     mientras paraleliza los 13 clasificadores binarios independientes por dominio
     mediante `N_WORKERS_DOMINIOS = 4` en `MultiOutputClassifier`.

  B) Matriz de Predicciones Normalizadas y Latencia Base (Sección 3):
     Para cada modelo en `MODELS_PHASE_3_ALL`, genera una matriz de puntajes de tamaño
     `(n_controles, n_dominios)` —mediante similitud directa en modelos SBERT/léxicos o
     predicción ciega Out-Of-Fold (5-fold CV con TF-IDF de 25,000 n-gramas 1 a 3) en
     modelos Boosting (`catboost`, `xgboost`, `extratrees`, `histgradient`)—. Luego
     normaliza cada fila al rango [0, 1] (`normalize_matrix`) para que todos los expertos
     voten en una escala comparable y registra su tiempo base de inferencia (`sec/item`).

  C) Búsqueda Estocástica Dirigida por Tamaño con Máscara Top-K (Sección 4):
     Para cada tamaño objetivo `k_target` desde 2 hasta N:
       1. Inicializa un estudio de Optuna (`TPESampler(seed=random_state)`, `n_jobs=1`)
          partiendo de una semilla equitativa (`egalitarian_start`, todos los pesos = 1.0)
          y ejecuta `intentos = 1500 * k_target` evaluaciones (escalando el presupuesto
          de exploración con la dimensionalidad del espacio de pesos sin sobreajustar a
          los pliegues de validación).
       2. En cada ensayo, Optuna propone N pesos continuos `w_raw` in [0, 1]; una máscara
          Top-K conserva únicamente los `k_target` modelos con mayor peso (resolviendo
          empates numéricos de forma determinista) y normaliza los pesos sobrevivientes
          para que sumen 1.0 (`w_final`).
       3. Evalúa el ensamble ponderado `S_test` en los 5 pliegues mediante la métrica
          **Perfect Match @ 2N (%)**: porcentaje de controles cuyos dominios verdaderos
          (N_true > 0) quedan contenidos íntegramente dentro de las `2 * N_true` mayores
          predicciones del comité.
       4. Registra cada combinación única de modelos activos (`llave_sociedad`) en
          `tracker_sociedades`, conservando la distribución de pesos que alcanza el mayor
          promedio entre pliegues (`Mean_Acc`), junto con su mejor pliegue (`Max_Fold`),
          peor pliegue (`Min_Fold`), dispersión (`Delta = Max_Fold - Min_Fold`) y tiempo
          total de inferencia acumulado (`T_Inf`).

5. SALIDAS GENERADAS (OUTPUTS)
------------------------------
  1. Reportes HTML interactivos por tamaño (`5_Committee_Mixed_Size_{K}.html`):
     Genera un archivo HTML independiente por cada tamaño K evaluado. Contiene una tabla
     ordenable por columnas (con encabezado fijo al desplazar) que lista todas las
     sociedades descubiertas para ese K ordenadas por precisión promedio, detallando su
     rango inter-pliegue (`Max Fold`, `Min Fold`, `Delta`), latencia total por documento
     y el desglose porcentual de pesos óptimos de cada integrante.

  2. Gráfica de Curva de Compromiso (`5_Committee_Performance_Curve.png`, 800 DPI):
     Analiza automáticamente todos los `5_Committee_Mixed_Size_*.html` mediante
     `BeautifulSoup`, extrae hasta los `TOP_N_MAX_VALUES = 3` mejores promedios distintos
     por tamaño K y selecciona en cada K el candidato de mínima varianza (`min Delta`)
     para trazar la trayectoria robusta (`Robust Path Trajectory`), identificando
     empates exactos de precisión entre distintos tamaños (`Tie #1`, `Tie #2`, ...) y
     resumiendo en un cuadro integrado los 7 mejores picos globales y sus brechas.
=========================================================================================
"""

import os
import re
import sys
# ==========================================
# 0. CONTROL DE RECURSOS (LÍMITE DE NÚCLEOS)
# ==========================================
N_HILOS = 1  # Determinismo bit a bit dentro de cada modelo (igual que Script 3)
N_WORKERS_DOMINIOS = 4  # Procesos paralelos sobre los 13 dominios independientes
os.environ["OMP_NUM_THREADS"] = str(N_HILOS)
os.environ["OPENBLAS_NUM_THREADS"] = str(N_HILOS)
os.environ["MKL_NUM_THREADS"] = str(N_HILOS)
os.environ["VECLIB_MAXIMUM_THREADS"] = str(N_HILOS)
os.environ["NUMEXPR_NUM_THREADS"] = str(N_HILOS)
import torch
import gc
import time
import optuna
import glob
import importlib.util
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm
from transformers import pipeline
from sentence_transformers import SentenceTransformer, util
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import KFold
from sklearn.preprocessing import MultiLabelBinarizer
from catboost import CatBoostClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.ensemble import ExtraTreesClassifier, HistGradientBoostingClassifier
from sklearn.multioutput import MultiOutputClassifier
from bs4 import BeautifulSoup


optuna.logging.set_verbosity(optuna.logging.WARNING)
torch.set_num_threads(N_HILOS)
from output_paths import AUDITS_DIR, DATA_DIR, FIGURES_DIR, ensure_output_dirs, output_path

ensure_output_dirs()

# Permite importar datos.py desde cualquier directorio de trabajo.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))



# ==========================================
# CALIBRACIÓN INDIVIDUAL POR TAMAÑO DE COMITÉ
# ==========================================
EJECUTAR_OPTIMIZACION = False  # Cambiar a False cuando sea necesario solo generar la gráfica

if EJECUTAR_OPTIMIZACION:
    # ==========================================
    # 1. CARGA DE DATOS
    # ==========================================
    print("Importing data from datos.py...")
    try:
        from datos import raw_descripcion_c2m2, descripcion_c2m2_ofuscada_temp, base_dominios_ampliados, c2m2_ground_truth
        from configuration import (MODELS_PHASE_3_ALL, random_state,
                                   inferencia_sbert, inferencia_lexica_tfidf, 
                                   inferencia_lexica_bow, inferencia_lexica_tfidf_char, 
                                   inferencia_lexica_lsa)
        import random
        random.seed(random_state)
        np.random.seed(random_state)
        print("Data imported successfully.")
    except ImportError as e:
        print(f"ERROR: datos.py not found: {e}")
        exit()

    test_ids = sorted(list(raw_descripcion_c2m2.keys()))
    lista_nombres_dominios = sorted(base_dominios_ampliados.keys())
    lista_definiciones_texto = [str(base_dominios_ampliados[d]) for d in lista_nombres_dominios]

    # Usamos la misma función del Script 3 para asegurar consistencia exacta
    def preprocesar_textos(diccionario):
        textos = {}
        for id_acc, cont in diccionario.items():
            titulo = cont.get("titulo", "") if cont.get("titulo") else ""
            aclaracion = cont.get("aclaracion", "") if cont.get("aclaracion") else ""
            textos[id_acc] = f"{titulo.strip()}\n\n{aclaracion.strip()}".strip() if aclaracion.strip() else titulo.strip()
        return textos

    # Entrenamos el ensamble sobre la data OFUSCADA, no la cruda
    descripcion_procesada_simple = preprocesar_textos(descripcion_c2m2_ofuscada_temp)

    n_controles = len(test_ids)
    n_dominios = len(lista_nombres_dominios)
    device = 0 if torch.cuda.is_available() else -1

    tactical_idx = []
    strategic_idx = []

    def limpiar_para_bart(texto):
        if "Maturity Progression" in texto:
            return texto.split("Maturity Progression")[0].strip()
        return texto[:1000]

    print("Scanning for synthetic data dictionaries (Backtranslation)...")
    diccionarios_sinteticos = {}
    archivos_sinteticos = glob.glob(output_path(DATA_DIR, "datos_sinteticos_*.py"))

    for filepath in archivos_sinteticos:
        filename = os.path.basename(filepath)
        model_name = filename.replace("datos_sinteticos_", "").replace(".py", "")
        spec = importlib.util.spec_from_file_location("module.name", filepath)
        modulo_sintetico = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo_sintetico)
        diccionarios_sinteticos[model_name] = modulo_sintetico.diccionario_sintetico
        print(f"   > Loaded: {model_name} ({len(modulo_sintetico.diccionario_sintetico)} synthetic controls)")


    # ==========================================
    # 2. REGISTRO OFICIAL: ENSAMBLE VIP (SOBREVIVIENTES DE PARETO Y ESTABILIDAD)
    # ==========================================
    models_registry = MODELS_PHASE_3_ALL

    # ==========================================
    # 3. FASE DE INFERENCIA
    # ==========================================
    matrices = {}
    tiempos_inferencia = {} # Guardará los segundos que toma procesar 1 control (sec/item)

    def normalize_matrix(m):
        min_vals = m.min(axis=1, keepdims=True)
        max_vals = m.max(axis=1, keepdims=True)
        return np.divide(m - min_vals, max_vals - min_vals, out=np.zeros_like(m), where=max_vals!=min_vals)

    # Variables globales para el entrenamiento de los Boosts
    df_base = pd.DataFrame([{'id_ctrl': id_c, 'texto_control': descripcion_procesada_simple[id_c]} for id_c in test_ids])
    y_list_global = [c2m2_ground_truth.get(id_c, []) for id_c in test_ids]
    mlb_global = MultiLabelBinarizer(classes=lista_nombres_dominios)
    y_bin_global = mlb_global.fit_transform(y_list_global)
    kf_boost = KFold(n_splits=5, shuffle=True, random_state=random_state)

    total_expertas = len(models_registry)
    for idx, m_cfg in enumerate(models_registry, 1):
        short_name = m_cfg['name']
        print(f"\n[ {idx} / {total_expertas} ] Processing Expert: {short_name}")
        mat = np.zeros((n_controles, n_dominios))
        start_time = time.time()
    
        try:
            if m_cfg['type'] == "sbert":
                mat = inferencia_sbert(m_cfg, test_ids, descripcion_procesada_simple, lista_definiciones_texto, device)
            
            elif m_cfg['type'] == "lexical":
                if m_cfg['method'] == "tfidf":
                    mat = inferencia_lexica_tfidf(test_ids, descripcion_procesada_simple, lista_definiciones_texto)
                elif m_cfg['method'] == "bow":
                    mat = inferencia_lexica_bow(test_ids, descripcion_procesada_simple, lista_definiciones_texto)
                elif m_cfg['method'] == "tfidf_char":
                    mat = inferencia_lexica_tfidf_char(test_ids, descripcion_procesada_simple, lista_definiciones_texto)
                elif m_cfg['method'] == "lsa":
                    mat = inferencia_lexica_lsa(test_ids, descripcion_procesada_simple, lista_definiciones_texto)

            elif m_cfg['type'] == "boost":
                # La llave que necesita este modelo específico (ej: "backtranslation" o "Puro")
                fuente_requerida = m_cfg['fuente']
            
                for train_idx, test_idx in kf_boost.split(df_base):
                    X_train_f = df_base.iloc[train_idx].copy()
                    y_train_f = y_bin_global[train_idx].copy()
                    X_test_f = df_base.iloc[test_idx].copy()
                    # AÑADIDO: Guardar y_test_f para pasarlo al eval_set de CatBoost
                    y_test_f = y_bin_global[test_idx].copy()
                
                    # Data Augmentation dinámico
                    if fuente_requerida != "Puro" and fuente_requerida in diccionarios_sinteticos:
                        nuevos_X, nuevos_y = [], []
                        dicc_actual = diccionarios_sinteticos[fuente_requerida]
                        for i_tr, row_tr in X_train_f.iterrows():
                            id_c = row_tr['id_ctrl']
                            if id_c in dicc_actual:
                                # CORREGIDO: Usar f"{id_c}_s" para igualar Script 3
                                nuevos_X.append({'id_ctrl': f"{id_c}_s", 'texto_control': dicc_actual[id_c]})
                                nuevos_y.append(y_train_f[X_train_f.index.get_loc(i_tr)])
                        if nuevos_X:
                            X_train_f = pd.concat([X_train_f, pd.DataFrame(nuevos_X)], ignore_index=True)
                            y_train_f = np.vstack([y_train_f, np.array(nuevos_y)])

                    # Preparación de Datos y Vectorización
                    algo_name = m_cfg['algo'].lower()
                    
                    # CORREGIDO: TODOS los modelos (CatBoost incluido) usan TfidfVectorizer de 25000 características
                    vec = TfidfVectorizer(max_features=25000, ngram_range=(1, 3))
                    X_train_mat = vec.fit_transform(X_train_f['texto_control'])
                    X_test_mat = vec.transform(X_test_f['texto_control'])
                    
                    # ExtraTrees, CatBoost y HistGradient necesitan que la matriz se convierta a un arreglo denso
                    if algo_name in ['extratrees', 'catboost']:
                        X_train_mat = X_train_mat.toarray()
                        X_test_mat = X_test_mat.toarray()
                    elif algo_name == 'histgradient':
                        X_train_mat = X_train_mat.toarray().astype(np.float32)
                        X_test_mat = X_test_mat.toarray().astype(np.float32)

                    # Predicción Ciega (OOF) con Parámetros Calibrados
                    if algo_name == 'catboost':
                        params_seguros = m_cfg['params'].copy()
                        # AÑADIDO: Semilla inyectada y parámetros estandarizados como en Script 3
                        params_seguros.update({'loss_function': 'MultiCrossEntropy', 'eval_metric': 'HammingLoss', 'random_seed': random_state, 'verbose': 0, 'thread_count': 1})
                        modelo = CatBoostClassifier(**params_seguros)
                        # AÑADIDO: Uso de eval_set igual que Script 3
                        modelo.fit(X_train_mat, y_train_f, eval_set=(X_test_mat, y_test_f), verbose=0) 
                        probs = modelo.predict_proba(X_test_mat)
                        
                    else:
                        params_seguros = m_cfg['params'].copy()
                        params_seguros.update({'random_state': random_state})
                        if algo_name == 'xgboost':
                            params_seguros.update({'n_jobs': 1, 'eval_metric': 'logloss'})
                            base_m = XGBClassifier(**params_seguros)
                        elif algo_name == 'extratrees':
                            params_seguros.update({'n_jobs': 1})
                            base_m = ExtraTreesClassifier(**params_seguros)
                        elif algo_name == 'histgradient':
                            base_m = HistGradientBoostingClassifier(**params_seguros)
                        else:
                            raise ValueError(f"Algoritmo desconocido: {algo_name}")
                            
                        modelo = MultiOutputClassifier(base_m, n_jobs=N_WORKERS_DOMINIOS).fit(X_train_mat, y_train_f)
                        probs_list = modelo.predict_proba(X_test_mat)
                        probs = np.array([p[:, 1] if p.shape[1] > 1 else p[:, 0] for p in probs_list]).T
                
                    mat[test_idx] = probs

            matrices[short_name] = normalize_matrix(mat)

            # Calcular y guardar el tiempo de inferencia por item
            elapsed = time.time() - start_time
            tiempos_inferencia[short_name] = elapsed / n_controles
            print(f"   Base inference time: {tiempos_inferencia[short_name]:.4f} sec/item")

        except Exception as e:
            print(f"Error in {short_name}: {e}")
        
        gc.collect()
        if torch.cuda.is_available(): torch.cuda.empty_cache()

    # ==========================================
    # 4. CALIBRACIÓN INDIVIDUAL POR TAMAÑO DE COMITÉ (K=2 a K=20)
    # ==========================================
    print("\nInitiating Size-Directed Stochastic Search...")

    assert "backtranslation" in diccionarios_sinteticos, "ERROR CRÍTICO: No se cargó datos_sinteticos_backtranslation.py"
    assert len(matrices) == len(models_registry), f"ERROR CRÍTICO: Se esperaban {len(models_registry)} matrices y solo se generaron {len(matrices)}"

    expert_names = list(matrices.keys())
    X_tensor = np.stack([matrices[name] for name in expert_names], axis=1)

    y_list = [c2m2_ground_truth.get(id_c, []) for id_c in test_ids]
    mlb = MultiLabelBinarizer(classes=lista_nombres_dominios)
    y_bin = mlb.fit_transform(y_list)
    kf = KFold(n_splits=5, shuffle=True, random_state=random_state)

    # Girlie Rainbow Generator 🌈 
    PALETAS_LIST = [
        {"bg": "#fff0f6", "main": "#f06292", "dark": "#d81b60", "hover": "#fdf2f8"}, # 0: Pinks
        {"bg": "#f4eaf6", "main": "#ba68c8", "dark": "#7b1fa2", "hover": "#f3e5f5"}, # 1: Lavenders
        {"bg": "#ede7f6", "main": "#9575cd", "dark": "#512da8", "hover": "#e8eaf6"}, # 2: Lilacs
        {"bg": "#e3f2fd", "main": "#64b5f6", "dark": "#1976d2", "hover": "#bbdefb"}, # 3: Sky Blues
        {"bg": "#e0f2f1", "main": "#4db6ac", "dark": "#00796b", "hover": "#b2dfdb"}  # 4: Mints
    ]

    for k_target in range(2, len(expert_names) + 1):
        print(f"\n==============================================")
        print(f"EXPLORING COMMITTEE SIZE K = {k_target}")
        print(f"==============================================")
    
        # Tracker exclusivo para este tamaño K
        tracker_sociedades = {}
    
        # Truco mágico: (K - 2) % 5 hace que el ciclo sea: 0, 1, 2, 3, 4, 0, 1, 2...
        colores = PALETAS_LIST[(k_target - 2) % 5]
    
        def objective(trial):
            # 1. Optuna propone 20 valores de "importancia"
            w_raw = np.array([trial.suggest_float(f"w_{name}", 0.0, 1.0) for name in expert_names])
        
            # 2. Máscara Top-K: Solo sobreviven las 'k_target' redes con mayor importancia
            threshold = np.sort(w_raw)[-k_target]
            mask = w_raw >= threshold
        
            # En caso de empates numéricos que dejen más redes de las pedidas, forzamos el corte exacto
            if mask.sum() > k_target:
                indices_activos = np.where(mask)[0]
                exceso = mask.sum() - k_target
                mask[indices_activos[:exceso]] = False

            w_final = np.zeros_like(w_raw)
            w_final[mask] = w_raw[mask]
        
            if w_final.sum() > 0:
                w_final = w_final / w_final.sum()
            else:
                return 0.0

    
            # 3. K-Fold CV
            fold_metrics = []
            for train_idx, test_idx in kf.split(X_tensor):
                X_test, y_test = X_tensor[test_idx], y_bin[test_idx]
            
                S_test = np.tensordot(w_final, X_test, axes=([0], [1]))
                S_cal_test = S_test.copy()
                for i in tactical_idx: S_cal_test[:, i] -= P
                for i in strategic_idx: S_cal_test[S_cal_test[:, i] < tau, i] += B
                
                pm_count = sum([1 for i in range(len(X_test)) if y_test[i].sum() > 0 and 
                            set(np.where(y_test[i] == 1)[0]).issubset(set(np.argsort(S_cal_test[i])[::-1][:y_test[i].sum()*2]))])
                fold_metrics.append(pm_count / len(X_test))
            
            acc_cv = np.mean(fold_metrics) * 100
        
            # 4. Registrar en el Tracker la REALIDAD DE LOS PLIEGUES
            nombres_activos = [expert_names[i] for i in range(len(expert_names)) if mask[i]]
            llave_sociedad = ", ".join(nombres_activos)
            pesos_dict = {expert_names[i]: f"{w_final[i]*100:.4f}%" for i in range(len(expert_names)) if mask[i]}

            tiempo_total_inferencia = sum(tiempos_inferencia.get(nombre, 0.0) for nombre in nombres_activos)
        
            if llave_sociedad not in tracker_sociedades:
                tracker_sociedades[llave_sociedad] = {'mean': -1.0, 'max_fold': 0.0, 'min_fold': 0.0, 'best_w': {}}
            
            # Solo guardamos si el PROMEDIO es mejor. Y si es mejor, guardamos el Max y Min REAL de sus pliegues
            if acc_cv > tracker_sociedades[llave_sociedad]['mean']:
                tracker_sociedades[llave_sociedad]['mean'] = acc_cv
                tracker_sociedades[llave_sociedad]['max_fold'] = np.max(fold_metrics) * 100
                tracker_sociedades[llave_sociedad]['min_fold'] = np.min(fold_metrics) * 100
                tracker_sociedades[llave_sociedad]['best_w'] = pesos_dict
                tracker_sociedades[llave_sociedad]['t_inf'] = tiempo_total_inferencia

            return acc_cv
    
        # SEARCH SPACE SCALING & ALGORITHMIC DETERMINISM:
        # Trials are dynamically scaled (1500 * k_target) to exhaustively map the multidimensional 
        # space and guarantee weight convergence. The resulting ensemble operates deterministically 
        # by applying these optimal continuous weights to the fixed-seed K-Fold base predictions. 
        # To enforce strict reproducibility in the optimization trajectory itself, the TPE sampler 
        # is initialized with a static seed (seed=42).
    
        # TPESampler sembrado con random_state y n_jobs=1 para determinismo estricto
        study = optuna.create_study(
            direction="maximize",
            sampler=optuna.samplers.TPESampler(seed=random_state),
        )
    
        # Semilla equitativa en la iteración 0
        egalitarian_start = {f"w_{name}": 1.0 for name in expert_names}
        egalitarian_start.update({"P": 0.0, "B": 0.0, "tau": 0.25}) 
        study.enqueue_trial(egalitarian_start)

        # SEARCH SPACE DEFINITION:
        # The number of Optuna trials is dynamically scaled by multiplying the committee size 
        # (k_target) by 1500. As K increases, the multidimensional continuous weight space (w_i) 
        # expands exponentially. This scaling factor ensures adequate exploration of the search 
        # space, allowing the TPE algorithm to converge on a robust weight distribution. At the 
        # same time, it bounds the execution to prevent the extreme overfitting that would occur 
        # if an excessive number of trials allowed the optimizer to memorize the noise within 
        # the K-Fold validation splits.
        intentos = 1500 * k_target
    
        def monitor_ansiedad(study, trial):
            if trial.number > 0 and trial.number % 500 == 0:
                print(f"K={k_target} | Evaluated {trial.number}/{intentos}... (Best: {study.best_value:.4f}%)")
            
        study.optimize(objective, n_trials=intentos, n_jobs=1, callbacks=[monitor_ansiedad])

        # ==========================================
        # 5. GENERACIÓN DEL HTML INDIVIDUAL PARA ESTE 'K'
        # ==========================================
        filas_html = []
        for sociedad, data in tracker_sociedades.items():
            delta_fold = data['max_fold'] - data['min_fold']
            w_str = "<br>".join([f"<span class='highlight'>{net}</span>: {peso}" for net, peso in sorted(data['best_w'].items(), key=lambda item: float(item[1].replace('%', '')), reverse=True)])
            filas_html.append({
                "Society": sociedad, "Mean_Acc": data['mean'], 
                "Max_Fold": data['max_fold'], "Min_Fold": data['min_fold'],
                "Delta": delta_fold, "Best_Weights": w_str,
                "T_Inf": data['t_inf']
            })

        df_res = pd.DataFrame(filas_html).sort_values("Mean_Acc", ascending=False)

        html_rows = ""
        for r in df_res.itertuples():
            html_rows += f"""<tr>
                <td class='col-society'>{r.Society}</td>
                <td class='acc-mean' style='font-weight:bold; font-size:1.1em;'>{r.Mean_Acc:.4f}%</td>
                <td class='acc-max' style='color:#388e3c;'>{r.Max_Fold:.4f}%</td>
                <td class='acc-min' style='color:#d32f2f;'>{r.Min_Fold:.4f}%</td>
                <td class='delta'>{r.Delta:.4f}</td>
                <td class='t-inf'>⏱️ {r.T_Inf:.4f} sec/doc</td>
                <td class='col-weights'>{r.Best_Weights}</td>
            </tr>"""

        html_report = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Mixed Committee K={k_target} (K-Fold Validated)</title>
            <style>
                body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: {colores['bg']}; padding: 40px; color: #333; }}
                h2 {{ color: {colores['dark']}; text-align: center; font-size: 2.2em; text-transform: uppercase; margin-bottom: 30px; }}
                .container {{ max-width: 1500px; margin: auto; }}
                table {{ width: 100%; border-collapse: separate; border-spacing: 0; background: white; border-radius: 15px; overflow: visible; box-shadow: 0 10px 30px rgba(0,0,0,0.15); table-layout: fixed; }}
                th {{ background-color: {colores['main']}; color: white; padding: 20px; font-size: 1.1em; text-transform: uppercase; cursor: pointer; position: sticky; top: 0; z-index: 10; user-select: none; }}
                th:first-child {{ border-top-left-radius: 15px; }}
                th:last-child {{ border-top-right-radius: 15px; }}
                tbody tr:last-child td:first-child {{ border-bottom-left-radius: 15px; }}
                tbody tr:last-child td:last-child {{ border-bottom-right-radius: 15px; }}
                th:hover {{ background-color: {colores['dark']}; transition: 0.3s; }}
                th::after {{ content: ' ↕'; opacity: 0.5; font-size: 0.8em; margin-left: 5px; }}
                th.asc::after {{ content: ' ▲'; opacity: 1; }}
                th.desc::after {{ content: ' ▼'; opacity: 1; }}
                td {{ padding: 18px; border-bottom: 1px solid {colores['bg']}; text-align: center; vertical-align: top; }}
                tr:hover {{ background-color: {colores['hover']}; transition: 0.2s; }}
                
                /* AJUSTE DE COLUMNAS: Damos más espacio a los nombres de las redes */
                th:nth-child(1), td:nth-child(1) {{ width: 35%; text-align: left; font-size: 0.85em; line-height: 1.4; }}
                th:nth-child(2), td:nth-child(2) {{ width: 10%; }}
                th:nth-child(3), td:nth-child(3) {{ width: 10%; }}
                th:nth-child(4), td:nth-child(4) {{ width: 10%; }}
                th:nth-child(5), td:nth-child(5) {{ width: 10%; }}
                th:nth-child(6), td:nth-child(6) {{ width: 10%; }}
                th:nth-child(7), td:nth-child(7) {{ width: 15%; text-align: left; font-size: 0.9em; }}

                .delta {{ color: #757575; font-style: italic; font-weight: 500; }}
                .t-inf {{ color: #555; font-weight: 600; background-color: #fafafa; border-radius: 4px; }}
                .col-weights {{ font-family: 'Courier New', Courier, monospace; color: #555; line-height: 1.4; text-align: left; font-size: 0.9em; }}
                .col-society {{ font-weight: 500; color: #444; }}
                .highlight {{ color: {colores['dark']}; font-weight: bold; }}
            </style>
            <script>
            document.addEventListener("DOMContentLoaded", function() {{
                function getCellValue(tr, idx) {{ return tr.children[idx].innerText.trim(); }}
                function comparer(idx, asc) {{
                    return function(a, b) {{
                        var v1 = getCellValue(asc ? a : b, idx);
                        var v2 = getCellValue(asc ? b : a, idx);
                        var n1 = parseFloat(v1.replace(/[^0-9.-]+/g,""));
                        var n2 = parseFloat(v2.replace(/[^0-9.-]+/g,""));
                        if (!isNaN(n1) && !isNaN(n2)) return n1 - n2;
                        return v1.localeCompare(v2);
                    }};
                }}
                var headers = document.querySelectorAll("th");
                headers.forEach(function(th, idx) {{
                    th.addEventListener("click", function() {{
                        var table = th.closest("table");
                        var tbody = table.querySelector("tbody");
                        var rows = Array.from(tbody.querySelectorAll("tr"));
                        var isAsc = th.classList.contains("asc");
                        
                        // Limpiar clases de todos los headers
                        headers.forEach(h => h.classList.remove("asc", "desc"));
                        
                        // Alternar la clase actual
                        if (isAsc) {{
                            th.classList.add("desc");
                        }} else {{
                            th.classList.add("asc");
                        }}
                        
                        rows.sort(comparer(idx, !isAsc));
                        rows.forEach(function(tr) {{ tbody.appendChild(tr); }});
                    }});
                }});
            }});
            </script>
        </head>
        <body>
            <div class="container">
                <h2>Mixed Committee K={k_target} (Neural + Boosts)</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Hybrid Committee Members</th>
                            <th>Mean Accuracy (CV)</th>
                            <th>Max Fold</th>
                            <th>Min Fold</th>
                            <th>Fold Variance (Delta)</th>
                            <th>Inference Time</th>
                            <th>Optimal Weight Configuration</th>
                        </tr>
                    </thead>
                    <tbody>
                        {html_rows}
                    </tbody>
                </table>
            </div>
        </body>
        </html>
        """
        nombre_archivo = output_path(AUDITS_DIR, f"5_Committee_Mixed_Size_{k_target}.html")
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write(html_report)
        print(f"Successfully saved: {nombre_archivo}")
else:
    print("\n Generating graphic...")


# ==============================================================================
# 1. CONFIGURATION
# ==============================================================================
# Expanded to Top 3 configurations per committee for a complete structural map
TOP_N_MAX_VALUES = 3

# Image export settings
OUTPUT_DPI = 800
OUTPUT_FILENAME = output_path(FIGURES_DIR, "5_Committee_Performance_Curve.png")

# ==============================================================================
# 2. AUTOMATED HTML PARSING
# ==============================================================================
print("Scanning directory for HTML reports...")
html_files = glob.glob(output_path(AUDITS_DIR, "*.html"))
automated_data = {}

for filepath in html_files:
    k_match = re.search(r'Size_(\d+)|[Kk]=?(\d+)', filepath, re.IGNORECASE)
    if not k_match:
        continue

    k_str = k_match.group(1) if k_match.group(1) else k_match.group(2)
    k = int(k_str)

    with open(filepath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')

    table = soup.find('table')
    if not table:
        continue

    headers = [th.get_text(separator=' ', strip=True).upper() for th in table.find_all('th')]
    mean_idx, max_idx, min_idx, delta_idx = -1, -1, -1, -1

    for i, header in enumerate(headers):
        if 'MEAN ACCURACY' in header: mean_idx = i
        elif 'MAX FOLD' in header: max_idx = i
        elif 'MIN FOLD' in header: min_idx = i
        elif 'VARIANCE' in header or 'DELTA' in header: delta_idx = i

    if mean_idx == -1 or max_idx == -1 or min_idx == -1 or delta_idx == -1:
        continue

    rows = table.find('tbody').find_all('tr') if table.find('tbody') else table.find_all('tr')[1:]

    extracted_configs = []
    for row in rows:
        cols = row.find_all('td')
        if len(cols) <= max(mean_idx, max_idx, min_idx, delta_idx):
            continue

        try:
            mean_text = cols[mean_idx].get_text(strip=True).replace('%', '')
            max_text = cols[max_idx].get_text(strip=True).replace('%', '')
            min_text = cols[min_idx].get_text(strip=True).replace('%', '')
            delta_text = cols[delta_idx].get_text(strip=True)

            extracted_configs.append({
                'mean': float(mean_text), # USAMOS EL PROMEDIO COMO PUNTA DE LANZA
                'max_fold': float(max_text),
                'min_fold': float(min_text),
                'delta': float(delta_text)
            })
        except ValueError:
            pass

    if not extracted_configs:
        continue

    final_configs = extracted_configs[:TOP_N_MAX_VALUES]

    automated_data[k] = final_configs
    print(f"Extracted K={k}: Found {len(final_configs)} configurations matching the top {TOP_N_MAX_VALUES} max accuracies.")

if not automated_data:
    print("Error: No valid HTML reports found.")
else:
    # ==============================================================================
    # 3. ANALYSIS & PLOTTING ENGINE
    # ==============================================================================
    print("Starting Comprehensive Mapping and Plotting...")

    plt.figure(figsize=(15, 8.5))
    k_sizes = sorted(list(automated_data.keys()))

    robust_k_values = []
    robust_true_k = []
    robust_max_values = []
    greedy_k_values = []
    greedy_max_values = []
    all_plotted_peaks = {} # Stores coordinates to draw equivalence lines later
    added_labels = set()

    def get_unique_label(label_string):
        if label_string not in added_labels:
            added_labels.add(label_string)
            return label_string
        return ""

    for k in k_sizes:
        configs = automated_data[k]

        # La línea morada continua vuelve a elegir el comité de menor gap (Delta) dentro del Top 3
        best_idx = min(range(len(configs)), key=lambda i: (configs[i]['delta'], -configs[i]['mean']))

        chosen_config = configs[best_idx]

        # Dynamic offsets for multiple candidates
        num_candidates = len(configs)
        if num_candidates == 1:
            offsets = [0]
        else:
            espaciado = 0.11 
            rango = (num_candidates - 1) * espaciado / 2
            offsets = np.linspace(-rango, rango, num_candidates)

        for idx, config in enumerate(configs):
            x_pos = k + offsets[idx]
            mean_val = config['mean']
            max_val = config['max_fold']
            min_val = config['min_fold']

            tie_key = round(mean_val, 2)
            if tie_key not in all_plotted_peaks:
                all_plotted_peaks[tie_key] = []
            all_plotted_peaks[tie_key].append((k, x_pos))

            if idx == best_idx:
                band_color = '#ce93d8'
                marker_color = '#ab47bc'
                label_text = 'Minimum Variance (Robust Path)'
            else:
                band_color = '#f8bbd0'
                marker_color = '#f06292'
                label_text = 'Top-Tier Contender'

            final_label = get_unique_label(label_text)

            # Barra vertical que representa la varianza de los pliegues (del min al max)
            plt.vlines(x=x_pos, ymin=min_val, ymax=max_val,
                       color=band_color, linewidth=5.5, alpha=0.7, label=final_label)

            # Marcadores en los extremos (Min y Max Fold), Medio Geométrico y Promedio real
            mid_val = (max_val + min_val) / 2.0
            plt.plot(x_pos, max_val, marker='_', color=marker_color, markersize=14, markeredgewidth=3)
            plt.plot(x_pos, min_val, marker='_', color=marker_color, markersize=14, markeredgewidth=3)
            plt.plot(x_pos, mid_val, marker='_', color='#4a148c', markersize=8, markeredgewidth=1.3,
                     alpha=0.85, zorder=4, label=get_unique_label('Geometric Midpoint'))
            plt.plot(x_pos, mean_val, marker='o', color=marker_color, markersize=8, zorder=5) # Punto promedio

            plt.text(x_pos, min_val - 0.15, f"Δ {config['delta']:.2f}", color=marker_color, fontsize=7.5, fontweight='bold', ha='center', va='top', rotation=90)

            if idx == best_idx:
                robust_k_values.append(x_pos)
                robust_true_k.append(k)
                robust_max_values.append(mean_val) # Trazamos la línea siguiendo el promedio

            if idx == 0:
                greedy_k_values.append(x_pos)
                greedy_max_values.append(mean_val)

    # ==============================================================================
    # 4. EQUIVALENCE TIES & TRAJECTORIES
    # ==============================================================================
    colores_empates = [
        '#000000',  # Tie #1
        "#73DF30",  # Tie #2
        "#fc0317",  # Tie #3
        '#0047ab',  # Tie #4
        "#28cbde",  # Tie #5
        "#ffdd00",  # Tie #6
        '#475569',  # Tie #7
        "#a4e64e"   # Tie #8
    ]

    niveles_empatados = sorted(
        [(acc_val, coords_list) for acc_val, coords_list in all_plotted_peaks.items() if len(coords_list) > 1],
        key=lambda item: item[0],
        reverse=True
    )

    for idx_empate, (acc_val, coords_list) in enumerate(niveles_empatados):
        color_grupo = colores_empates[idx_empate % len(colores_empates)]
        k_distintos = {item[0] for item in coords_list}
        x_coords = [item[1] for item in coords_list]

        es_mismo_k = len(k_distintos) == 1
        forma_marcador = 'o' if es_mismo_k else 'D'
        etiqueta_empate = f"Tie #{idx_empate + 1} ({acc_val:.2f}% {'Intra-K' if es_mismo_k else 'Inter-K'})"

        plt.plot(
            x_coords,
            [acc_val] * len(x_coords),
            linestyle='None',
            marker=forma_marcador,
            markersize=12.5,
            markerfacecolor='none',
            markeredgecolor=color_grupo,
            markeredgewidth=2.2,
            zorder=6,
            label=get_unique_label(etiqueta_empate)
        )

    # Trayectoria Robusta / Mínima Varianza como línea continua protagonista
    plt.plot(robust_k_values, robust_max_values, marker='s', linestyle='-', color='#4a148c', 
             linewidth=2.5, markersize=6.5, label=get_unique_label('Robust Path Trajectory (Min Δ)'))

    # Trayectoria de Máximo Absoluto como referencia punteada
    plt.plot(greedy_k_values, greedy_max_values, marker='o', linestyle=':', color='#ab47bc', 
             linewidth=2.1, markersize=5.5, label=get_unique_label('Absolute Max Path'))

    # ==============================================================================
    # 5. RANKING & GAP INFO BOX (TOP 7 ROBUST PATH / MIN DELTA)
    # ==============================================================================
    max_peaks = list(zip(k_sizes, greedy_max_values))
    ranked_peaks = sorted(max_peaks, key=lambda item: item[1], reverse=True)
    
    top1_k, top1_max = ranked_peaks[0]
    ordinals = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th"]

    lineas_texto = [f"{'Max Accuracy Ranking:':<30} {'Accuracy Gaps:'}"]
    
    for i in range(min(7, len(ranked_peaks))):
        k_val, max_val = ranked_peaks[i]
        columna_izq = f"{ordinals[i]} Peak: K={int(k_val):<2} ({max_val:.2f}%)"
        
        if i == 0:
            columna_der = "-"
        else:
            gap = top1_max - ranked_peaks[i][1]
            columna_der = f"1st vs {ordinals[i]}: {gap:.2f}%"
            
        lineas_texto.append(f"{columna_izq:<30} {columna_der}")

    ranking_text = "\n".join(lineas_texto)

    plt.xlim(min(k_sizes) - 0.8, max(k_sizes) + 1.2)

    # Cuadro de Ranking y Gaps pegado a la esquina inferior derecha (bajo K=10 a K=14)
    plt.gca().text(0.99, 0.015, ranking_text, transform=plt.gca().transAxes,
                   fontsize=9.5, fontweight='bold', color='#4a148c',
                   horizontalalignment='right', verticalalignment='bottom',
                   multialignment='left',
                   family='monospace', 
                   bbox=dict(boxstyle='round,pad=0.55', facecolor='#ffffff',
                             edgecolor='#ce93d8', alpha=0.95))

    # ==============================================================================
    # 6. FORMATTING & EXPORT
    # ==============================================================================
    plt.ylim(bottom=59)
    plt.title('Trade-off Analysis (Top 3 Candidates per Size): Delta Range Optimization & Equivalence Mapping', fontsize=18, fontweight='bold', color='#4a148c')
    plt.xlabel('Committee Size (K)', fontsize=13, fontweight='bold', color='#6a1b9a')
    plt.ylabel('Perfect Match @ 2N (%)', fontsize=13, fontweight='bold', color='#6a1b9a')
    plt.xticks(k_sizes, color='#4a148c', fontweight='bold')
    plt.yticks(np.arange(60, 86, 2), color='#4a148c', fontweight='bold')

    plt.gca().set_facecolor('#fff0f5')
    plt.grid(True, linestyle='--', color='#f48fb1', alpha=0.4)

    # Leyenda compacta de 3 filas justo a la izquierda del cuadro de ranking
    plt.legend(loc='lower right', bbox_to_anchor=(0.635, 0.015), ncol=3, fontsize=8.0,
               markerscale=0.68, labelspacing=0.45, columnspacing=1.0, borderpad=0.6,
               framealpha=0.95, facecolor='#ffffff', edgecolor='#ce93d8', labelcolor='#4a148c')
    plt.tight_layout()

    plt.savefig(OUTPUT_FILENAME, dpi=OUTPUT_DPI, bbox_inches='tight')
    print(f"Chart successfully saved as '{OUTPUT_FILENAME}' at {OUTPUT_DPI} DPI.")