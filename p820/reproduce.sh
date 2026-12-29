#!/bin/sh
# Check the H(n) table of Erdos problem 820 (n <= 50000).
#   sh reproduce.sh            self-test + full verification (two processes)
#   sh reproduce.sh search     also re-run the search on 40001..40400 and compare
# Needs Python 3 (standard library). GMP (libgmp) is used through ctypes if found, which makes the
# exact gcds fast; without it set VERIFY_PURE_PYTHON=1 (slower) or let the fallback be used.
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
$PY verify.py --self-test
$PY verify.py data/H820_1_50000.txt --range 1 32000 > verify_part1.log 2>&1 &
P1=$!
$PY verify.py data/H820_1_50000.txt --range 32001 50000 > verify_part2.log 2>&1 &
P2=$!
wait $P1; wait $P2
cat verify_part1.log verify_part2.log
grep -q '^PASS' verify_part1.log && grep -q '^PASS' verify_part2.log && echo "TABLE VERIFIED"
shasum -a 256 -c data/SHA256SUMS
if [ "$1" = "search" ]; then
  # the search needs numpy
  (cd src && $PY search820.py 40001 40400 > ../search_check.txt)
  awk '{print $1, $2, $3, $4}' search_check.txt > search_check4.txt
  grep -v '^#' data/H820_1_50000.txt | awk '$1>=40001 && $1<=40400' > table_slice.txt
  cmp search_check4.txt table_slice.txt && echo "SEARCH REPRODUCED for 40001..40400"
fi
