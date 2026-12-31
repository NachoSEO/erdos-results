#!/bin/sh
# 1. Check the claim: witnesses, table and negative controls (Python 3 standard library only).
# 2. Build the search program and run two short, seeded demonstration searches (about 10 s).
#    The witnesses themselves came from long randomised, time-sliced parallel runs (src/ladder.py);
#    those runs are not bit-reproducible, and nothing in the claim depends on them.
set -e
cd "$(dirname "$0")"
python3 verify.py
python3 verify.py --self-test
mkdir -p build
cc -O3 -o build/rhox src/rhox.c
build/rhox -n 61 -P 192 -Q 100 -noise 50 -per 1000 -seed 1 -time 600 -first 1 > build/demo61.txt
build/rhox -n 70 -P 21 -Q 10 -noise 50 -per 1000 -seed 1 -time 600 -first 1 > build/demo70.txt
python3 - build/demo61.txt build/demo70.txt <<'PY'
import sys
from fractions import Fraction
for path in sys.argv[1:]:
    lines = open(path).read().split('\n')
    b = [int(x) for x in next(l for l in lines if l.startswith('ruler:')).split()[1:]]
    diffs = [b[j] - b[i] for j in range(len(b)) for i in range(j)]
    assert b[0] == 0 and len(set(diffs)) == len(diffs) and min(diffs) > 0, 'not a Golomb ruler'
    m = max(Fraction(b[k], k * k) for k in range(1, len(b)))
    assert m < Fraction(545, 256)
    print(f'demo: {len(b)} marks, Golomb, max b_k/k^2 = {m} = {float(m):.6f} < 545/256 (cguyku)')
PY
echo "REPRODUCE OK"
