#!/bin/bash
# The Lean checks, run INSIDE the offline sandbox (sandbox/run.sh build-offline.sb) from
# lean.noindex/proj, with Lean v4.35.0-rc2's lake/lean/leanchecker first on PATH.
# 1. a fresh build of our modules (our .lake/build is deleted first; Mathlib's is reused), which must
#    print no error, no warning and no `sorry`;
# 2. the axiom reports of checks/Axioms.lean, each exactly [propext, Classical.choice, Quot.sound];
# 3. the controls: P1 (unchanged statements) accepted, M1-M7 (tampered statements) rejected,
#    P0 (sorry placeholder) reported with sorryAx;
# 4. leanchecker (kernel replay), one call per module.
# Exit 0 only if every check passes.
set -u
OUT=../check-out; rm -rf "$OUT"; mkdir -p "$OUT"
STD='[propext, Classical.choice, Quot.sound]'
NREP=34
MODS="Sierpinski1175.FC.ChromaticCardinal Sierpinski1175.FC.Erdos1175 Sierpinski1175.Defs Sierpinski1175.Chromatic Sierpinski1175.LemmaB Sierpinski1175.ErdosRado Sierpinski1175.CorollaryB2 Sierpinski1175.TheoremW Sierpinski1175"
fail=0
step() { echo; echo "=== $*"; }

step "fresh build of our modules (lake build Sierpinski1175)"
rm -rf .lake/build
lake build Sierpinski1175 > "$OUT/build.out" 2>&1; rc=$?
grep -E "^(✔|⚠|✖)" "$OUT/build.out" | grep "Sierpinski1175"; tail -1 "$OUT/build.out"; echo "exit=$rc"
if [ $rc -ne 0 ] || grep -qE "(^|: )(error|warning)|declaration uses 'sorry'|^⚠|^✖" "$OUT/build.out"; then
  echo "BUILD: FAIL"; grep -E "error|warning|sorry" "$OUT/build.out" | head; fail=1
else echo "BUILD: PASS (no errors, no warnings, no sorry)"; fi
if grep -qE "Mathlib\.|Aesop\.|Batteries\." <(grep -E "^✔ .*Built" "$OUT/build.out"); then
  echo "  !! a dependency was rebuilt"; fail=1; fi

step "statements and axiom reports (checks/Axioms.lean)"
lake env lean checks/Axioms.lean > "$OUT/axioms.out" 2>&1; rc=$?
cat "$OUT/axioms.out"; echo "exit=$rc"
n=$(grep -c "depends on axioms" "$OUT/axioms.out")
nstd=$(grep -cF "depends on axioms: $STD" "$OUT/axioms.out")
if [ $rc -eq 0 ] && [ "$n" -eq $NREP ] && [ "$nstd" -eq $NREP ] && ! grep -q "sorryAx" "$OUT/axioms.out" \
   && grep -qF "'Sierpinski1175.lemma_B' depends on axioms: $STD" "$OUT/axioms.out" \
   && grep -qF "'Sierpinski1175.corollary_B2' depends on axioms: $STD" "$OUT/axioms.out" \
   && grep -qF "'Sierpinski1175.sierpinski_reals' depends on axioms: $STD" "$OUT/axioms.out" \
   && grep -qF "'Sierpinski1175.sierpinski_reals_all' depends on axioms: $STD" "$OUT/axioms.out" \
   && grep -qF "'Sierpinski1175.answer_c' depends on axioms: $STD" "$OUT/axioms.out" \
   && grep -qF "'Sierpinski1175.sierpinski_reals_induced' depends on axioms: $STD" "$OUT/axioms.out" \
   && grep -qF "'Sierpinski1175.theorem_W' depends on axioms: $STD" "$OUT/axioms.out"; then
  echo "AXIOMS: PASS ($nstd/$NREP reports are exactly $STD)"
else echo "AXIOMS: FAIL (reports=$n, standard=$nstd, expected $NREP)"; fail=1; fi

step "positive control P1 (Corollary B2, its cases for R and Theorem W written out in full; must be accepted)"
lake env lean checks/controls/P1_unchanged.lean > "$OUT/P1.out" 2>&1; rc=$?
cat "$OUT/P1.out"; echo "exit=$rc"
if [ $rc -eq 0 ] && ! grep -qE "error|warning" "$OUT/P1.out"; then echo "CONTROL P1: PASS (accepted)"; else echo "CONTROL P1: FAIL"; fail=1; fi
for f in checks/controls/M*.lean; do
  c=$(basename "$f" .lean)
  step "tampered control $c (must be rejected)"
  lake env lean "$f" > "$OUT/$c.out" 2>&1; rc=$?
  head -8 "$OUT/$c.out"; echo "exit=$rc"
  if [ $rc -ne 0 ] && grep -q "error" "$OUT/$c.out"; then echo "CONTROL $c: PASS (rejected)"; else echo "CONTROL $c: FAIL (accepted)"; fail=1; fi
done
step "placeholder control P0 (sorry must appear as sorryAx in every report)"
lake env lean checks/controls/P0_sorry_placeholder.lean > "$OUT/P0.out" 2>&1; rc=$?
cat "$OUT/P0.out"; echo "exit=$rc"
np=$(grep -c "depends on axioms" "$OUT/P0.out"); ns=$(grep -c "depends on axioms: .*sorryAx" "$OUT/P0.out")
if [ "$np" -eq 2 ] && [ "$ns" -eq 2 ]; then echo "CONTROL P0: PASS (sorryAx in $ns/$np reports)"; else echo "CONTROL P0: FAIL"; fail=1; fi

step "leanchecker: kernel replay, one module per call"
for m in $MODS; do
  lake env leanchecker -v "$m" > "$OUT/leanchecker-$m.out" 2>&1; rc=$?
  rep=$(grep '^replaying' "$OUT/leanchecker-$m.out" | sed 's/^replaying //' | tr '\n' ' ')
  other=$(grep -v '^replaying' "$OUT/leanchecker-$m.out" | head -5)
  echo "leanchecker $m: exit=$rc, replayed: $rep"
  if [ $rc -eq 0 ] && grep -qx "replaying $m" "$OUT/leanchecker-$m.out" && [ -z "$other" ]; then
    echo "LEANCHECKER $m: PASS"; else echo "LEANCHECKER $m: FAIL $other"; fail=1; fi
done

echo
if [ $fail -eq 0 ]; then echo "CHECK_LEAN: ALL PASS"; else echo "CHECK_LEAN: FAIL"; fi
exit $fail
