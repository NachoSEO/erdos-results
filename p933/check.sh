#!/bin/sh
# Check the shipped data without rerunning the long scans (a few minutes). Needs GMP and a C compiler.
set -e
cd "$(dirname "$0")"
INC="-I/opt/homebrew/include -L/opt/homebrew/lib"
cc -O2 -o exact933 src/exact933.c $INC -lgmp -lm
# exact GMP rebuild of all 177 census integers; output must equal the shipped file
grep -v '^#' data/census.tsv | cut -f1-3 | tr '\t' ' ' | ./exact933 2000000 | diff - data/census_exact.txt
echo "exact933: all census rows rebuilt, output identical to data/census_exact.txt"
# negative control: record 14 listed at l-1 (not the exact 3-adic valuation) must fail
if printf '500107 143813 B\n' | ./exact933 2000000 >/dev/null 2>&1; then echo "CONTROL_FAIL exact933"; exit 1; fi
echo "exact933 control rejected (l not exact)"
python3 -I verify933.py
python3 -I verify933.py --self-test
