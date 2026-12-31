#!/bin/sh
# Full check: about 20 s of CPU time on an Apple M4; allow several minutes of wall-clock time
# on a loaded or niced machine.  Python 3.8+ standard library and a C compiler.
set -e
cd "$(dirname "$0")"
echo "== 1. Theorem 1 table: exact integer certificate S(Q,t,lam) < Q for every row (+ self-test)"
python3 -B src/gr709.py check-table data/table.txt
echo "== 2. Corollary 2 rows (primorial moduli 4*3*5*...*p_m)"
python3 -B src/gr709.py primorial 12
echo "== 3. Independent verifier: explicit configurations, layers as sets (rows with Q <= 200000) + negative controls"
python3 -B src/verify_independent.py data/table.txt 200000
echo "== 4. Exact layer counts in C for rows with Q <= 31000000 (must be deficient and <= the bound)"
BIN=$(mktemp -d)/layers; cc -O2 -o "$BIN" src/layers.c
grep -v '^#' data/table.txt | while read t b Q fac lam; do
  if [ "$Q" -le 31000000 ]; then
    out=$("$BIN" "$Q" "$t" "$lam")
    S=$(python3 -B -c "import sys; sys.path.insert(0,'src'); import gr709; print(gr709.S_bound($Q,$t,$lam))")
    ex=$(echo "$out" | sed 's/.*exact_sum=\([0-9]*\).*/\1/')
    [ "$ex" -le "$S" ] || { echo "exact sum exceeds bound: $out"; exit 1; }
    echo "$out  bound=$S"
  fi
done
echo "== 5. End-to-end CRT instances for Q = 18, 72, 360 (no appeal to Lemma 1)"
python3 -B src/lemma1_instance.py
echo "== 6. Corollary 3, finite part (all m >= 4 with p_(m+1) < 10^7) and tail constants"
python3 -B src/closed_form.py
echo "== 7. Checksums"
shasum -a 256 -c SHA256SUMS
echo "ALL CHECKS PASSED"
