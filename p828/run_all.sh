#!/bin/sh
# Rebuild and recheck everything.  QUICK=1 for a short run.
set -e
cd "$(dirname "$0")"
mkdir -p bin work
cc -O2 -o bin/search828 src/search828.c -lm
cc -O2 -o bin/sieve828 src/sieve828.c -lm
if [ "${QUICK:-0}" = 1 ]; then
  N=100000000000000; X=1000000000
else
  N=1000000000000000000; X=10000000000
fi
bin/search828 $N 1000 work/search.txt
awk -v N=$N '$2 <= N' data/hits_a1-1000_n1e18.txt > work/expected.txt
cmp work/search.txt work/expected.txt && echo "search to $N: identical to data file"
bin/sieve828 $X 1000 work/sieve_raw.txt
sort -n -k1,1 -k2,2 work/sieve_raw.txt > work/sieve.txt
awk -v X=$X '$2 <= X' data/hits_a1-1000_n1e18.txt > work/expected_sieve.txt
cmp work/sieve.txt work/expected_sieve.txt && echo "direct sieve to $X: identical to data file"
python3 verify.py --self-test
python3 verify.py
echo "run_all: OK"
