#!/bin/sh
# Full recomputation: both methods on (0, 10^11], each split in two halves (4 processes).
# About 15-20 minutes of wall time on 4 cores of an Apple M4 (about 35 CPU-minutes in total).
set -e
cd "$(dirname "$0")"
mkdir -p bin data logs
cc -O3 -o bin/census50a src/census50a.c -lm
cc -O3 -o bin/census50b src/census50b.c
./bin/census50a 0 50000000000            > data/A_0_5e10.txt &
./bin/census50a 50000000000 100000000000 > data/A_5e10_1e11.txt &
./bin/census50b 0 50000000000            > data/B_0_5e10.txt &
./bin/census50b 50000000000 100000000000 > data/B_5e10_1e11.txt &
wait
python3 -I make_tables.py
python3 -I verify50.py --windows
