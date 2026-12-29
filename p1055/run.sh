#!/bin/sh
# Reproduce the search (about 20 CPU minutes and 0.3 GB on an Apple M4) and rebuild the table.
# Needs a C compiler, GMP, and python3 with sympy.
set -e
cd "$(dirname "$0")"
GMP=${GMP:-/opt/homebrew}
PY=${PYTHON:-python3}   # needs sympy
mkdir -p build data logs
cc -O2 -o build/census src/census.c -lm
cc -O2 -I"$GMP/include" -o build/beam src/beam.c -L"$GMP/lib" -lgmp -lm
# 1. exact census of every prime <= 10^9; full lists of the primes of class >= 8
./build/census 1000000000 8 build/census_c8.txt | tee data/census_1e9.txt
# 2. beam over classes 8..100 (class 8 is census only)
./build/beam build/census_c8.txt 1000000000 8 100 "40:300000,60:60000,80:12000,100:3000" build/run 2> logs/beam.log
cp build/run.levels.tsv data/levels.tsv
cp build/run.lowend.txt data/lowend.txt
# 3. table, certificates, independent check, comparison with earlier bounds
$PY make_table.py build/run.chains.txt data/census_1e9.txt
$PY verify1055.py data/certificates.txt | tee logs/verify.log
$PY verify1055.py --self-test | tee logs/selftest.log
$PY compare_prior.py > logs/compare.log
