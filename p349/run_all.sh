#!/bin/sh
# Reproduce everything (about 2.5 CPU-minutes).
# PY must have sympy and mpmath, e.g. PY=/path/to/venv/bin/python ./run_all.sh
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
echo "== Fact C, rigorous (exact rationals)"; $PY fact_c_rigorous.py
echo "== Fact C, numerical cross-check";      $PY fact_c_numeric.py
echo "== Certificate: alpha in [21/20, 1529/1000], t <= 3"
$PY certify.py --alpha-lo 21/20 --alpha-hi 1529/1000 --t-bound 3 --boxes 958 --out data/strip_1.05_1.529_T3.json
echo "== Independent re-proof";               $PY verify.py data/strip_1.05_1.529_T3.json
echo "== Negative controls";                  $PY verify.py --self-test
echo "== Fact B (exact)";                     $PY even_witness.py
