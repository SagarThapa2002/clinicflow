#!/usr/bin/env bash
# Run Clinicflow test

set -euo pipefail

cd "$(dirname "$0")"
source .venv/bin/activate

echo "== Tests (mypy) =="
mypy src 

echo "== Tests (pytest) =="
pytest -q

echo "All test passed."
