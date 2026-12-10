# Reproduction and deployment status

## Scope

This note records the first recovery/inspection pass for the uploaded `Credit-Defualt-Risk-Model-main.zip` project. It distinguishes static checks from runtime checks. It is not a claim that the project has been fully reproduced or deployed.

## Stage 1 — Recover original project

Recovered the project source tree, including:
- 15 application modules under `crgov/`
- configuration files under `configs/`
- four test modules under `tests/`
- synthetic-data and batch simulation helpers under `scripts/`
- an Airflow DAG under `dags/`
- `Dockerfile`, `docker-compose.yml`, and `requirements.txt`

The original archive's project source has been carried forward. Python bytecode caches and pytest cache files are excluded. No customer-level or Amex source data is committed.

## Stage 2 — Run original code

### Completed
- Parsed all 24 Python source files with Python's AST parser: **0 syntax errors**.

### Blocked / not completed
- The full pytest suite could not be collected in the initial environment because `mlflow` was not installed (`ModuleNotFoundError: mlflow`).
- `polars` and a Parquet engine (`pyarrow`) were also absent. Those dependencies are required by the data-processing path.
- The Amex training data is not present in the supplied archive.
- Dependency installation was not completed in the initial environment; therefore synthetic-data generation, model training, MLflow tracking/registry operations, and API scoring have not been demonstrated end-to-end here.

These are environment/data blockers, not evidence that the source logic is correct or incorrect.

## Stage 3 — Workflow reverse-engineering (initial)

The documented workflow is:
1. Build customer-level features from statement data.
2. Train a WoE scorecard and a LightGBM model.
3. Log runs and artifacts to MLflow.
4. Register candidate/challenger model versions.
5. Apply validation gates before champion promotion.
6. Produce explanations/reason codes.
7. Score through FastAPI.
8. Monitor batches for drift and back-test performance through an Airflow DAG, with governance reporting.

The source README states that serving expects already-aggregated customer features. The monitoring back-test expects labels to be present with the batch, although production labels often arrive later. The source README also marks Docker Compose and live Airflow execution as untested.

## Stage 4 — Rebuild

**Not yet completed.** No replacement model, recalibrated PD model, independent benchmark, or improved production implementation is claimed in this repository at this stage.

For a meaningful credit-risk/actuarial extension, the next analysis should establish the target and observation/performance windows, assess sampling and customer leakage, use time-based out-of-time validation where the data supports it, assess discrimination and calibration (including calibration-in-the-large and calibration slope), review stability and subgroup performance, and document the decision threshold / cost assumptions. The dataset and applicable institutional policy determine which analyses are possible.

## Stage 5 — Publication and deployment

- This public GitHub repository is the publication target for the recovered source and documentation.
- **GitHub publication is not application hosting.** No running public API, container service, MLflow server, or Airflow scheduler is claimed.
- A deployment should follow only after dependencies, tests, synthetic smoke test, real-data controls, API health/scoring checks, model artefact persistence, secrets handling, and operational monitoring are verified.
- Never place raw Amex/customer data, credentials, MLflow databases, model artifacts, or audit logs in source control.

## Reproduction checklist

- [ ] Install dependencies using a supported Python version and a pinned/locked dependency set.
- [ ] Run `pytest -q` and record the complete output.
- [ ] Run synthetic data generation and confirm Parquet outputs.
- [ ] Run scorecard and LightGBM training; verify MLflow runs and registered versions.
- [ ] Run validation gate tests against candidate models.
- [ ] Start FastAPI and exercise a valid `/score` request and failure cases.
- [ ] Run Docker build/Compose smoke tests.
- [ ] Run the DAG in a real Airflow environment.
- [ ] Reproduce on an authorized real dataset with a time-aware validation design.
- [ ] Review model governance, privacy, fairness, security, and deployment approvals.

## Initial static-check record

| Check | Result |
|---|---|
| Python syntax parse | Passed: 24 files, 0 syntax errors |
| Full pytest suite | Blocked at collection: missing `mlflow` |
| Polars / PyArrow availability | Missing in initial environment |
| Full synthetic workflow | Not executed |
| Real Amex training | Not possible: data absent |
| Docker Compose | Not tested |
| Live Airflow DAG | Not tested |
| Hosted deployment | Not performed |
