# ==============================================================================
# SEMILLA GLOBAL DE REPRODUCIBILIDAD
# ==============================================================================
random_state = 42

# ==============================================================================
# FLAG PARA PRUEBA PARCIAL O TOTAL
# ==============================================================================
MODO_PRUEBA_ACOTADA = True

# ==============================================================================
# ==============================================================================
# FASE 1: REDES NEURONALES Y MODELOS LÉXICOS 
# (Funciones atómicas para la extracción de características y similitud)
# ==============================================================================
# ==============================================================================

# ==============================================================================
# CONFIGURACIÓN MAESTRA DE MODELOS PARA NO REPETIR CÓDIGO
# ==============================================================================

# REDES NEURONALES
CONFIG_SNOWFLAKE_M_2K = {"name": "Snowflake_Arctic_M_2k", "type": "sbert", "id": "Snowflake/snowflake-arctic-embed-m-long"}
CONFIG_SNOWFLAKE_L_8K = {"name": "Snowflake_Arctic_L_8k", "type": "sbert", "id": "Snowflake/snowflake-arctic-embed-l-v2.0"}
CONFIG_NOMIC_V1_8K    = {"name": "Nomic_v1_8k", "type": "sbert", "id": "nomic-ai/nomic-embed-text-v1"}
CONFIG_NOMIC_V1_5_8K  = {"name": "Nomic_v1.5_8k", "type": "sbert", "id": "nomic-ai/nomic-embed-text-v1.5"}
CONFIG_GTE_MODERNBERT = {"name": "GTE_ModernBERT_Base_8k", "type": "sbert", "id": "Alibaba-NLP/gte-modernbert-base"}

# MODELOS LÉXICOS
CONFIG_JACCARD_UNLIMITED    = {"name": "Jaccard_Lex_Unlimited", "type": "lexical", "method": "jaccard"}
CONFIG_TFIDF_LEX_UNLIMITED  = {"name": "TFIDF_Lex_Unlimited", "type": "lexical", "method": "tfidf"}
CONFIG_BM25_UNLIMITED       = {"name": "BM25_Lex_Unlimited", "type": "lexical", "method": "bm25"}
CONFIG_BOW_UNLIMITED        = {"name": "BoW_Cosine_Unlimited", "type": "lexical", "method": "bow"}
CONFIG_TFIDF_CHAR_UNLIMITED = {"name": "TFIDF_Char_Unlimited", "type": "lexical", "method": "tfidf_char"}
CONFIG_DICE_UNLIMITED       = {"name": "Dice_Lex_Unlimited", "type": "lexical", "method": "dice"}
CONFIG_OVERLAP_UNLIMITED    = {"name": "Overlap_Lex_Unlimited", "type": "lexical", "method": "overlap"}
CONFIG_LSA_SVD_UNLIMITED    = {"name": "LSA_SVD_Unlimited", "type": "lexical", "method": "lsa"}

# ==============================================================================
# DEFINICIÓN DE COMITÉS POR ETAPA
# ==============================================================================

# LISTA OFICIAL FASE 1 (Torneo de 13 Redes)
MODELS_PHASE_1 = [
    CONFIG_SNOWFLAKE_M_2K, CONFIG_SNOWFLAKE_L_8K, CONFIG_NOMIC_V1_8K, 
    CONFIG_NOMIC_V1_5_8K, CONFIG_GTE_MODERNBERT, CONFIG_JACCARD_UNLIMITED, 
    CONFIG_TFIDF_LEX_UNLIMITED, CONFIG_BM25_UNLIMITED, CONFIG_BOW_UNLIMITED, 
    CONFIG_TFIDF_CHAR_UNLIMITED, CONFIG_DICE_UNLIMITED, CONFIG_OVERLAP_UNLIMITED, 
    CONFIG_LSA_SVD_UNLIMITED
]

import numpy as np
import torch
from tqdm import tqdm
from transformers import pipeline
from sentence_transformers import SentenceTransformer, util
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD

try:
    from rank_bm25 import BM25Okapi
    HAS_BM25_LIB = True
except ImportError:
    HAS_BM25_LIB = False

def limpiar_para_bart(texto):
    if "Maturity Progression" in texto:
        return texto.split("Maturity Progression")[0].strip()
    return texto[:1000]

# ==============================================================================
# FUNCIONES ATÓMICAS DE INFERENCIA (Evita repetición de código)
# Todas devuelven una matriz (Controles x Dominios)
# ==============================================================================

def inferencia_nli(m_cfg, test_ids, d_dict, lista_definiciones_texto, device_id):
    m_name = m_cfg['name']
    b_size = 1 if ("BART" in m_name or "Large" in m_name) else 8
    classifier = pipeline("zero-shot-classification", model=m_cfg['id'], device=device_id, batch_size=b_size)
    etiquetas_mod = [limpiar_para_bart(d) if "BART" in m_name else d for d in lista_definiciones_texto]
    
    mat = np.zeros((len(test_ids), len(lista_definiciones_texto)))
    for i, id_c in enumerate(tqdm(test_ids, desc=f"   {m_name}", leave=False)):
        out = classifier(d_dict[id_c], etiquetas_mod, multi_label=True, truncation=True)
        score_dict = {l: sc for l, sc in zip(out['labels'], out['scores'])}
        for j, original in enumerate(etiquetas_mod):
            mat[i, j] = score_dict[original]
    del classifier
    return mat

def inferencia_sbert(m_cfg, test_ids, d_dict, lista_definiciones_texto, device_id):
    m_name = m_cfg['name']
    model = SentenceTransformer(m_cfg['id'], device='cuda' if device_id == 0 else 'cpu', trust_remote_code=True)

    if "8k" in m_name:
        model.max_seq_length = 8192
    elif "4k" in m_name:
        model.max_seq_length = 4096
    else:
        model.max_seq_length = 512

    b_size_enc = 2 if "8k" in m_name else (4 if "4k" in m_name else 16)
    
    emb_defs = model.encode(lista_definiciones_texto, convert_to_tensor=True, show_progress_bar=False, batch_size=b_size_enc)
    
    mat = np.zeros((len(test_ids), len(lista_definiciones_texto)))
    for i, id_c in enumerate(tqdm(test_ids, desc=f"   {m_name}", leave=False)):
        emb_text = model.encode(d_dict[id_c], convert_to_tensor=True, show_progress_bar=False, batch_size=b_size_enc)
        mat[i, :] = util.cos_sim(emb_text, emb_defs)[0].cpu().numpy()
        
    del model
    return mat

def inferencia_lexica_tfidf(test_ids, d_dict, lista_definiciones_texto):
    vec = TfidfVectorizer(stop_words='english')
    d_vec = vec.fit_transform(lista_definiciones_texto)
    c_vec = vec.transform([d_dict[id_c] for id_c in test_ids])
    return cosine_similarity(c_vec, d_vec)

def inferencia_lexica_jaccard(test_ids, d_dict, lista_definiciones_texto):
    mat = np.zeros((len(test_ids), len(lista_definiciones_texto)))
    for i, id_c in enumerate(test_ids):
        s1 = set(d_dict[id_c].lower().split())
        for j, d_txt in enumerate(lista_definiciones_texto):
            s2 = set(d_txt.lower().split())
            mat[i, j] = len(s1 & s2) / len(s1 | s2) if len(s1 | s2) > 0 else 0
    return mat

def inferencia_lexica_bm25(test_ids, d_dict, lista_definiciones_texto):
    mat = np.zeros((len(test_ids), len(lista_definiciones_texto)))
    if HAS_BM25_LIB:
        bm25_obj = BM25Okapi([d.lower().split() for d in lista_definiciones_texto])
        for i, id_c in enumerate(test_ids): 
            mat[i, :] = bm25_obj.get_scores(d_dict[id_c].lower().split())
    return mat

def inferencia_lexica_bow(test_ids, d_dict, lista_definiciones_texto):
    vec = CountVectorizer(stop_words='english')
    d_vec = vec.fit_transform(lista_definiciones_texto)
    c_vec = vec.transform([d_dict[id_c] for id_c in test_ids])
    return cosine_similarity(c_vec, d_vec)

def inferencia_lexica_tfidf_char(test_ids, d_dict, lista_definiciones_texto):
    vec = TfidfVectorizer(analyzer='char_wb', ngram_range=(3,5))
    d_vec = vec.fit_transform(lista_definiciones_texto)
    c_vec = vec.transform([d_dict[id_c] for id_c in test_ids])
    return cosine_similarity(c_vec, d_vec)

def inferencia_lexica_dice(test_ids, d_dict, lista_definiciones_texto):
    mat = np.zeros((len(test_ids), len(lista_definiciones_texto)))
    for i, id_c in enumerate(test_ids):
        s1 = set(d_dict[id_c].lower().split())
        for j, d_txt in enumerate(lista_definiciones_texto):
            s2 = set(d_txt.lower().split())
            mat[i, j] = (2.0 * len(s1 & s2)) / (len(s1) + len(s2)) if (len(s1) + len(s2)) > 0 else 0
    return mat

def inferencia_lexica_overlap(test_ids, d_dict, lista_definiciones_texto):
    mat = np.zeros((len(test_ids), len(lista_definiciones_texto)))
    for i, id_c in enumerate(test_ids):
        s1 = set(d_dict[id_c].lower().split())
        for j, d_txt in enumerate(lista_definiciones_texto):
            s2 = set(d_txt.lower().split())
            mini = min(len(s1), len(s2))
            mat[i, j] = len(s1 & s2) / mini if mini > 0 else 0
    return mat

def inferencia_lexica_lsa(test_ids, d_dict, lista_definiciones_texto):
    vec = TfidfVectorizer(stop_words='english')
    all_text = lista_definiciones_texto + [d_dict[id_c] for id_c in test_ids]
    tfidf_mat = vec.fit_transform(all_text)
    svd = TruncatedSVD(n_components=min(15, tfidf_mat.shape[1]-1), random_state=random_state)
    lsa_mat = svd.fit_transform(tfidf_mat)
    d_vec = lsa_mat[:len(lista_definiciones_texto)]
    c_vec = lsa_mat[len(lista_definiciones_texto):]
    return cosine_similarity(c_vec, d_vec)

# ==============================================================================
# ==============================================================================
# FASE 2: MODELOS DE BOOSTING Y OPTIMIZACIÓN (OPTUNA)
# ==============================================================================
# ==============================================================================

# Algoritmos y fuentes base
# HistGradient puede ser descartado debido al alto tiempo de cómputo que implica
ALGORITMOS_BOOSTING = ['LightGBM', 'ExtraTrees', 'XGBoost', 'CatBoost', 'NGBoost', 'HistGradient', 'TabNet']
FUENTES_DATOS_BOOSTING = ['Puro', 'backtranslation']

# Generador automático del registro de la Fase 2
MODELS_PHASE_2 = []
for algo in ALGORITMOS_BOOSTING:
    for fuente in FUENTES_DATOS_BOOSTING:
        name_str = f"{algo} Puro" if fuente == 'Puro' else f"{algo} + {fuente}"
        MODELS_PHASE_2.append({"name": name_str, "algo": algo, "fuente": fuente})

# Número de trials base para Optuna (se multiplica por N_params en el script)
OPTUNA_BASE_TRIALS = 10

# ==============================================================================
# FUNCIONES ATÓMICAS DE BOOSTING (Espacio de Búsqueda Optuna independientes)
# ==============================================================================

from catboost import CatBoostClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.ensemble import ExtraTreesClassifier, HistGradientBoostingClassifier
from sklearn.multioutput import MultiOutputClassifier
from ngboost import NGBClassifier
from pytorch_tabnet.multitask import TabNetMultiTaskClassifier

# Parche estructural para compatibilidad estricta con Scikit-Learn (NGBoost)
class CustomNGB(NGBClassifier):
    def fit(self, X, y, **kwargs):
        super().fit(X, y, **kwargs)
        self.classes_ = np.unique(y)
        return self

def build_optuna_catboost(trial, random_seed, n_threads=1):
    param = {
        'iterations': trial.suggest_int('iterations', 300, 800),
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3, log=True),
        'depth': trial.suggest_int('depth', 4, 7),
        'l2_leaf_reg': trial.suggest_float('l2_leaf_reg', 1e-3, 10.0, log=True),
        'loss_function': 'MultiCrossEntropy',
        'eval_metric': 'HammingLoss',
        'random_seed': random_seed,
        'verbose': 0,
        'thread_count': n_threads
    }
    return CatBoostClassifier(**param)

def build_optuna_xgboost(trial, random_seed, n_threads=1, n_jobs_dominios=1):
    param = {
        'n_estimators': trial.suggest_int('n_estimators', 100, 300),
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3, log=True),
        'max_depth': trial.suggest_int('max_depth', 3, 7),
        'reg_lambda': trial.suggest_float('reg_lambda', 1e-3, 10.0, log=True),
        'random_state': random_seed,
        'n_jobs': n_threads,
        'eval_metric': 'logloss'
    }
    return MultiOutputClassifier(XGBClassifier(**param), n_jobs=n_jobs_dominios)

def build_optuna_lightgbm(trial, random_seed, n_threads=1, n_jobs_dominios=1):
    param = {
        'n_estimators': trial.suggest_int('n_estimators', 100, 500),
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3, log=True),
        'max_depth': trial.suggest_int('max_depth', 3, 9),
        'reg_lambda': trial.suggest_float('reg_lambda', 1e-3, 10.0, log=True),
        'random_state': random_seed,
        'n_jobs': n_threads,
        'verbose': -1
    }
    return MultiOutputClassifier(LGBMClassifier(**param), n_jobs=n_jobs_dominios)

def build_optuna_extratrees(trial, random_seed, n_threads=1, n_jobs_dominios=1):
    param = {
        'n_estimators': trial.suggest_int('n_estimators', 100, 500),
        'max_depth': trial.suggest_int('max_depth', 5, 25),
        'min_samples_split': trial.suggest_int('min_samples_split', 2, 10),
        'random_state': random_seed,
        'n_jobs': n_threads
    }
    return MultiOutputClassifier(ExtraTreesClassifier(**param), n_jobs=n_jobs_dominios)

def build_optuna_histgradient(trial, random_seed, n_jobs_dominios=1):
    param = {
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3, log=True),
        'max_iter': trial.suggest_int('max_iter', 100, 300),
        'max_depth': trial.suggest_int('max_depth', 3, 9),
        'l2_regularization': trial.suggest_float('l2_regularization', 1e-3, 10.0, log=True),
        'random_state': random_seed
    }
    return MultiOutputClassifier(HistGradientBoostingClassifier(**param), n_jobs=n_jobs_dominios)

def build_optuna_ngboost(trial, random_seed, n_jobs_dominios=1):
    param = {
        'n_estimators': trial.suggest_int('n_estimators', 50, 150),
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.2, log=True),
        'random_state': random_seed,
        'verbose': False
    }
    return MultiOutputClassifier(CustomNGB(**param), n_jobs=n_jobs_dominios)

def build_optuna_tabnet(trial, random_seed):
    param = {
        'n_d': trial.suggest_int('n_d', 8, 32),
        'n_a': trial.suggest_int('n_a', 8, 32),
        'n_steps': trial.suggest_int('n_steps', 3, 5),
        'gamma': trial.suggest_float('gamma', 1.0, 2.0),
        'verbose': 0,
        'seed': random_seed,
        'device_name': 'cpu'
    }
    return TabNetMultiTaskClassifier(**param)

# ==============================================================================
# ==============================================================================
# FASE 3: CUALIFICACIÓN RIGUROSA Y FRONTERA DE PARETO
# (Modelos sobrevivientes a la Guillotina de Varianza y Eficiencia)
# ==============================================================================
# ==============================================================================

# ==============================================================================
# ==============================================================================
# FASE 3: CUALIFICACIÓN RIGUROSA Y FRONTERA DE PARETO
# (Modelos sobrevivientes a la Guillotina de Varianza, Eficiencia y Poda de Pareto)
# ACTUALIZAR LUEGO DE CORRER EL SCRIPT 4_RIGOROUS_MODEL_QUALIFICATION.PY
# ==============================================================================
# ==============================================================================

#last version: 09 dec 11:00

# ---------------------------------------------------------
# SOBREVIVIENTES NEURONALES Y LÉXICOS (7 Modelos)
# ---------------------------------------------------------
# Se eliminan: BM25_Lex, Overlap_Lex, Dice_Lex y Jaccard_Lex (Score < 50)
# Se podan además: GTE_ModernBERT (alta latencia, dominado por Snowflake_Arctic_L)
#                  y LSA_SVD_Unlimited (dominado por TFIDF_Lex y BoW_Cosine)
MODELS_PHASE_3_NN = [
    CONFIG_SNOWFLAKE_M_2K,
    CONFIG_SNOWFLAKE_L_8K,
    CONFIG_NOMIC_V1_8K,
    CONFIG_NOMIC_V1_5_8K,
    CONFIG_TFIDF_LEX_UNLIMITED,
    CONFIG_BOW_UNLIMITED,
    CONFIG_TFIDF_CHAR_UNLIMITED
]

# ---------------------------------------------------------
# SOBREVIVIENTES BOOSTING (4 Modelos)
# ---------------------------------------------------------
# Se eliminan por Guillotina de Varianza (9 modelos): LightGBM (Puro/BT),
#   ExtraTrees (BT), XGBoost (BT), HistGradient (Puro), NGBoost (Puro/BT) y TabNet (Puro/BT)
# Se poda además: HistGradient + backtranslation (cuello de botella en tiempo, dominado por CatBoost)
# ---------------------------------------------------------

MODELS_PHASE_3_BOOST = [
    {
        "name": "ExtraTrees Puro",
        "type": "boost",
        "algo": "ExtraTrees",
        "fuente": "Puro",
        "params": {
            'n_estimators': 159,
            'max_depth': 23,
            'min_samples_split': 6,
            'n_jobs': 1,
            'random_state': random_state
        }
    },
    {
        "name": "XGBoost Puro",
        "type": "boost",
        "algo": "XGBoost",
        "fuente": "Puro",
        "params": {
            'n_estimators': 149,
            'learning_rate': 0.20905536465404256,
            'max_depth': 6,
            'reg_lambda': 0.17169443566563192,
            'eval_metric': 'logloss',
            'n_jobs': 1,
            'random_state': random_state
        }
    },
    {
        "name": "CatBoost Puro",
        "type": "boost",
        "algo": "CatBoost",
        "fuente": "Puro",
        "params": {
            'iterations': 452,
            'learning_rate': 0.05958389350068958,
            'depth': 5,
            'l2_leaf_reg': 0.014618962793704957,
            'loss_function': 'MultiCrossEntropy',
            'verbose': 0,
            'thread_count': 1,
            'random_seed': random_state
        }
    },
    {
        "name": "CatBoost + backtranslation",
        "type": "boost",
        "algo": "CatBoost",
        "fuente": "backtranslation",
        "params": {
            'iterations': 389,
            'learning_rate': 0.07521439106679324,
            'depth': 4,
            'l2_leaf_reg': 9.639757903159516,
            'loss_function': 'MultiCrossEntropy',
            'verbose': 0,
            'thread_count': 1,
            'random_seed': random_state
        }
    }
]


# ---------------------------------------------------------
# COMITÉ PRE-OPTIMIZACIÓN (11 EXPERTOS)
# ---------------------------------------------------------
MODELS_PHASE_3_ALL = MODELS_PHASE_3_NN + MODELS_PHASE_3_BOOST



# ==============================================================================
# FASE 4: EL COMITÉ HÍBRIDO ÓPTIMO (K=5, Pareto-Eficiente)
# ==============================================================================
#last version: 10 dec 11.15

MODELS_PHASE_4_FINAL_COMMITTEE = [
    CONFIG_SNOWFLAKE_L_8K,
    CONFIG_NOMIC_V1_8K,
    CONFIG_TFIDF_CHAR_UNLIMITED,
    {
        "name": "ExtraTrees Puro",
        "type": "boost",
        "algo": "ExtraTrees",
        "fuente": "Puro",
        "params": {
            'n_estimators': 159,
            'max_depth': 23,
            'min_samples_split': 6,
            'n_jobs': 1,
            'random_state': random_state
        }
    },

    {
        "name": "CatBoost + backtranslation",
        "type": "boost",
        "algo": "CatBoost",
        "fuente": "backtranslation",
        "params": {
            'iterations': 389,
            'learning_rate': 0.07521439106679324,
            'depth': 4,
            'l2_leaf_reg': 9.639757903159516,
            'loss_function': 'MultiCrossEntropy',
            'verbose': 0,
            'thread_count': 1,
            'random_seed': random_state
        }
    }

]

# Pesos exactos extraídos de la frontera de Pareto para K5 (PM@2N = 76.1463%)
FINAL_COMMITTEE_WEIGHTS = {
    "CatBoost + backtranslation": 0.276450,
    "ExtraTrees Puro": 0.268073,
    "TFIDF_Char_Unlimited": 0.176389,
    "Snowflake_Arctic_L_8k": 0.150376,
    "Nomic_v1_8k": 0.128713,
}

# Normalización de seguridad
suma_pesos = sum(FINAL_COMMITTEE_WEIGHTS.values())
FINAL_COMMITTEE_WEIGHTS = {k: v / suma_pesos for k, v in FINAL_COMMITTEE_WEIGHTS.items()}