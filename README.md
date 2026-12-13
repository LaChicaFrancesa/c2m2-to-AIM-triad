# Reproducible AIM-Driven Cybersecurity Maturity Assessment

Machine-learning pipeline that automatically categorizes the controls of the
[Cybersecurity Capability Maturity Model (C2M2, v2.1)](https://www.energy.gov/cicm/cybersecurity-capability-maturity-model-c2m2)
into the **13 abstract domains of the AIM Triad**, and then assembles and diagnoses a
minimal, calibrated committee of heterogeneous experts (deep embeddings + lexical scorers +
boosting algorithms) that maximizes the proposed top-window accuracy metric **PM@2N**.

The project reproduces the empirical study of a thesis and is designed so that any qualified
researcher can rebuild the pipeline from scratch and verify every reported metric. All runtime
artifacts are written to the repository-level `outputs/` tree, regardless of the working
directory from which a script is launched.

---

## Research Question in One Paragraph

> Given the natural-language text of a C2M2 practice (*title + clarification*), and a manually
> curated *Ground Truth* mapping, can a committee of complementary text-mining models
> (neural vs. lexical vs. boosting) rank the 13 AIM domains of each control well enough that all
> of its true domains fall inside the top-2N window of the ranked list — and can that committee
> be selected, diagnosed, calibrated, and minimized in a fully auditable way?

---

## Key Concepts

| Concept | Description |
|---|---|
| **C2M2** | U.S. DoE capability-maturity framework. Source corpus: **356 MIL1 practices** across 10 evaluation domains. |
| **AIM Triad** | Research framework whose 13 domains abstract and unify several maturity models. Target label set. |
| **Ground Truth** | Manual expert mapping `C2M2 → AIM`: **800 domain assignments** over 13 AIM domains, with heavy class imbalance (RISK: 104 vs. LEGAL: 15), which motivates data augmentation. |
| **PM@2N (Perfect Match @ 2N)** | Proposed metric. For a control *c* with N true domains, a *hit* is recorded when all of them appear inside the top-2N positions of the ranked prediction. Aggregated over controls and folds. |
| **Dual evaluation** | Every neural/lexical model runs twice: on the original corpus and on a regex-obfuscated corpus (`[HIDDEN DOMAIN]`, `[HIDDEN REFERENCE]`) that quantifies data leakage via lexical cues. |
| **Committee (ensemble)** | Set of surviving expert models, combined with calibrated weights, selected by enumeration/search and Pareto-efficiency analysis. |

---

## Repository Layout

```text
.
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── datos.py                  # knowledge base (C2M2 corpus, AIM definitions, Ground Truth)
│
├── src/
│   ├── output_paths.py           # single source of truth for the outputs/ tree
│   ├── configuration.py          # model registries, committee weights, inference helpers
│   ├── 1_hybrid_nn_tournament.py
│   ├── 2_c2m2_data_augmentation.py
│   ├── 3_hybrid_boosting_tournament.py
│   ├── 4_Rigorous_Model_Qualification.py
│   ├── 5_Committee_Optimization_and_Performance_Curve.py
│   └── 6_Error_Analysis_Bias_K5.py
│
├── outputs/                      # generated artifacts (plus a few pre-computed ones)
│   ├── metrics/                  # consolidated CSV / XLSX tables
│   ├── audits/                   # self-contained HTML reports
│   ├── figures/                  # PNG charts
│   ├── data/                     # back-translated corpus consumed by boosting
│   ├── logs/                     # CatBoost training logs
│   └── legacy/                   # archived old artifacts (not used by the pipeline)
│
└── docs/                         # thesis / paper material
    ├── section_propuesta.md
    └── section_template.md
```

> **Naming note.** The numeric prefixes reflect implementation history, not strict execution
> order. The recommended order is documented below.

---

## Installation

### Requirements

- Python **3.10+** (validated and pinned on Python **3.13.3**)
- `pip` and `git`
- Optional but recommended: an NVIDIA CUDA GPU for the SBERT embedding models (scripts 1, 5, and 6)
- ≥ 32 GB RAM for the dense boosting matrices (TabNet, HistGradient, NGBoost, ExtraTrees, CatBoost)
- **Linux** (recommended for exact numerical replication; see [Cross-OS Numerical Differences](#cross-os-numerical-differences-linux-vs-macos) below)

### Setup

```bash
git clone <REPO_URL>
cd c2m2-aim-committee

# Create and activate an isolated environment (.gitignore ignores venv*/, .venv/, env/)
python3 -m venv venv
source venv/bin/activate           # Linux / macOS
# venv\Scripts\activate            # Windows

python -m pip install --upgrade pip
pip install -r requirements.txt
```

If you need a specific CUDA build of PyTorch, install it first from
<https://pytorch.org>, then run `pip install -r requirements.txt`.

The first execution also downloads the Hugging Face embedding models. Expect several GB of
disk usage and a one-time download delay.

### Version pinning

`requirements.txt` is **pinned** to the exact package versions of the reference Python 3.13.3
environment (including `numpy==2.5.1`, `pandas==2.3.3`, `scipy==1.18.0`, `scikit-learn==1.9.0`,
`torch==2.5.1`, `transformers==5.14.1`, `sentence-transformers==5.6.1`, `einops==0.8.2`,
`catboost==1.2.10`, `xgboost==3.4.0`, `lightgbm==4.7.0`, `ngboost==0.5.11`,
`pytorch-tabnet==4.1.0`, `optuna==4.9.0`, and `openpyxl==3.1.5`) to support deterministic
replication across Linux machines. If you upgrade packages or replicate on another machine, you
can snapshot your environment with:

```bash
pip freeze > requirements-<YYYY-MM-DD>.txt
```

### Troubleshooting the environment

- **SciPy on macOS**: SciPy 1.15.x was observed to fail on macOS with
  `dlopen(...): section '__DATA/__thread_bss' has a zero-fill type`. The current manifest pins
  `scipy==1.18.0`; if you encounter that loader error on an older macOS/Python setup, pin
  `scipy==1.14.1`.
- **`rank-bm25` missing**: the lexical BM25 scorer degrades gracefully to zeros. It is pinned in
  `requirements.txt` (`rank-bm25==0.2.2`).
- **HTML parsing & Excel export**: `beautifulsoup4` (used by script 5) and `openpyxl` (used by
  script 6 to export `6_Omnibus_26_MultiLabel_Metrics_K5.xlsx`) are included in
  `requirements.txt`.

---

## Recommended Execution Order

Run the commands from the repository root. Paths are resolved relative to `src/output_paths.py`,
so launching from `src/` also works.

```bash
# 1) Knowledge base: imported automatically; nothing to run.

# 2) Optional: back-translation & class-imbalance distribution charts.
#    A frozen outputs/data/datos_sinteticos_backtranslation.py is already included —
#    do NOT re-run back-translation for exact replication (keep SOLO_GRAFICOS = True
#    to only regenerate the distribution charts and run the integrity audit).
python src/2_c2m2_data_augmentation.py

# 3) Neural + lexical tournament (13 experts, dual corpus).
#    NOTE: Defaults to SOLO_GRAFICOS = True (chart-only from CSV). Set to False for a full run.
python src/1_hybrid_nn_tournament.py

# 4) Boosting tournament (CPU, configuration-driven via src/configuration.py).
#    NOTE: Defaults to SOLO_GRAFICOS = True (chart-only from CSV). Set to False for a full run
#    (MODO_PRUEBA_ACOTADA defaults to False inside the script for all 356 controls).
python src/3_hybrid_boosting_tournament.py

# 5) Rigorous model qualification (stability filter + Pareto frontier + efficiency ranking).
python src/4_Rigorous_Model_Qualification.py

# 6) Committee search. First set EJECUTAR_OPTIMIZACION = True in the script, then:
python src/5_Committee_Optimization_and_Performance_Curve.py
# Then set EJECUTAR_OPTIMIZACION = False and run again to draw the performance curve:
python src/5_Committee_Optimization_and_Performance_Curve.py

# 7) Near-miss / far-miss diagnostics & 26-metric omnibus benchmark for the final K=5 committee.
python src/6_Error_Analysis_Bias_K5.py
# Or rebuild HTML / PNG / XLSX from cached inference in seconds:
# python src/6_Error_Analysis_Bias_K5.py --solo-html
```

### Ordering notes

- **Chart-only flags (`SOLO_GRAFICOS`)**: Scripts `1`, `2`, and `3` currently default to
  `SOLO_GRAFICOS = True` so figures can be regenerated quickly from existing CSV/data artifacts.
  Set `SOLO_GRAFICOS = False` inside a script when you want to re-run its full evaluation or
  training phase.
- **Frozen back-translation corpus**: `2_c2m2_data_augmentation.py` queries the live Google
  Translate API, which is inherently non-deterministic. For exact replication of downstream
  phases, treat the checked-in `outputs/data/datos_sinteticos_backtranslation.py` as a frozen
  static input and leave `SOLO_GRAFICOS = True` in script 2. If the synthetic file is absent,
  script 3 silently falls back to the pure configurations.
- **Bounded trial mode (`MODO_PRUEBA_ACOTADA`)**: `3_hybrid_boosting_tournament.py` defines
  `MODO_PRUEBA_ACOTADA = False` locally (full 356-control run with `OPTUNA_BASE_TRIALS = 10`).
  Set it to `True` inside script 3 only if you want a fast smoke test (up to 6 controls per
  domain, `OPTUNA_BASE_TRIALS = 2`).
- **Phase-prefixed artifact names**: Scripts `1` and `3` write phase-prefixed outputs
  (`1_1_*`..`1_6_*` and `3_1_*`..`3_6_*`), and `4_Rigorous_Model_Qualification.py` reads
  `1_2_13_NN_Obfuscated_3_Metrics.html`, `3_2_14_Boosting_Obfuscated_3_Metrics.html`,
  `1_3_13_Models_Metrics_Summary.csv`, and `3_3_14_Boosting_Metrics_Summary.csv`.
- Script `5` explores committee sizes `K = 2 … 11` (the 11 survivors registered in
  `configuration.MODELS_PHASE_3_ALL`). Script `6` uses the already-selected **K=5** final
  committee from `configuration.MODELS_PHASE_4_FINAL_COMMITTEE` (`PM@2N = 76.1463%`); it does
  not read the output of script `5`.
- The P/B/τ combinatorial calibration script (`7_find_values_p_b_tau.py`) was **retired from the
  pipeline** (and therefore from this catalog).
- Scripts `5` (when `EJECUTAR_OPTIMIZACION = True`) and `6` (on a full run without `--solo-html`)
  perform heavy inference; script `5` additionally runs `1500 × K` Optuna trials per committee
  size. Run them on a machine with a GPU and enough RAM; expect long runtimes.

---

## Script Catalog

### Shared modules

| Script | What it does | Main outputs |
|---|---|---|
| `src/output_paths.py` | Centralizes every `outputs/` path (`METRICS_DIR`, `AUDITS_DIR`, `FIGURES_DIR`, `DATA_DIR`, `LOGS_DIR`). Creates directories on demand so scripts can run from any working directory. | none (path helpers) |
| `src/configuration.py` | Single source of truth for the pipeline configuration: global `random_state = 42`, 5 SBERT models, 8 lexical scorers, 7 boosting/tabular algorithms (`LightGBM`, `ExtraTrees`, `XGBoost`, `CatBoost`, `NGBoost`, `HistGradient`, `TabNet`) × `{Puro, backtranslation}` (14 configurations), the phase-3 survivors (11 experts: 7 neural/lexical + 4 boosting), the final Pareto-efficient **K=5** committee (`PM@2N = 76.1463%`) and its normalized weights, reusable inference functions, and the Optuna search-space builders. | none (imported by other scripts) |

### Data preparation

| Script | What it does | Main outputs |
|---|---|---|
| `data/datos.py` | Knowledge base. Exposes the 356 C2M2 controls (`raw_descripcion_c2m2`), the regex-obfuscated corpus (`descripcion_c2m2_ofuscada_temp`), the 13 expanded AIM definitions (`base_dominios_ampliados`), and the 800 expert labels (`c2m2_ground_truth`). | none (in-memory dictionaries) |
| `src/2_c2m2_data_augmentation.py` | Back-translates (EN→ES→EN) controls belonging to minority domains (< 30 labels; 31 controls across `CULTURE AND SOCIETY` and `LEGAL AND REGULATORY FRAMEWORK`) via Google Translate JSON endpoints (`MAX_RPS = 5`, retries with backoff, resumable output). Defaults to `SOLO_GRAFICOS = True`, reading the frozen `datos_sinteticos_backtranslation.py` to plot label-cardinality & domain-frequency comparisons (800 DPI) and run a back-translation integrity audit. | `outputs/data/datos_sinteticos_backtranslation_local.py` (when `SOLO_GRAFICOS = False`); `outputs/figures/2_1_C2M2_Domains_Per_Control_local.png`, `2_2_C2M2_Domain_Frequency_local.png` |

### Tournaments

| Script | What it does | Main outputs |
|---|---|---|
| `src/1_hybrid_nn_tournament.py` | Runs the 13 phase-1 models from `configuration.MODELS_PHASE_1` (5 SBERT + 8 lexical scorers) over the 356 controls against the 13 AIM definitions using 5-fold CV on both original and obfuscated corpora (PM@2N, LRAP, Ranking Loss). Defaults to `SOLO_GRAFICOS = True` to regenerate its 3 individual metric charts from the CSV. | `outputs/metrics/1_3_13_Models_Metrics_Summary.csv`; `outputs/audits/1_1_13_NN_Original_3_Metrics.html`, `1_2_13_NN_Obfuscated_3_Metrics.html`; `outputs/figures/1_4_13_Models_PerfectMatch_Teal.png`, `1_5_13_Models_LRAP_Teal.png`, `1_6_13_Models_RankingLoss_Teal.png` |
| `src/3_hybrid_boosting_tournament.py` | Configuration-driven CPU boosting tournament using `configuration.MODELS_PHASE_2` (7 algorithms: LightGBM, ExtraTrees, XGBoost, CatBoost, NGBoost, HistGradient, TabNet × {Puro, + backtranslation} → 14 configurations) and `OPTUNA_BASE_TRIALS = 10`. TF-IDF with 25k features and 1–3-grams (dense `float32` for TabNet, HistGradient, NGBoost). Evaluates obfuscated first, then original, with 5-fold CV, `TPESampler(seed=42)`, `n_jobs = 1` for Optuna, `N_HILOS = 1` per model, `N_WORKERS_DOMINIOS = 4` across domains, and per-trial/fold RAM cleanup. Defaults to `SOLO_GRAFICOS = True` to regenerate its 3 individual metric charts from the CSV. | `outputs/metrics/3_3_<N>_Boosting_Metrics_Summary.csv`; `outputs/audits/3_1_<N>_Boosting_Original_3_Metrics.html`, `3_2_<N>_Boosting_Obfuscated_3_Metrics.html`; `outputs/figures/3_4_<N>_Boosting_PerfectMatch_Green.png`, `3_5_<N>_Boosting_LRAP_Green.png`, `3_6_<N>_Boosting_RankingLoss_Green.png` (currently `<N> = 14`) |

### Qualification and Pareto analysis

| Script | What it does | Main outputs |
|---|---|---|
| `src/4_Rigorous_Model_Qualification.py` | Qualification and Pareto analysis script (no chart-only flag: it always recomputes from its inputs). Extracts inference times from the HTML audits, applies a variance/stability filter to boosting configurations (structure: tree depth / TabNet `n_d` CV ≤ 35%, or learning-rate CV ≤ 25% when depth is not tuned; effort: `n_estimators` / `iterations` / `max_iter` / TabNet `n_steps` CV ≤ 40%; neural/lexical models are deterministic and auto-approved), ranks the stable models with a normalized efficiency score (70% accuracy + 30% log-time, cutoff at 50.0), draws two Spearman correlation charts over all models, and prints a LaTeX committee-selection block plus best-fold `PARAMS_*` hyperparameters for `configuration.py`. Exits with an error if either input CSV is absent (no HTML fallback). | `outputs/figures/4_0_Stability_Quadrants.png`, `4_1_Validation_PM_vs_LRAP.png`, `4_2_Validation_PM_vs_RankingLoss.png`, `4_3_Pareto_Frontier.png`, `4_4_Efficiency_Ranking.png`; `outputs/logs/4_5_Qualification_Report.txt` |

### Committee search and diagnostics

| Script | What it does | Main outputs |
|---|---|---|
| `src/5_Committee_Optimization_and_Performance_Curve.py` | Builds the 11 phase-3 expert score matrices on the obfuscated corpus (`N_HILOS = 1`, `N_WORKERS_DOMINIOS = 4`), then searches committees of every size `K = 2 … 11`. For each K, Optuna (`TPESampler(seed=42)`, `n_jobs = 1`, `1500 × K` trials) proposes importance weights; only the top-K survive, are normalized, and are scored with 5-fold PM@2N. Writes one interactive HTML report per K. When `EJECUTAR_OPTIMIZACION = False`, skips inference/search and parses existing reports to draw the trade-off curve. | `outputs/audits/5_Committee_Mixed_Size_<K>.html`; `outputs/figures/5_Committee_Performance_Curve.png` |
| `src/6_Error_Analysis_Bias_K5.py` | Runs the final **K=5** committee (`configuration.MODELS_PHASE_4_FINAL_COMMITTEE`) on the obfuscated corpus, caches the fused score matrix and timings, performs forensic Near-Miss vs. Far-Miss error analysis with an AIM Triad Venn diagram and per-control full 13-domain rankings, and exports a 26-metric multi-label omnibus benchmark (ranking/ROC/PR curves, bipartition at Top-2N / Top-1N / threshold ≥ 0.5, and 13 per-domain 2×2 confusion matrices). Supports `--solo-html` to rebuild all outputs from cache. | `outputs/audits/6_Error_Analysis_Bias_K5.html`; `outputs/figures/6_Error_Mixed_Committee_K5.png`; `outputs/metrics/6_Omnibus_26_MultiLabel_Metrics_K5.xlsx`; `outputs/data/cache_inferencia_k5.npz`, `cache_tiempos_k5.json` |

---

## Where Everything Is Saved

All scripts write through `src/output_paths.py`, so the location is independent of the current
working directory.

| Folder | Contents | Produced by |
|---|---|---|
| `outputs/metrics/` | `1_3_13_Models_Metrics_Summary.csv`, `3_3_14_Boosting_Metrics_Summary.csv`, `6_Omnibus_26_MultiLabel_Metrics_K5.xlsx` | scripts 1, 3, 6 |
| `outputs/audits/` | `1_1_13_NN_Original_3_Metrics.html`, `1_2_13_NN_Obfuscated_3_Metrics.html`, `3_1_14_Boosting_Original_3_Metrics.html`, `3_2_14_Boosting_Obfuscated_3_Metrics.html`, `5_Committee_Mixed_Size_<K>.html` (`K = 2 … 11`), `6_Error_Analysis_Bias_K5.html` | scripts 1, 3, 5, 6 |
| `outputs/figures/` | `1_4_13_Models_PerfectMatch_Teal.png`, `1_5_13_Models_LRAP_Teal.png`, `1_6_13_Models_RankingLoss_Teal.png`, `2_1_C2M2_Domains_Per_Control*.png`, `2_2_C2M2_Domain_Frequency*.png`, `3_4_14_Boosting_PerfectMatch_Green.png`, `3_5_14_Boosting_LRAP_Green.png`, `3_6_14_Boosting_RankingLoss_Green.png`, `4_0_Stability_Quadrants.png`, `4_1_Validation_PM_vs_LRAP.png`, `4_2_Validation_PM_vs_RankingLoss.png`, `4_3_Pareto_Frontier.png`, `4_4_Efficiency_Ranking.png`, `5_Committee_Performance_Curve.png`, `6_Error_Mixed_Committee_K5.png` | scripts 1, 2, 3, 4, 5, 6 |
| `outputs/data/` | `datos_sinteticos_backtranslation.py` (frozen synthetic corpus), `cache_inferencia_k5.npz`, `cache_tiempos_k5.json` | scripts 2, 6 |
| `outputs/logs/` | `catboost_info/` — CatBoost training logs (script 3); `4_5_Qualification_Report.txt` — full transcript of the qualification run (script 4) | scripts 3, 4 |
| `outputs/legacy/` | archived copies of old `src/` artifacts; **not** read by the current pipeline | historical |

Pre-computed artifacts from the reference runs are checked into `outputs/` for convenience (so
chart-only modes and `EJECUTAR_OPTIMIZACION = False` work out of the box). Re-running a script
with its compute flag enabled will overwrite matching filenames.

### Artifact glossary

- **`*_Metrics_Summary.csv`** — consolidated metrics per model: PM@2N, LRAP, and Ranking Loss for
  both corpus variants, plus the original-vs-obfuscated delta.
- **`*_3_Metrics.html`** — self-contained, auditable report with one row per control, its ground
  truth, and one color-coded ranked column per model, including the **WINDOW 2N** separator and
  the **PERFECT MATCH @ 2N** badge. These files are hot-saved after each model, so they are safe
  to inspect during a long run.
- **`1_4`–`1_6` & `3_4`–`3_6` individual metric charts (`.png`, 800 DPI)** — separate Original vs.
  Obfuscated bar charts with per-bar deltas for PM@2N, LRAP, and Ranking Loss (Teal for neural/lexical,
  Green for boosting).
- **`2_1_C2M2_Domains_Per_Control*.png` & `2_2_C2M2_Domain_Frequency*.png`** — comparative EDA
  charts showing label cardinality and per-domain frequency before and after selective
  back-translation (800 DPI).
- **`4_0`–`4_4` qualification charts (`.png`, 800 DPI)** — normalized stability quadrant map
  (approved vs. rejected boosting models, in % of the allowed CV limits), two Spearman
  correlation charts (PM@2N vs. LRAP and PM@2N vs. Ranking Loss, computed over **all** models),
  the Pareto frontier (accuracy vs. log-scale inference latency, stable models only), and the
  normalized efficiency ranking (70% accuracy + 30% speed, cutoff line at 50.0, stable models
  only).
- **`4_5_Qualification_Report.txt`** — full console transcript of the qualification run via a
  tee-logger: fold-by-fold hyperparameter audit with CV verdicts ([APPROVED]/[REJECTED]), a
  LaTeX committee-selection block ready for Overleaf, and the best-fold (minimum validation
  loss) `PARAMS_*` dictionaries of the surviving boosting models, ready to paste into
  `src/configuration.py`.
- **`5_Committee_Mixed_Size_<K>.html`** — interactive sortable committee report for a fixed size
  K: member set, mean/max/min fold accuracy, fold variance (`Delta`), inference time, and optimal
  weights.
- **`5_Committee_Performance_Curve.png`** — trade-off curve built from all `K = 2 … 11` committee
  reports, highlighting the minimum-variance robust path, exact ties, and top-7 peaks.
- **`6_Error_Analysis_Bias_K5.html`** — forensic error report for the final K=5 committee:
  ensemble configuration, per-expert timing breakdown, embedded AIM Triad Venn error map,
  per-control full 13-domain rankings, and global false-positive / Near-Miss / Far-Miss counters.
- **`6_Error_Mixed_Committee_K5.png`** — standalone 800 DPI AIM Triad structural Venn diagram
  mapping systemic false positives (left semicircle) and Far-Miss severity (right semicircle).
- **`6_Omnibus_26_MultiLabel_Metrics_K5.xlsx`** — three-sheet Excel benchmark for K=5:
  13 continuous ranking/ROC/PR metrics, 21 bipartition metrics across Top-2N / Top-1N / threshold
  ≥ 0.5, and 2×2 confusion matrices for all 13 AIM domains.
- **`cache_inferencia_k5.npz` & `cache_tiempos_k5.json`** — cached K=5 fused score matrix and
  timing breakdown enabling instant report/figure/Excel regeneration via `--solo-html`.

---

## Reproducibility Notes

- **Global seed:** `42` (`configuration.random_state`). Scripts 1 and 3 set the global `random`
  and NumPy seeds (and PyTorch seeds in script 1); all stochastic components receive explicit
  `random_state` / `random_seed` / `seed` values, including every K-Fold splitter.
- **Cross-validation:** 5 folds, shuffled, seed 42, for both tournaments and for the committee
  evaluations.
- **Optuna search and expected run-to-run variation.** Optuna studies are used in script 3 (per
  fold and per boosting configuration) and in script 5 (per committee size). Historically those
  studies were created *without a seeded sampler* (`optuna.create_study()` alone, which defaults to
  an unseeded TPE) and executed with parallel workers. Under those conditions the search was
  **inherently non-deterministic**: the sampled hyperparameters differed on every execution, and
  with parallel trials the completion order — which TPE reacts to — also changed.
  In the current codebase:
  - Both `3_hybrid_boosting_tournament.py` and `5_Committee_Optimization_and_Performance_Curve.py`
    seed every study with `TPESampler(seed=42)`, run Optuna trials sequentially (`n_jobs = 1`),
    and pin per-model threads to `N_HILOS = 1` for bit-level determinism on a given OS/platform.
- **Frozen back-translation input:** `2_c2m2_data_augmentation.py` depends on the live Google
  Translate API (subject to server-side model updates and rate-limit fallbacks). Do not re-run
  back-translation for reproducible experiments; use the frozen
  `outputs/data/datos_sinteticos_backtranslation.py` checked into the repository.
- **Resource controls:** Both `3_hybrid_boosting_tournament.py` and
  `5_Committee_Optimization_and_Performance_Curve.py` pin `OMP_NUM_THREADS`,
  `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`, `NUMEXPR_NUM_THREADS`,
  `torch.set_num_threads`, and per-model thread counts to `1` (`N_HILOS = 1`), while
  parallelizing independent binary domains in `MultiOutputClassifier` via `N_WORKERS_DOMINIOS = 4`
  (except NGBoost in script 3, which stays at `1`).
- **NGBoost compatibility:** `configuration.py` and `3_hybrid_boosting_tournament.py` define
  `CustomNGB`, which fills the missing `classes_` attribute required by scikit-learn's
  `MultiOutputClassifier`.
- **Dual corpus:** the neural/lexical tournament and the boosting tournament both evaluate the
  original and obfuscated corpora; the committee and diagnostics scripts operate on the obfuscated
  corpus.
- **Import paths:** scripts insert `../data` into `sys.path` themselves and import the knowledge
  base with `from datos import ...`; no manual `PYTHONPATH` is needed.
- **Heavy phases & caching:** script 5 (when `EJECUTAR_OPTIMIZACION = True`) and script 6 (on a
  full run) run SBERT and 5-fold boosting inference from scratch. Plan to run them on a GPU
  machine; once script 6 finishes, it saves `outputs/data/cache_inferencia_k5.npz` and
  `cache_tiempos_k5.json`, allowing `--solo-html` to rebuild its HTML, Venn diagram, and Excel
  benchmark in seconds.

### Cross-OS Numerical Differences (Linux vs. macOS)

Even with identical code, pinned dependencies (`requirements.txt`), fixed seeds (`42`), and
single-threaded model execution (`N_HILOS = 1`), **execution results may differ across operating
systems**:

- **Linux ↔ Linux:** Re-running the pipeline across different Linux machines with the same pinned
  environment produces **identical results**.
- **Linux ↔ macOS:** Running the same pipeline on **macOS** produces **slightly different numerical
  results** (for example, minor differences in selected Optuna hyperparameters, per-fold losses,
  and final PM@2N / LRAP / Ranking Loss metrics).

#### Why these variations occur

1. **Different BLAS/LAPACK backends and CPU vector instructions.** On Linux, NumPy/SciPy/scikit-learn
   wheels typically link against **OpenBLAS** (or Intel MKL) using x86_64 AVX2/AVX-512 kernels,
   whereas macOS commonly routes linear-algebra routines through Apple's **Accelerate (`vecLib`)**
   framework (and ARM64 NEON/AMX instructions on Apple Silicon). These backends unroll loops,
   vectorize reductions, and fuse multiply-add (**FMA**) instructions differently.
2. **Non-associativity of IEEE 754 floating-point arithmetic.** Floating-point addition is not
   associative (`(a + b) + c ≠ a + (b + c)`). Changing the order of partial sums or FMA rounding
   steps introduces last-bit rounding differences (typically ~`1e-7` to `1e-16`).
3. **Different system math libraries (`libm`) and compiler toolchains.** Linux (`glibc`/GCC) and
   macOS (Apple `libm`/Clang) use different low-level implementations for transcendental functions
   (`exp`, `log`, `sqrt`, etc.), which are invoked inside log-loss, softmax, TF-IDF normalization,
   and cosine similarity.
4. **Discrete amplification in tree boosting and hyperparameter search.** Gradient-boosted trees
   (XGBoost, LightGBM, CatBoost, HistGradientBoosting) and sequential optimizers (Optuna TPE)
   make discrete branching decisions (e.g., choosing a split point, assigning a value to a
   histogram bin, or breaking a tie between candidate trials). A single last-bit floating-point
   difference near a tie can flip one split or trial score, cascading into a slightly different
   tree structure and downstream metric.

> **Recommendation for exact replication:** Run the pipeline on **Linux** (or inside a Linux
> Docker container) using the pinned `requirements.txt`. When comparing Linux and macOS runs,
> evaluate agreement within a small numerical tolerance rather than expecting bitwise equality.

#### Technical references

- Goldberg, D. (1991). *What Every Computer Scientist Should Know About Floating-Point Arithmetic*.
  ACM Computing Surveys, 23(1), 5–48. <https://doi.org/10.1145/103162.103163>
- PyTorch Documentation — *Reproducibility*:
  <https://pytorch.org/docs/stable/notes/randomness.html>
  (*"Completely reproducible results are not guaranteed across PyTorch releases, individual
  commits, or different platforms."*)
- scikit-learn Documentation — *Common Pitfalls (Controlling Randomness)*:
  <https://scikit-learn.org/stable/common_pitfalls.html#controlling-randomness>
- XGBoost Documentation — *Parameters & Reproducibility*:
  <https://xgboost.readthedocs.io/en/stable/parameter.html>
- LightGBM Documentation — *Parameters (`deterministic`, `seed`)*:
  <https://lightgbm.readthedocs.io/en/latest/Parameters.html>

---

## Citation

*(Insert citation of the thesis / papers once published.)*

## License

*(Choose and insert — e.g., MIT for code, CC BY 4.0 for datasets.)*
