#!/bin/sh
# Reproduce the checks for Erdos #838: f(15) = 1167 and 1488 <= f(16) <= 1522.
#   ./check.sh          quick checks (a few minutes, standard-library Python only)
#   FULL=1 ./check.sh   also reruns the searches: the published budget-580 search with both
#                       versions of the chain program, and the decisive budget-594 search
#                       (about 4 CPU hours and up to 2 GB of RAM; see README)
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
CXX=${CXX:-c++}
mkdir -p build
$CXX -O3 -std=c++17 -o build/chain838 src/chain838.cpp -lpthread
$CXX -O3 -std=c++17 -o build/chain838_v1 src/chain838_v1.cpp -lpthread
$CXX -O3 -std=c++17 -o build/second838 src/second838.cpp
$CXX -O3 -std=c++17 -o build/anneal838 src/anneal838.cpp

echo "== checksums"
shasum -a 256 -c SHA256SUMS

echo "== witnesses (brute force over all subsets, exact integers)"
$PY -I verify_witness.py --self-test
$PY -I verify_witness.py data/witness12.txt 487
$PY -I verify_witness.py data/witness15.txt 1167
$PY -I verify_witness.py data/witness16.txt 1522

echo "== certificate checker self-test (a good certificate passes, damaged ones fail)"
$PY -I verify_bfp.py --self-test

echo "== abstract order types on 4..9 points, both programs (expect 2 3 16 135 3315 158830)"
build/chain838 9 -1 4 2 - | grep -E "^level"
build/second838 count 9

echo "== self-tests of the search: known exact values f(10), f(11) and f(12)"
$PY -I selftest_known.py build/chain838

echo "== the 202 survivors of the budget-594 search: totals, realizations, certificates"
$PY -I check_survivors.py

echo "== f(16) >= 1488 from f(15) >= 1167 by deletion averaging (exact arithmetic)"
$PY -I averaging16.py

if [ "${FULL:-0}" = "1" ]; then
  echo "== published 15-point search, budget 580 (expect 1 1 5 26 228 2675 27086 190939 491451 165618 192 0)"
  build/chain838 15 580 8 2 - | grep -E "^level"
  build/chain838_v1 15 580 8 2 - | grep -E "^level"
  echo "== decisive search, budget 594 (expect 202 survivors, min full total 1167)"
  mkdir -p build/lv594
  build/chain838 15 594 8 2 build/lv594/L > build/lv594/run.log || { echo "search failed"; exit 1; }
  grep -E "^level|^surv|^smallest" build/lv594/run.log
  if ! cmp build/lv594/L_m15.bin data/survivors15_B594.bin; then echo "level-15 file DIFFERS"; exit 1; fi
  echo "level-15 file identical to data/survivors15_B594.bin"
fi
echo "ALL CHECKS PASSED"
