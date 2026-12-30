#!/bin/bash
# Reproduce every check of this package (Python 3.8+, standard library only; a C compiler
# only for the optional search). Default run: about 30 s. FULL=1 ./run_all.sh also checks the
# explicit n = 741 instance (about 70 s more).
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
CONFIGS="data/config_k5_N177.txt data/config_k6_N741.txt data/config_k7_N2886.txt data/config_k8_N9408.txt data/config_k9_N25911.txt"
CONTROLS="data/control_k3_N17_search.txt data/control_k4_N54_search.txt"

echo "== 1. self-tests (negative controls) of both verifiers"
$PY -I src/verify_config.py --self-test
$PY -I src/verify_b.py --self-test

echo "== 2. verifier A: distinct steps, layer counts, deficiency, single-removal minimality"
$PY -I src/verify_config.py $CONFIGS $CONTROLS --minimal

echo "== 3. verifier B: the same counts again, and strict minimality (Kuhn matching + alternating reachability)"
$PY -I src/verify_b.py $CONFIGS $CONTROLS --strict

echo "== 4. strict minimality again with src/hall_core.py (Hopcroft-Karp, Dulmage-Mendelsohn core)"
$PY -I src/hall_core.py --check $CONFIGS $CONTROLS

echo "== 5. explicit integer instance for n = 177, depth 5 (no use of Lemma 1)"
$PY -I src/verify_b.py data/instance_k5_n177.txt --instance
echo "   negative controls: tampered instances must be rejected"
# (a) one element of A replaced by itself + 1
cp data/instance_k5_n177.txt "$TMP/a.txt"
$PY -I - "$TMP/a.txt" <<'PYEOF'
import sys
p = sys.argv[1]
lines = open(p).read().splitlines()
idx = [i for i, l in enumerate(lines) if l and not l.startswith('#')]
lines[idx[10]] = str(int(lines[idx[10]]) + 1)          # perturb one modulus
open(p, 'w').write('\n'.join(lines) + '\n')
PYEOF
if $PY -I src/verify_b.py "$TMP/a.txt" --instance > "$TMP/a.out"; then echo "   FAIL: tampered modulus accepted"; exit 1; else tail -2 "$TMP/a.out" | head -1; echo "   ok: tampered modulus rejected"; fi
# (b) block length cut to exactly k*max(A)
$PY -I - data/instance_k5_n177.txt "$TMP/b.txt" <<'PYEOF'
import sys
lines = open(sys.argv[1]).read().splitlines()
idx = [i for i, l in enumerate(lines) if l and not l.startswith('#')]
k = int(lines[idx[0]]); A = [int(lines[i]) for i in idx[4:]]
lines[idx[3]] = str(k * max(A))
open(sys.argv[2], 'w').write('\n'.join(lines) + '\n')
PYEOF
if $PY -I src/verify_b.py "$TMP/b.txt" --instance > "$TMP/b.out"; then echo "   FAIL: short block accepted"; exit 1; else echo "   ok: block of length exactly k*max(A) rejected"; fi

echo "== 6. Lemma 1 certificate rebuilt from the depth-5 configuration by both verifiers"
$PY -I src/verify_config.py data/config_k5_N177.txt --cert
$PY -I src/verify_b.py data/config_k5_N177.txt --hall

echo "== 7. depth 7, 8, 9 files regenerate exactly: product of the stored factors, then strict core extraction"
$PY -I src/product.py data/factors/k7_A44.txt data/factors/k7_B68.txt "$TMP/p7.txt"
$PY -I src/hall_core.py --reduce "$TMP/p7.txt" "$TMP/r7.txt" --mode rand --seed 22
$PY -I src/product.py data/factors/k8_A136.txt data/factors/k8_B72.txt "$TMP/p8.txt" --reverse-b
$PY -I src/hall_core.py --reduce "$TMP/p8.txt" "$TMP/r8.txt" --mode rand --seed 124
$PY -I src/product.py data/factors/k9_A150.txt data/factors/k9_B180.txt "$TMP/p9.txt"
$PY -I src/hall_core.py --reduce "$TMP/p9.txt" "$TMP/r9.txt" --mode max
cmp <(grep -v '^#' data/config_k7_N2886.txt) <(grep -v '^#' "$TMP/r7.txt") && echo "   depth 7 identical"
cmp <(grep -v '^#' data/config_k8_N9408.txt) <(grep -v '^#' "$TMP/r8.txt") && echo "   depth 8 identical"
cmp <(grep -v '^#' data/config_k9_N25911.txt) <(grep -v '^#' "$TMP/r9.txt") && echo "   depth 9 identical"

if [ -n "$FULL" ]; then
  echo "== 8 (FULL). explicit integer instance for n = 741, depth 6 (about 70 s)"
  $PY -I src/verify_b.py data/instance_k6_n741.txt --instance
else
  echo "== 8. skipped: explicit n = 741 instance (run with FULL=1)"
fi

echo "== 9. checksums"
shasum -a 256 -c SHA256SUMS
echo "ALL CHECKS PASSED"
