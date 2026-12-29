#!/bin/sh
# Rebuild and rerun everything behind f_3(16;7,5) = 36 (Erdos #1157, r = 3).
# Needs a C compiler, nauty (headers and libnauty) and Python 3; python-sat for
# the SAT step. QUICK=1 skips the two exhaustive searches (about 10-13 CPU
# minutes each on our machine; they write every level to out/, ~250 MB).
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}

echo "== lower bound: the 36-triple system, checked from the definition"
$PY verify.py --witness data/extremal_16_36.txt
$PY verify.py --describe data/extremal_16_36.txt
echo "== upper bound: averaging from f(15;7,5) = 30"
$PY verify.py --bound
echo "== negative controls"
$PY verify.py --self-test
echo "== the listed 30-triple systems on 15 points and 35-triple systems on 16 points"
$PY verify.py --witness data/n15_m30.txt --n 15
$PY verify.py --witness data/n16_m35.txt --no-maximal
echo "== SAT: every 16-point system with 36 triples comes from one of the 90 and is the witness"
$PY verify.py --sat-unique data/n15_m30.txt --ref data/extremal_16_36.txt

if [ "${QUICK:-0}" = 1 ]; then exit 0; fi

NAUTY_PREFIX=${NAUTY_PREFIX:-$(brew --prefix nauty 2>/dev/null || echo /usr/local)}
CFLAGS="-O2 -I$NAUTY_PREFIX/include -L$NAUTY_PREFIX/lib"
mkdir -p out bin
cc $CFLAGS -o bin/gen  src/gen.c  -lnauty
cc $CFLAGS -o bin/gen2 src/gen2.c -lnauty

echo "== published check f(15;7,5) <= 30 (both programs must end with 0 classes)"
bin/gen  7 5 15 31 | grep '^n=15'
bin/gen2 7 5 15 31 | grep '^n=15'

echo "== main search: all (7,5)-good systems on 16 points with >= 35 triples"
bin/gen  7 5 16 35 out/a > out/gen.log
bin/gen2 7 5 16 35 out/b > out/gen2.log
grep '^n=' out/gen.log
n=3
while [ $n -le 16 ]; do
  $PY compare_levels.py out/a_n$n.txt out/b_n$n.txt | tail -1
  n=$((n + 1))
done
echo "== the search output equals the stored lists"
for spec in "16 36 extremal_16_36" "16 35 n16_m35" "15 30 n15_m30"; do
  set -- $spec
  grep "^$2 " out/a_n$1.txt > out/check_$3.txt
  $PY compare_levels.py out/check_$3.txt data/$3.txt | tail -1
done
