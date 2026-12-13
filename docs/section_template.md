# VI. Reproducibility and Implementation Protocol

The computational rigor and empirical validity of the findings presented in this work are fundamentally dependent on the transparency and verifiability of the methodology. To address this imperative for scientific replicability, we introduce this dedicated protocol. This section provides a comprehensive, step-by-step manual for the reconstruction of the entire pipeline, enabling any qualified researcher to independently validate the reported performance metrics and the structural integrity of the resulting ensemble.

The entire implementation framework, including the source code and the necessary environmental configuration, is publicly available on a dedicated GitHub repository ([Insert Repository Link Here]).

### A. Dataset Availability and Schema Definition

> Esta seccion depende de como se encuentran los datos con los que se realizo el experimento
> 

To ensure minimal computational overhead and facilitate immediate replication, we release a curated, anonymized, and labeled subset of the original SEC EDGAR Form 10-K corpus. This subset retains the necessary diversity in cybersecurity disclosure complexity while adhering to strict data privacy standards.

The input data is structured into a standardized, multi-modal schema, comprising the following fields:

- **ID**: Unique identifier for the filing instance.
- **Source_Text**: The raw, pre-cleaned text segment extracted from the Item 1C filing.
- **Cleaned_Text**: The text segment after the application of the L1 and L2 cleaning stages.
- **Ground_Truth_Labels**: The set of expert-assigned C2M2 practices and AIM domains (the target labels  $L(c)$).

### B. Computational Environment and Dependencies

The entire protocol is designed to execute within a standardized Python environment. The necessary dependencies are strictly defined to prevent version-related discrepancies.

- Primary Language: Python (Version X.Y.Z).
- Dependencies: All required libraries are cataloged in a `requirements.txt` file, specifying the exact version number for every package (e.g., `transformers==4.30`, `scikit-learn==1.2.2`, `optuna==3.x`).
- Hardware Requirements: Due to the deployment of extended-context language models and the iterative nature of Bayesian Optimization, the protocol requires substantial computational resources, ideally including a dedicated GPU (e.g., NVIDIA RTX series) and a minimum of 32 GB of RAM.

> ***Esta sección se tiene que modificar de acuerdo a las versiones de las librerias utilizadas en el proyecto.***
> 

### C. The Replication Protocol: A Phased Workflow

> Esta sección depende de como esten estructurados los scripts
> 

The reconstruction of the system is divided into four sequential and interdependent phases. Adherence to the prescribed order is critical for achieving the reported results.

#### 1. Phase I: Data Preprocessing and Feature Vectorization (The Input Layer)

The initial phase standardizes the raw text inputs into a multi-dimensional feature space.

- Procedure: Execute the `preprocess_data.py` module. This script performs the tokenization and cleaning stages (L1 and L2) and generates the necessary feature representations from the three orthogonal paradigms:
    - Semantic Embeddings: Utilize the specified extended-context model (e.g., Snowflake-Arctic-Embed) to generate the dense vector representations for the cleaned text.
    - Lexical Features: Apply the statistical models (TF-IDF, BM25) to capture term frequency and inverse document frequency.
    - Augmentation: Execute the backtranslation pipeline to generate the augmented training corpus, ensuring the resulting feature vectors are robust to paraphrasing.

#### 2. Phase II: Hyperparameter Optimization (The Tuning Mechanism)

The objective of this phase is to determine the optimal structural weights and hyperparameters for the heterogeneous committee, maximizing the PM2NPM2N criterion.

- Procedure: Execute the `bayesian_optimizer.py` module. This script initializes the Bayesian Optimization loop, defining the search space for the hyperparameters of the boosting algorithms (e.g., learning rate, depth, estimators).
- Validation: The optimization must be run with a minimum of *N* trials and validated using the cross-validation fold that minimizes the Hamming Loss, thereby identifying the minimal optimal hyperparameter configuration for each candidate model.

#### 3. Phase III: Ensemble Training and Pruning (The Core Model)

The optimized parameters are used to build the committee and prune suboptimal components.

- Procedure: Execute the `train_ensemble.py` module. This module trains the candidate algorithms (CatBoost, XGBoost, etc.) using the feature vectors from Phase I and the augmented data.
- Filtering: The script must implement the structural resilience criteria (variance analysis of $\Delta max_{depth}$  and $\Delta n_{estimators}$) to prune unstable models, resulting in the final, stable set of expert models.

#### 4. Phase IV: Calibration and Final Inference (The Output)

The final step fuses the diverse model outputs into a single, reliable prediction.

- Procedure: Execute the `calibrated_committee.py` module. This module applies the asymmetric, controlled fitting mechanism. It utilizes the positive weighting coefficient for robust models and applies the penalty coefficient to models exhibiting lexical dependency.
- Output: The primary output of this phase is the final, calibrated prediction vector for the entire corpus, which is then used to calculate the definitive $PM_{2N}$ score, accompanied by the LRAP and Ranking Loss metrics.