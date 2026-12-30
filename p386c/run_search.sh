#!/bin/sh
# Main pipeline: constants, thin test, block search and exact check for 2 <= k <= K, N = 10^D.
# usage: sh run_search.sh [K=18] [D=200] [first_k=2]      (PYTHON, CC may be set in the environment)
set -e
K=${1:-18}; D=${2:-200}; K0=${3:-2}
PY=${PYTHON:-python3}; CC=${CC:-cc}
cd "$(dirname "$0")"
$CC -O2 -o src/blocks src/blocks.c -lm
$PY src/params.py "$K" data/params.json > /dev/null
$PY src/thin.py "$K" "$D" 12000000 "data/thin_D$D.json" > "data/thin_D$D.log"
for k in $(seq "$K0" "$K"); do
  A=$($PY -c "import json;print([r['A'] for r in json.load(open('data/thin_D$D.json')) if r['k']==$k][0])")
  ./src/blocks "$k" "$D" "$A" "data/surv_k${k}_D$D.txt"
done
$PY src/exact.py $(for k in $(seq "$K0" "$K"); do echo "data/surv_k${k}_D$D.txt"; done)
