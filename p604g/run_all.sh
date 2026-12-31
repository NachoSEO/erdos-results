#!/bin/sh
# Full check of the package.  Needs a C compiler and Python 3.8+ (standard library only).
# Time on an Apple M4 (niced, one core): about 8 minutes (sieve to 10^11: ~7 min; psi_f to
# 10^10: ~1 min; Python checks: ~30 s).  Disk: ~70 MB of intermediates in out.noindex/ (safe to delete).
set -e
cd "$(dirname "$0")"
OUT=out.noindex
mkdir -p "$OUT"
echo "== 0. Build"
cc -O2 -o "$OUT/loschian_sieve" src/loschian_sieve.c -lm
cc -O2 -o "$OUT/psi_f" src/psi_f.c -lm
echo "== 1. psi_f on [1, 10^10] (sup/inf of psi_f(y)/y and H(y) on 477 intervals)"
"$OUT/psi_f" 10000000000 > "$OUT/psi_f_1e10.txt"
cmp "$OUT/psi_f_1e10.txt" data/psi_f_1e10.txt && echo "   identical to data/psi_f_1e10.txt"
echo "== 2. Loschian sieve to 10^11 (checkpoints every 65536, J(10^11), mu(10^11), list to 2*10^7)"
"$OUT/loschian_sieve" 100000000000 65536 20000000 "$OUT/small_losch.txt" > "$OUT/sieve_1e11.txt"
grep -v '^C ' "$OUT/sieve_1e11.txt"
(cd "$OUT" && shasum -a 256 -c ../data/expected_outputs.sha256)
echo "== 3. The constant C = C_{b_3} (product over primes p = 2 mod 3 up to 10^7)"
python3 -B src/c_constant.py 10000000
echo "== 4. Theorem 1, analytic tail x >= 10^11"
python3 -B src/tail_bound.py
echo "== 5. Theorem 1, finite part 2 <= x <= 10^11"
python3 -B src/check_theorem1.py "$OUT/small_losch.txt" "$OUT/sieve_1e11.txt" 20000000
echo "== 6. Theorem 2 and Corollary 3 (pinned distances f(n), all n >= 2)"
python3 -B src/check_pinned.py "$OUT/small_losch.txt" "$OUT/sieve_1e11.txt" 20000000 1000000
echo "== 7. Independent verifier and negative controls"
python3 -B src/verify_independent.py "$OUT/small_losch.txt" "$OUT/sieve_1e11.txt" data/psi_f_1e10.txt
echo "== 8. Checksums"
shasum -a 256 -c SHA256SUMS
echo "ALL CHECKS PASSED"
