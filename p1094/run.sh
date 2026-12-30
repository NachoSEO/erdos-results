#!/bin/sh
# Build, run the quick self-tests, and (with "full") the two 10^10 runs.
#   sh run.sh          build + self-tests (about 1-2 minutes)
#   sh run.sh full     also the two full runs to 10^10 (about 12 + 35 minutes, one core each)
set -e
cd "$(dirname "$0")"
CC=${CC:-cc}
mkdir -p bin out
$CC -O3 -o bin/census src/census.c
$CC -O3 -o bin/verify src/verify.c
$CC -O3 -o bin/brute  src/brute.c
$CC -O3 -DMUTANT_A -o bin/census_mutA src/census.c
$CC -O3 -DMUTANT_B -o bin/census_mutB src/census.c

fp() { grep '^total\|^exceptions' "$1"; }

echo "== 1. three programs agree on small ranges (brute is lemma-free)"
for N in 3000 100000 1000000; do
  bin/brute  $N > out/brute_$N.txt
  bin/census $N > out/census_$N.txt
  bin/verify $N > out/verify_$N.txt
  if [ "$(fp out/brute_$N.txt)" = "$(fp out/census_$N.txt)" ] && [ "$(fp out/census_$N.txt)" = "$(fp out/verify_$N.txt)" ]; then
    echo "   N=$N: identical fingerprints and exceptions"
  else
    echo "   N=$N: MISMATCH"; exit 1
  fi
  python3 -I check.py out/census_$N.txt out/verify_$N.txt > out/check_$N.txt || { echo "   check.py failed at N=$N"; exit 1; }
done

echo "== 2. negative controls: census with a wrong Lemma A / Lemma B residue must disagree with brute"
for M in mutA mutB; do
  bin/census_$M 3000 > out/census_${M}_3000.txt
  if [ "$(fp out/brute_3000.txt)" = "$(fp out/census_${M}_3000.txt)" ]; then
    echo "   $M: NOT detected"; exit 1
  else
    echo "   $M: detected ($(grep '^exceptions' out/census_${M}_3000.txt), brute has 14)"
  fi
done

echo "== 3. check.py self-test (mutated outputs are rejected)"
python3 -I check.py --self-test | tail -1

echo "== 4. shipped 10^10 outputs"
python3 -I check.py data/census_1e10.txt data/verify_1e10.txt | tail -4

if [ "$1" = "full" ]; then
  echo "== 5. full runs to 10^10"
  time bin/census 10000000000 > out/census_1e10.txt
  time bin/verify 10000000000 > out/verify_1e10.txt
  cmp out/census_1e10.txt data/census_1e10.txt && echo "   census output identical to data/census_1e10.txt"
  cmp out/verify_1e10.txt data/verify_1e10.txt && echo "   verify output identical to data/verify_1e10.txt"
  python3 -I check.py out/census_1e10.txt out/verify_1e10.txt | tail -1
fi
echo "ALL DONE"
