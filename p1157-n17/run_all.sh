#!/bin/sh
# Rebuild and rerun everything behind f_3(17;7,5) = 41 and 48 <= f_3(18;7,5) <= 49
# (Erdos #1157, r = 3). Needs Python 3 (python-sat for the SAT steps), a C
# compiler and nauty. FULL=1 also regenerates the 16-point list from scratch
# with both programs (about 10-13 CPU minutes each, ~250 MB written to out/).
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}

echo "== lower bounds: the 41-triple system on 17 points and the 48-triple system on 18 points"
$PY verify.py --witness data/witness_17.txt --n 17
$PY verify.py --witness data/witness_18.txt --n 18
$PY verify.py --describe data/witness_17.txt --n 17
echo "== averaging and minimum-degree steps"
$PY verify.py --bound
echo "== negative controls"
$PY verify.py --self-test
echo "== the stored lists, checked from the definition and pairwise non-isomorphic"
$PY verify.py --witness data/n16_ge35.txt --n 16 --no-maximal
$PY verify.py --witness data/n17_m41_mindeg6.txt --n 17
echo "== SAT (Minicard): no 16-point system with >= 35 triples takes a 17th point to reach 42"
$PY verify.py --sat-extend data/n16_ge35.txt --total 42
echo "== SAT: the ways to reach 41 give exactly the 384 listed classes"
$PY verify.py --sat-extend data/n16_ge35.txt --total 41 --ref data/n17_m41_mindeg6.txt
echo "== SAT: none of the 384 takes an 18th point of degree 8"
$PY verify.py --sat-extend data/n17_m41_mindeg6.txt --n-old 17 --total 49

NAUTY_PREFIX=${NAUTY_PREFIX:-$(brew --prefix nauty 2>/dev/null || echo /usr/local)}
CFLAGS="-O2 -I$NAUTY_PREFIX/include -L$NAUTY_PREFIX/lib"
mkdir -p out bin
cc $CFLAGS -o bin/gen  src/gen.c  -lnauty
cc $CFLAGS -o bin/gen2 src/gen2.c -lnauty

echo "== control: both programs rebuild the stored 16-point list from the stored 15-point list"
START=data/n15_ge29.txt STARTN=15 bin/gen  7 5 16 35 out/c1 | grep '^n=16'
START=data/n15_ge29.txt STARTN=15 bin/gen2 7 5 16 35 out/c2 | grep '^n=16'
$PY compare_levels.py out/c1_n16.txt data/n16_ge35.txt | tail -1
$PY compare_levels.py out/c2_n16.txt data/n16_ge35.txt | tail -1

echo "== level 17 with both programs: nothing with 42 triples, 384 classes with 41"
START=data/n16_ge35.txt STARTN=16 bin/gen  7 5 17 42 | grep '^n=17'
START=data/n16_ge35.txt STARTN=16 bin/gen2 7 5 17 42 | grep '^n=17'
START=data/n16_ge35.txt STARTN=16 bin/gen  7 5 17 41 out/a41 | grep '^n=17'
START=data/n16_ge35.txt STARTN=16 bin/gen2 7 5 17 41 out/b41 | grep '^n=17'
$PY compare_levels.py out/a41_n17.txt out/b41_n17.txt | tail -1
$PY compare_levels.py out/a41_n17.txt data/n17_m41_mindeg6.txt | tail -1

echo "== level 18 with gen from the 384: nothing with 49 triples (gen2 stops at 17 points)"
START=data/n17_m41_mindeg6.txt STARTN=17 bin/gen 7 5 18 49 | grep '^n=18'
START=data/n17_m41_mindeg6.txt STARTN=17 bin/gen 7 5 18 48 | grep '^n=18'

if [ "${FULL:-0}" != 1 ]; then exit 0; fi

echo "== full search from 3 points: all (7,5)-good systems on 16 points with >= 35 triples"
bin/gen  7 5 16 35 out/a > out/gen.log
bin/gen2 7 5 16 35 out/b > out/gen2.log
grep '^n=' out/gen.log
n=3
while [ $n -le 16 ]; do
  $PY compare_levels.py out/a_n$n.txt out/b_n$n.txt | tail -1
  n=$((n + 1))
done
$PY compare_levels.py out/a_n15.txt data/n15_ge29.txt | tail -1
$PY compare_levels.py out/a_n16.txt data/n16_ge35.txt | tail -1
