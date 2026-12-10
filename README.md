# Credit-risk PD governance stack

A project for credit default probability (PD) modelling and model-risk governance. It combines a Weight of Evidence (WoE) scorecard and LightGBM challenger with experiment tracking, champion/challenger promotion controls, validation gates, reason codes, drift monitoring, a FastAPI scoring interface, and an Airflow monitoring DAG.

> **Reproduction status (important):** This repository currently contains the recovered project source. It is not yet a verified live deployment. The original Amex training dataset is not included. The local environment used for initial inspection did not have MLflow, Polars, or a Parquet engine installed, so the full training/demo pipeline and full test suite have not been executed successfully here. See [reproduction and deployment status](docs/reproduction-and-deployment-status.md).

## Architecture

```text
raw statements -> customer-level features -> WoE scorecard / LightGBM
                                          -> MLflow experiment tracking
                                          -> champion/challenger registry
                                          -> validation gate
                                          -> scoring API (FastAPI)
                                          -> daily monitoring (Airflow)
```

## Repository map

| Area | Files |
|---|---|
| Data and configuration | `crgov/data.py`, `crgov/config.py`, `configs/` |
| Training | `crgov/train_scorecard.py`, `crgov/train_lgbm.py`, `crgov/train_common.py` |
| Metrics and validation | `crgov/metrics.py`, `crgov/validate.py`, `tests/test_gate.py`, `tests/test_metrics.py` |
| Registry | `crgov/registry.py` |
| Explainability | `crgov/explain.py`, `crgov/scorecard.py`, `configs/reason_text.yaml` |
| Monitoring and governance | `crgov/monitor.py`, `crgov/pipeline.py`, `crgov/governance.py`, `dags/daily_monitoring.py` |
| Serving | `crgov/serve.py`, `Dockerfile`, `docker-compose.yml` |
| Synthetic demo helpers | `scripts/make_synthetic_data.py`, `scripts/simulate_batches.py`, `scripts/run_demo.sh` |

## Quick start

Use Python in a clean virtual environment. Install the declared dependencies:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start an MLflow tracking server in one terminal (the precise artifact-store configuration may need adjustment for your MLflow version):

```bash
mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root mlflow-artifacts:/ --artifacts-destination ./mlartifacts --serve-artifacts --host 127.0.0.1 --port 5000
```

In another terminal, follow the demo sequence in `scripts/run_demo.sh`. The original README describes a synthetic-data demonstration; verify the script and generated artifacts in your environment before relying on it. Run tests with:

```bash
pytest -q
```

The FastAPI module is `crgov.serve:app`. For a local API process:

```bash
uvicorn crgov.serve:app --host 127.0.0.1 --port 8000
```

This command starts the API only after dependencies and the model/registry state it expects are available. It is not a hosted public deployment.

## Real Amex data

The project is structured to use the Kaggle American Express Default Prediction data. The raw data is **not included** in this repository. Obtain it through the dataset's authorized distribution, place the relevant files under `data/raw/`, and update `configs/config.yaml` as needed. Review the data terms before use. The original project notes that the statement-level training file is large and recommends Parquet/Polars for efficient processing.

Do not interpret synthetic-demo metrics as evidence of real-world credit risk performance.

## Model-risk and actuarial interpretation

The project is organised around PD modelling and governance controls. A production credit-risk deployment would additionally require institution-specific target definitions, observation/performance windows, representative out-of-time validation, calibration assessment, population stability analysis, fairness/legal review, documented override policy, operational monitoring, and approval by the relevant model-risk governance function. This repository alone does not establish regulatory compliance or validate a production credit decision system.

## Known limitations

- The Amex dataset is not bundled; real-data performance is not reported here.
- Airflow and Docker Compose are documented in the source project but were not validated in the initial environment.
- Serving accepts already-aggregated customer features; it does not implement an online feature store or raw statement ingestion.
- The source README notes that monitoring back-tests assume labels accompany a batch, whereas real labels may arrive later.
- Fairness testing is constrained by the anonymised dataset and the absence of suitable protected-group information.
- Exact compatibility with dependency versions and current MLflow/Airflow releases must be verified before deployment.

## License

See [LICENSE](LICENSE) for the original project's licensing information.
