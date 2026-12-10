# Credit Default Risk Governance Platform

### Credit risk modelling, probability of default (PD) estimation, independent validation, and model risk governance

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Domain](https://img.shields.io/badge/Domain-Credit%20Risk-1f6feb)
![Modelling](https://img.shields.io/badge/Modelling-Scorecard%20%7C%20Gradient%20Boosting-238636)
![Governance](https://img.shields.io/badge/Governance-Champion--Challenger-8957e5)
![Status](https://img.shields.io/badge/Project-Under%20Active%20Development-orange)

---

## Executive overview

**Credit Default Risk Governance** is a credit risk modelling and model governance project focused on the end-to-end lifecycle of Probability of Default (PD) models.

The project brings together established statistical credit scoring techniques and machine learning challengers with the validation and governance disciplines needed to assess whether a model is reliable, interpretable, stable, and suitable for a defined credit-risk use case.

The central premise is simple:

> A credit risk model is not defined by predictive performance alone. Its probabilities must be meaningful, its behaviour must be understood, its limitations must be documented, and its use must be governed.

The intended platform covers data quality, feature engineering, model development, PD calibration, independent validation, explainability, champion–challenger assessment, model monitoring, and controlled model serving.

It is designed as a technical demonstration and research-oriented implementation of credit risk model lifecycle management—not as a certified regulatory model or a ready-made lending decision system.

## What this project is designed to address

Credit risk teams need to answer more than whether a model can rank borrowers by risk. They need evidence that:

- Predicted default probabilities are appropriately calibrated for their intended use.
- Performance holds up on genuinely out-of-time data.
- Model behaviour is understandable at both portfolio and individual-observation level.
- Population and model performance changes can be detected and investigated.
- Challenger models are compared against an incumbent using documented criteria.
- Model versions, validation findings, limitations, and approval decisions are traceable.

This repository is organised around those requirements.

## Platform architecture

The target architecture connects the modelling lifecycle to independent validation and governance controls.

```text
       CREDIT DATA / CUSTOMER FEATURES
                    |
                    v
           DATA QUALITY CONTROLS
                    |
                    v
            FEATURE ENGINEERING
                    |
                    v
             MODEL DEVELOPMENT
             /      |       \
            v       v        v
       Logistic    WoE    Gradient
      Regression Scorecard Boosting
             \      |       /
                    v
              PD CALIBRATION
                    |
                    v
          INDEPENDENT VALIDATION
                    |
                    v
         CHAMPION–CHALLENGER REVIEW
                    |
                    v
          GOVERNANCE / APPROVAL
                    |
                    v
             MODEL REGISTRY
                    |
             +------+------+
             |             |
             v             v
         PD SCORING     MONITORING
             |             |
             +------+------+
                    |
                    v
          RISK & GOVERNANCE REPORTING
```

The diagram describes the intended end-state architecture. Individual components are being implemented and verified progressively; see [Reproduction and deployment status](docs/reproduction-and-deployment-status.md).

## Modelling framework

### 1. Interpretable statistical baseline

**Logistic regression** provides a transparent statistical benchmark for binary default prediction. It supports coefficient interpretation, odds-ratio analysis, and probability estimation.

### 2. Weight of Evidence scorecard

A **WoE-based scorecard** provides a traditional credit scoring approach with explicit, reviewable variable transformations and score contributions.

The intended workflow includes:

- Continuous and categorical variable binning.
- Weight of Evidence (WoE) transformation.
- Information Value (IV) analysis.
- Binning and monotonicity diagnostics.
- Logistic scorecard estimation.
- Score contribution and adverse reason-code analysis.

### 3. Machine learning challengers

**LightGBM** is the initial gradient-boosting challenger described by the project design. **XGBoost** is a potential additional benchmark in the planned model comparison framework.

Tree-based models can capture nonlinearities and interactions that a conventional scorecard may not represent. Their additional complexity makes calibration, explanation, stability analysis, and independent validation especially important.

**Model selection principle:** a challenger should not replace an incumbent solely because it produces a higher AUC. Discrimination, calibration, temporal generalisation, stability, explainability, operational constraints, and governance findings all matter.

## Probability of Default calibration

Discrimination and calibration answer different questions.

- **Discrimination:** does the model rank higher-risk borrowers above lower-risk borrowers?
- **Calibration:** do borrowers assigned a given PD default at approximately the predicted frequency over the defined outcome horizon?

The intended calibration toolkit includes:

- Platt scaling.
- Isotonic regression.
- Logistic recalibration.

Calibration diagnostics include:

| Diagnostic | What it assesses |
|---|---|
| Brier score | Mean squared probability error |
| Log loss | Quality of probabilistic predictions |
| Calibration-in-the-large | Systematic over- or underprediction |
| Calibration slope | Whether predictions are too extreme or too moderate |
| Observed-to-Expected (O/E) | Realised defaults relative to predicted defaults |
| Reliability curve | Predicted versus observed default frequency |

Calibration must be evaluated on data that is separate from model fitting, with the final out-of-time test set protected from calibration and model-selection leakage.

A PD estimate is meaningful only relative to a clearly defined default event, observation date, prediction horizon, and population.

## Independent model validation

The validation framework is intended to assess multiple dimensions of model risk rather than relying on a single headline metric.

### Discriminatory power

- ROC-AUC.
- Gini coefficient.
- Kolmogorov–Smirnov (KS) statistic.
- Precision–Recall AUC.
- Lift and risk-decile analysis.

### Calibration

- Brier score and log loss.
- Calibration slope and calibration-in-the-large.
- Observed-to-Expected default ratio.
- Reliability curves and segment-level calibration.

### Temporal generalisation and stability

- Out-of-time validation.
- Population Stability Index (PSI).
- Characteristic Stability Index (CSI).
- Feature distribution and missingness analysis.
- Vintage and cohort analysis.

### Robustness and segmentation

- Performance by relevant customer segments.
- Sensitivity to data quality and missing values.
- Feature perturbation and stability checks.
- Generalisation-gap assessment.
- Fairness diagnostics where appropriate data, permissions, and legal basis exist.

Validation thresholds should be defined for the model's purpose, portfolio, data, and risk appetite. There is no universally appropriate threshold for every institution or use case.

## Champion–challenger governance

The project uses a champion–challenger operating concept:

- **Champion:** the incumbent model approved for a specific use.
- **Challenger:** an alternative model assessed against the incumbent.
- **Validation:** documented evidence on performance, calibration, stability, limitations, and suitability.
- **Approval:** an explicit governance decision before a model is used in a controlled production setting.

The intended governance workflow distinguishes technical validation from business ownership, independent model risk review, and production deployment approval.

Automated gates can flag failures and prevent progression through a workflow. They do not replace accountable human approval.

## Explainability and reason codes

Interpretability is treated as a model-risk control, not merely a visualisation feature.

The intended explanation methods include:

| Method | Intended use |
|---|---|
| Logistic coefficients | Direction and magnitude of fitted relationships |
| WoE score contributions | Transparent scorecard-level drivers |
| SHAP | Local and global explanations for tree-based models |
| Feature importance | Model-level diagnostic, interpreted with care |
| Reason codes | Human-readable adverse risk factors |

Explanations should be checked for consistency with the underlying model and should not be presented as causal effects. Reason-code generation must reflect the actual scoring methodology and the applicable decisioning requirements.

## Portfolio and model monitoring

The monitoring design covers data drift, predictive performance, and portfolio risk.

**Data and population monitoring**
- Population Stability Index (PSI).
- Characteristic Stability Index (CSI).
- Missing-value and out-of-range rates.
- Feature distribution changes.

**Predictive performance monitoring**
- Rolling ROC-AUC and KS.
- Brier score and calibration trends.
- Observed-to-Expected default ratios.
- Performance by segment and vintage.

**Portfolio monitoring**
- Average predicted PD.
- Realised default rates.
- High-risk population share.
- Risk migration and concentration.
- Segment-level risk trends.

Credit outcomes are not always observed immediately. Monitoring therefore needs to account for label maturity and the delay between a prediction and the availability of the corresponding default outcome.

Monitoring alerts should trigger investigation and documented review—not automatic model replacement.

## Technology direction

The project design uses a Python-based stack.

| Technology | Intended role |
|---|---|
| Python | Core implementation |
| Pandas / NumPy | Data manipulation and numerical computing |
| scikit-learn | Statistical modelling and validation utilities |
| LightGBM | Gradient-boosting challenger |
| MLflow | Experiment tracking and model lifecycle metadata |
| SHAP | Model explanation |
| FastAPI | Model scoring interface |
| Apache Airflow | Scheduled workflow orchestration |
| Streamlit / Plotly | Interactive analytical dashboard |
| Docker | Reproducible packaging |
| GitHub Actions | Continuous integration |

The presence of a technology in this target stack does not imply that every integration is currently implemented or deployment-tested.

## Repository structure

The current repository contains configuration, core package scaffolding, a pipeline entry point, a demo script, tests, and project documentation. The broader architecture below is the intended direction for the upgrade, not a claim that every listed module already exists.

```text
credit-default-risk-governance/
├── configs/
│   ├── config.yaml
│   └── reason_text.yaml
├── crgov/
│   ├── config.py
│   └── pipeline.py
├── data/
│   ├── incoming/
│   ├── processed/
│   └── raw/
├── docs/
│   └── reproduction-and-deployment-status.md
├── reports/
├── scripts/
│   └── run_demo.sh
├── tests/
│   ├── conftest.py
│   └── test_gate.py
├── Dockerfile
├── requirements.txt
└── README.md
```

As implementation progresses, the package is intended to be organised into dedicated modules for data validation, feature engineering, modelling, calibration, validation, governance, explainability, monitoring, and model serving.

## Data and reproducibility

The project is designed with the American Express Default Prediction dataset in mind. The original dataset is **not included** in this repository and must be obtained separately from its authorised source, subject to the applicable terms.

The project also intends to provide a synthetic-data workflow for reproducible pipeline and integration testing.

Synthetic data is useful for testing software behaviour. It is not evidence of real-world credit-risk performance, and synthetic metrics must not be presented as empirical model results.

No real-data performance claim is made in this README.

## Current implementation status

This repository is undergoing a structured recovery and upgrade. The checked-in source on the current baseline is not yet a complete, end-to-end implementation of every capability described in the target architecture.

In particular:

- Several modules referenced by the original project documentation are not present in the current repository tree.
- The complete training, validation, monitoring, and serving workflow has not yet been verified end to end.
- The Amex dataset is not bundled with the repository.
- Docker, orchestration, and model-tracking integrations require implementation and environment-level verification.
- No production deployment or regulatory approval is claimed.

The first engineering priority is to restore a reproducible foundation: recover or rebuild missing modules, make the synthetic demo executable, establish meaningful automated tests, and verify the pipeline from a clean environment.

See [Reproduction and deployment status](docs/reproduction-and-deployment-status.md) for the project-specific verification notes.

## Development roadmap

| Phase | Priority | Deliverable |
|---|---|---|
| 0. Foundation | Critical | Recover missing code, reproducible setup, synthetic data, CI and tests |
| 1. Modelling | High | Logistic baseline, WoE scorecard, boosting challenger and leakage-safe validation |
| 2. PD calibration | High | Calibration methods, diagnostics and out-of-time assessment |
| 3. Governance | High | Model documentation, validation records, approval workflow and audit trail |
| 4. Monitoring | Medium | Drift, performance, portfolio and label-maturity monitoring |
| 5. Delivery | Medium | Scoring API, dashboard, containerisation and scheduled workflows |

## Model risk and regulatory context

The design draws on concepts from established risk and model governance frameworks, including:

- Federal Reserve **SR 11-7**, Model Risk Management.
- The **Basel Framework** for credit risk.
- **IFRS 9** expected credit loss principles.
- EBA guidance on PD and LGD estimation.
- **BCBS 239**, risk data aggregation and reporting.
- The **NIST AI Risk Management Framework**.

These frameworks are reference points for design and discussion. This repository does not claim regulatory compliance, validation by a regulated institution, or certification.

It is also important to distinguish a generic default prediction model from a regulatory capital PD model and an IFRS 9 lifetime expected-credit-loss framework. Their target definitions, horizons, calibration requirements, and intended uses are not interchangeable.

## Getting started

Clone the repository:

```bash
git clone https://github.com/abhhimanyu29/credit-default-risk-governance.git
cd credit-default-risk-governance
```

Create and activate a virtual environment:

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Install the declared dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the test suite:

```bash
pytest -q
```

**Important:** because the repository is currently being recovered and upgraded, these commands establish the intended setup workflow; they do not imply that the full demo or end-to-end pipeline is already passing. Consult the reproduction status document and current test results before relying on any workflow.

## Project principles

1. **Statistical discipline:** use appropriate methodology, diagnostics, and validation evidence.
2. **Leakage prevention:** preserve temporal separation and protect holdout data.
3. **Probability integrity:** assess calibration independently of ranking performance.
4. **Interpretability:** document model behaviour, limitations, and explanations.
5. **Independent challenge:** separate model development from validation and approval.
6. **Traceability:** maintain reproducible artefacts, versions, decisions, and monitoring evidence.

## Author

**Abhhhimanyu**

GitHub: [@abhhimanyu29](https://github.com/abhhimanyu29)

Repository: [credit-default-risk-governance](https://github.com/abhhimanyu29/credit-default-risk-governance)

---

*Building interpretable, statistically defensible, and governance-driven credit risk models.*
