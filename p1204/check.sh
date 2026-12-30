#!/bin/bash
# Fast check (seconds): both verifiers, the self-test, a planted fault for the C checker.
# With ./fetch_sources.sh run first, the prior table is also recomputed from the original sources.
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
extra=""
[ -f sources/uceda_results.txt ] && extra="--sources sources"
$PY -I verify1204.py $extra
$PY -I verify1204.py --self-test
cc -O2 -o verify2 verify2.c
./verify2 data/bounds_269_371.tsv data/prior_best.tsv
if ./verify2 --planted data/bounds_269_371.tsv data/prior_best.tsv > /dev/null; then
  echo "planted fault NOT rejected by verify2"; exit 1
else
  echo "verify2 planted fault rejected: OK"
fi
echo "CHECK PASSED"
