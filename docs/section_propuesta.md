# VI. Reproducibility and Implementation Protocol

The computational rigor of the findings presented in this work depends on their transparency and verifiability. This section provides a concise, step-by-step protocol for the reconstruction of the entire pipeline, enabling any qualified researcher to independently validate the reported performance metrics and the structural integrity of the resulting ensemble.

The entire implementation framework, including the source code and the necessary configuration, is publicly available on a dedicated GitHub repository ([Insert Repository Link Here]).

### A. Dataset Availability and Schema Definition

The experimental corpus is the Cybersecurity Capability Maturity Model (C2M2, version 2.1) ([Insert official C2M2 citation/link]): all $c = 356$ MIL1 practices across its ten evaluation domains. Since these practices are publicly disseminated text, redistribution imposes no confidentiality constraint.

Each control is released under a standardized schema:

- **ID**: Unique identifier (e.g., `ASSET-1a`).
- **Source_Text**: The verbatim practice text (prescriptive statement + authoritative clarification).
- **Cleaned_Text**: The classifier input $x_c$: concatenation of both subfields.
- **Obfuscated_Text**: A regex-sanitized variant in which control identifiers appear as `[HIDDEN REFERENCE]` and explicit C2M2 domain names as `[HIDDEN DOMAIN]`; it quantifies the data-leakage sensitivity of each model.
- **Ground_Truth_Labels**: The expert-assigned AIM domains $L(c)$ — the manually curated mapping of all 356 controls into the 13 AIM domains (800 assignments).

The class distribution is deliberately unbalanced (15 labels for LEGAL AND REGULATORY FRAMEWORK, 18 for CULTURE AND SOCIETY, up to 104 for RISK), an imbalance that Phase II explicitly mitigates.

### B. Computational Environment and Dependencies

The protocol executes in a standardized Python environment (Version X.Y.Z). Beyond the standard library, the pipeline uses the following packages: `numpy`, `pandas`, `scipy`, `scikit-learn`, `tqdm` (numerical and classical ML); `torch`, `transformers`, `sentence-transformers`, `rank-bm25` (optional; with graceful fallback) (NLP and deep learning); `catboost`, `xgboost`, `lightgbm`, `ngboost`, `pytorch-tabnet` (boosting family); `optuna` (hyperparameter search); `requests` (augmentation via the Google Translate JSON endpoint); `threadpoolctl` (thread capping in the GPU boosting variant); `beautifulsoup4` (parsing of the committee HTML reports); and `matplotlib`, `seaborn`, `adjustText`, `openpyxl` (visualization and tabular export). All imports use top-level entry points, so a single `pip install` pass reconstructs the environment.

Three experimental safeguards are required for faithful replication:

- **Determinism**: All stochastic subsystems are seeded to 42, including the $k$-fold splitter and the TPE sampler of every Optuna study.
- **Resource control**: The tournament scripts (Phases III–IV) pin thread pools to 1 (`OMP_NUM_THREADS`, `MKL_NUM_THREADS`, etc.), while Optuna fans out its trials across twenty workers; the committee-optimization and diagnosis scripts (Phases VI–IX) raise the pool to 20 threads and run TPE with `n_jobs = 3–4`. Latency values therefore reflect a fixed, per-phase resource allocation.
- **Hardware**: A CUDA GPU is recommended for the embedding models (with transparent CPU fallback); 32 GB RAM suffices for the dense conversions of the boosting phase. An optional CUDA path offloads CatBoost and XGBoost entirely to the GPU (Phase IV variant).

Two shared modules centralize reproducibility-critical settings: `configuration.py` — the model registries of each phase, the per-fold boosting parameters extracted from the best folds, the constant `random_state = 42`, and the final committee with its normalized weights — and `output_paths.py`, which defines the canonical `outputs/` layout (`metrics/`, `audits/`, `figures/`, `data/`) guaranteeing that every script writes to the same locations.

Since scripts do not enforce pinned versions, the repository ships a `requirements.txt` captured after successful replication to guarantee long-term provenance.

### C. The Replication Protocol: A Phased Workflow

The reconstruction is divided into nine sequential phases; each consumes only the artifacts of its predecessors. The file numbering reflects implementation history rather than execution order (e.g., the data-augmentation script `2_` must run before the boosting tournament `3_` although it feeds no neural model). The workflow, in actual invocation order, is summarized below and detailed in the subsections.

| Phase | Script | Role (one line) |
|---|---|---|
| I | `datos.py` | Knowledge base: C2M2 corpus, obfuscated corpus, 13 AIM definitions, Ground Truth |
| II | `2_c2m2_data_augmentation.py` | Back-translates minority-domain controls to balance the corpus |
| III | `1_hybrid_nn_tournament.py` | Neural and lexical tournament (13 expert models) |
| IV | `3_hybrid_boosting_tournament.py` | Boosting tournament (12 Optuna-tuned configurations); `_gpu` variant offloads CatBoost/XGBoost to CUDA |
| V | `4_Rigorous_Model_Qualification.py` | Stability filtering (variance guillotine), metric validation, Pareto frontier, efficiency ranking |
| VI | `5_Committee_Optimization_and_Performance_Curve.py` | Size-directed weighted committee search ($K = 2 \ldots 14$), $k$-fold validated under $PM_{2N}$ |
| VII | `5_Committee_Optimization_and_Performance_Curve.py` | Committee performance curve over the per-size reports; minimal robust committee selection |
| VIII | `6_Error_Analysis_Bias_K8.py` | Forensic near-miss / far-miss diagnosis of the locked committee |
| IX | `7_find_values_p_b_tau.py` | Pareto-guided combinatorial calibration of $(P, B, \tau)$ and final committee persistence |

#### 1. Phase I: Ground Truth and Knowledge-Base Construction

`datos.py` produces no disk artifacts; it exposes four dictionaries consumed by every other script: the 356 control texts (`raw_descripcion_c2m2`), the regex-generated obfuscated corpus (`descripcion_c2m2_ofuscada_temp`, Section A), the expanded definitions of the 13 AIM domains (`base_dominios_ampliados`), and the expert mapping $L(c)$ (`c2m2_ground_truth`).

#### 2. Phase II: Data Augmentation (Back-Translation)

Executed before Phase IV, which imports its output. Controls belonging to domains with fewer than 30 Ground Truth labels (`UMBRAL_MINORIAS = 30`) are paraphrased through a back-translation cycle (English → Spanish → English, Google Translate JSON endpoint via `requests`, rate-limited to 2 requests/second with per-request timeouts and exponential backoff), preserving semantics while varying the lexical surface. The output is the module `outputs/data/datos_sinteticos_backtranslation.py`, encapsulating the synthetic corpus as an importable dictionary.

#### 3. Phase III: Neural and Lexical Tournament (Model Family A)

`1_hybrid_nn_tournament.py` runs five extended-context embedding models (Snowflake Arctic M/L, Nomic v1/v1.5, GTE-ModernBERT-base) and eight lexical scorers (TF-IDF word and character level, BM25, bag-of-words cosine, Jaccard, Dice, Overlap, LSA/SVD), scoring every control against the 13 AIM definitions. Every model runs under $k$-fold cross-validation ($k=5$, seed 42) on both corpus variants (original and obfuscated), emitting a sorted score vector of size 13 per control per run. Three metrics are computed: LRAP, Ranking Loss, and the proposed $PM_{2N}$ — for a control with $|L(c)| = N$, a *Perfect Match* is recorded when all true domains fall within the top-$2N$ ranks, aggregated over controls and folds. Outputs: `outputs/metrics/13_Models_Metrics_Summary.csv`, two HTML audit reports (per-control rankings with the 2N window) in `outputs/audits/`, and a three-metric comparison chart in `outputs/figures/`.

#### 4. Phase IV: Boosting Tournament (Model Family B)

`3_hybrid_boosting_tournament.py` trains six algorithms — CatBoost, XGBoost, LightGBM, ExtraTrees, HistGradientBoosting, NGBoost — each in a *pure* and a *+backtranslation* configuration (TabNet is present in source but unregistered). Features are TF-IDF over unigrams, bigrams and trigrams, capped at 25,000 per fold; multi-token n-grams are retained because compositional concepts (e.g., *cyber risk*) outrank isolated terms in discriminative value. Each configuration is tuned per fold by an Optuna study minimizing Hamming Loss, with a trial budget scaled as $10 \times$ the number of searched hyperparameters (20–40 trials), and the best per-fold parameters are persisted. Outputs mirror Phase III exactly (`outputs/metrics/12_Boosting_Metrics_Summary.csv`, two HTML audits in `outputs/audits/`, one chart in `outputs/figures/`), enabling a family-level comparison in Phase V. An equivalent variant, `3_hybrid_boosting_tournament_gpu.py`, offloads CatBoost and XGBoost to the CUDA backend (LightGBM, ExtraTrees, HistGradientBoosting and NGBoost remain on CPU, as they lack native GPU support) and adds per-label early stopping for HistGradientBoosting; it emits the same artifacts.

#### 5. Phase V: Metric Validation and Candidate Selection

`4_Rigorous_Model_Qualification.py` unifies both metric summaries — reading the per-item inference times directly from the obfuscated HTML audits, with a parser fallback that rebuilds the boosting table from its HTML should the CSV be missing, so every figure derives from a single consistent artifact — and first applies a stability gate, the *variance guillotine*: a boosting survivor is admitted only if the per-fold Optuna hyperparameters stay within coefficient-of-variation thresholds of 35% for tree depth, 40% for the number of estimators, and 25% for the learning rate (deterministic neural and lexical models are admitted automatically). It then produces three charts: (i) Spearman-correlation plots validating $PM_{2N}$ against LRAP and Ranking Loss, computed over *all* evaluated models; (ii) the Pareto frontier of accuracy versus latency (logarithmic time axis, Pareto-dominance in both directions), restricted to the stable models; and (iii) a normalized efficiency ranking ($0.7 \cdot \text{accuracy} + 0.3 \cdot \text{time}$, cutoff at 50). The frontier and ranking jointly determine ensemble admissibility, and the approved contestants enter the next phase with the parameters that minimized the loss in their best fold. Outputs: `outputs/figures/Validation_Metrics_Horizontal.png`, `Pareto_Frontier.png`, `Efficiency_Ranking.png`.

#### 6. Phase VI: Weighted Committee Search by Size

`5_Committee_Optimization_and_Performance_Curve.py` (with `EJECUTAR_OPTIMIZACION = True`) replaces a brute-force enumeration with a size-directed stochastic search: for every committee size $K = 2, \ldots, 14$ over the Phase V survivors (nine neural/lexical experts plus the five boosting contestants that passed the guillotine, forming the 14-expert registry `MODELS_PHASE_3_ALL`), an Optuna TPE study (seed 42, `n_jobs = 3`) proposes continuous importance weights $w_i \in [0, 1]$ for every expert, retains exactly the top-$K$ by weight (with an egalitarian all-equal trial enqueued at iteration 0), renormalizes the surviving weights, and evaluates the linearly fused score matrix under $k$-fold cross-validated $PM_{2N}$. The trial budget scales as $1500 \times K$ — the dimensional weight space grows with the committee size, and the scaling factor bounds the search to prevent over-fitting the fold noise. For each distinct committee the tracker records its best mean accuracy together with its per-fold maximum and minimum, the winning weight configuration, and its total inference time. Output: one sortable, color-coded HTML report per size, `outputs/audits/Committee_Mixed_Size_K.html` for $K = 2, \ldots, 14$.

#### 7. Phase VII: Committee Performance Curve and Minimal Committee Selection

The second half of the same script (with `EJECUTAR_OPTIMIZACION = False`) parses all per-size HTML reports, extracts the top-three candidate configurations for each $K$, and renders the committee performance curve (`outputs/figures/Committee_Performance_Curve.png`, 800 DPI): each candidate is drawn as a fold-variance band (minimum to maximum across folds) with its mean-accuracy marker and an explicit $\Delta$ annotation; a path connects the absolute maxima across sizes; horizontal lines equate accuracies attained by more than one committee size; and a box ranks the seven best peaks with their accuracy gaps. Among equally accurate committees the *robust path* — the candidate with the minimal fold variance — is preferred, justifying rather than assuming the selection of the minimal committee that maximizes accuracy: $K = 6$ (two embedding models, four boosting survivors).

#### 8. Phase VIII: Forensic Error Diagnosis (Near-Miss / Far-Miss)

`6_Error_Analysis_Bias_K8.py` re-instantiates the Phase VII committee — the six experts of `MODELS_PHASE_4_FINAL_COMMITTEE` fused through `np.tensordot` with the normalized weights of `FINAL_COMMITTEE_WEIGHTS` — recomputes its base prediction matrix from the obfuscated corpus (embedding models, lexical scorers and per-fold TF-IDF 25k boosting under the same seeds), and decomposes every failed control: *false positives* (intruder domains inside the $2N$ window, listed with their rank) and *false negatives* (true domains expelled beyond the window), the latter classified as a **near miss** when the true domain lands in the upper half of the remaining rank positions (up to `window + ⌊(13 − 2N)/2⌋`) or a **far miss** when it sinks to the bottom of the ranking. The report `outputs/audits/Error_Analysis_Bias_K6.html` aggregates the systemic intruders and expelled domains with their severity split, documents the full committee configuration with weights, and reports the mean, maximum and minimum fold accuracy. This diagnosis defines the tactical dictionary of Phase IX.

#### 9. Phase IX: Controlled Fitting and Final Committee Persistence

`7_find_values_p_b_tau.py` applies the asymmetric, controlled fitting diagnosed in Phase VIII. Under a Pareto (80/20) rule it identifies the smallest sets of domains that accumulate 80% of all false positives (tactical *penalty* candidates) and of all false negatives (strategic *boost* candidates); for every mutually exclusive combination of $(n_{\text{pen}}, m_{\text{boost}})$ it calibrates three coefficients with Optuna (1,500 trials per combination, `n_jobs = 4`): a penalty $P \in [0, 0.3]$ subtracted from the penalized domains, and a boost $B \in [0, 0.3]$ added to the boosted domains whose calibrated score falls below the threshold $\tau \in [0, 0.5]$, maximizing the fold-averaged $PM_{2N}$. Its output, `outputs/metrics/Combinatorial_Sensitivity_Tactics.xlsx`, ranks every tested strategy with its optimal $(P, B, \tau)$ and domain sets. The winning configuration — final committee members, weights, and penalized/boosted domains with their coefficients — is persisted in `configuration.py` (`MODELS_PHASE_4_FINAL_COMMITTEE`, `FINAL_COMMITTEE_WEIGHTS`, `random_state = 42`), constituting the definitive calibrated ensemble: re-evaluated by Phases VIII–IX under $PM_{2N}$, it yields the minimal adjusted committee that maximizes accuracy under the proposed metric.
