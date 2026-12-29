#!/bin/sh
# Rebuild and rerun everything. Default: both census programs to 10^14 (a few
# CPU-minutes) compared with the shipped checkpoints. FULL=1: rerun to 5*10^16
# (about 12 CPU-min for A, 30 for B) and compare the whole files.
set -e
cd "$(dirname "$0")"
mkdir -p build
CC=${CC:-cc}
$CC -O3 -o build/census829a src/census829a.c -lpthread -lm
$CC -O3 -o build/census829b src/census829b.c -lpthread
$CC -O3 -o build/reps829 src/reps829.c
T=${THREADS:-2}
if [ "${FULL:-0}" = 1 ]; then
  build/census829a 50000000000000000 -t $T > build/cpA.txt
  build/census829b 50000000000000000 -t $T > build/cpB.txt
  cmp build/cpA.txt data/checkpoints_A.txt
  cmp build/cpB.txt data/checkpoints_B.txt
  echo "[ok] both programs reproduce data/checkpoints_*.txt to 5*10^16"
else
  build/census829a 100000000000000 -t $T > build/cpA14.txt
  build/census829b 100000000000000 -t $T > build/cpB14.txt
  head -n 14 data/checkpoints_A.txt > build/cp14.expected
  cmp build/cpA14.txt build/cp14.expected
  cmp build/cpB14.txt build/cp14.expected
  echo "[ok] both programs reproduce the shipped checkpoints 10^1..10^14"
fi
xz -dc data/ge2_5e16.txt.xz | build/reps829 3 > build/reps.txt
cmp build/reps.txt data/reps_ge3_5e16.txt
echo "[ok] reps829: every listed r(n) confirmed by the divisor method; r>=3 file reproduced"
python3 verify.py
python3 verify.py --self-test
