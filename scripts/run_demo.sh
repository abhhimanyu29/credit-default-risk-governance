#!/usr/bin/env bash
set -euo pipefail
export PYTHONPATH="$PWD"
python scripts/make_synthetic_data.py --customers 8000
python -c "from crgov.data import build_features; build_features()"
python -m crgov.train_scorecard
python -m crgov.validate || true
python -m crgov.train_lgbm
python -m crgov.validate || true
python -m crgov.registry
python -m crgov.explain --n 3
python scripts/simulate_batches.py --days 6 --drift-from 4
python -m crgov.monitor --batch data/incoming/batch_2026-01-05.parquet
python -c "from crgov.governance import build_model_card; print(build_model_card())"
echo "Now: uvicorn crgov.serve:app --port 8000"
