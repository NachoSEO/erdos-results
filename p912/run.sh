#!/bin/sh
# Full reproduction, from the repository root. About 47 CPU-minutes on an Apple M4
# (the census: two processes of about 22 minutes each; everything else: a few minutes).
set -e
cd "$(dirname "$0")"
mkdir -p build run results
cc -O3 -o build/h912 code/h912.c
cc -O3 -o build/hdirect code/hdirect.c
cc -O3 -o build/hpoint code/hpoint.c
# 0. negative controls and small-range agreement with brute force (seconds)
sh code/controls.sh > results/controls.txt
# 1. census of h(n) for 1 <= n <= 2e11 in two processes. Runs are credited to the process holding their first
#    element; each process overruns its range by 1e7 so that every run it owns is closed.
./build/h912 2 100010000000 1 100000000000 run/chunkA &
./build/h912 99990000001 200010000000 100000000001 200000000000 run/chunkB &
wait
python3 code/merge.py results run/chunkA run/chunkB
# 2. second, independent census (explicit exponents of every prime) on n <= 5e8, compared table by table
./build/hdirect 500000000 run/direct5e8
./build/h912 2 500000000 1 500000000 run/h912_5e8
python3 code/compare_prefix.py run/direct5e8 run/h912_5e8 > results/direct_5e8.txt
# 3. independent point checks of run boundaries, records, A342091 rows and checkpoints (a few minutes)
python3 code/point_checks.py build/hpoint > results/point_checks.txt
# 4. the stand-alone Python checker
python3 code/verify.py
python3 code/verify.py --self-test
