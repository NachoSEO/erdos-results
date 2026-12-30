#!/bin/bash
# Run from inside Leung's erdos-60 folder (miraleung/formal-conjectures-proofs @ 1c0bc1e, already built
# with `lake build Erdos60 Solution Challenge`), with the v4.35.0-rc2 `lake` and `lean` on PATH.
# usage: check_lean.sh <our lean/ folder> <output folder>
# Prints the axiom reports, runs the controls and leanchecker. Exit 0 only if every check passes.
set -u
OURS="$1"; OUT="$2"
mkdir -p "$OUT/olean"
fail=0
step() { echo; echo "=== $*"; }

step "lake --wfail build Erdos60 Solution (author modules, warnings are errors)"
lake --wfail build Erdos60 Solution 2>&1 | tail -3; [ "${PIPESTATUS[0]}" -eq 0 ] || fail=1

step "compile ReplayBridge60.lean (our bridge) and print axioms"
lake env lean --root="$OURS" -o "$OUT/olean/ReplayBridge60.olean" -i "$OUT/olean/ReplayBridge60.ilean" \
  "$OURS/ReplayBridge60.lean" > "$OUT/bridge.out" 2>&1
rc=$?; cat "$OUT/bridge.out"; echo "exit=$rc"
[ $rc -eq 0 ] || fail=1
# every axiom report must be exactly the three standard axioms
n_ok=$(grep -c "depends on axioms: \[propext, Classical.choice, Quot.sound\]" "$OUT/bridge.out")
if [ "$n_ok" -ne 3 ] || grep -qE "sorryAx|error" "$OUT/bridge.out"; then echo "AXIOMS: FAIL"; fail=1; else echo "AXIOMS: PASS (3/3 reports standard)"; fi

for f in M1_c_ge_zero M2_no_negation M3_triangles; do
  step "negative control $f (must be rejected)"
  lake env lean "$OURS/controls/$f.lean" > "$OUT/$f.out" 2>&1; rc=$?
  head -12 "$OUT/$f.out"; echo "exit=$rc"
  if [ $rc -ne 0 ] && grep -q "error" "$OUT/$f.out"; then echo "CONTROL $f: PASS (rejected)"; else echo "CONTROL $f: FAIL (accepted)"; fail=1; fi
done

step "placeholder control P0 (sorry must show up as sorryAx)"
lake env lean "$OURS/controls/P0_sorry_placeholder.lean" > "$OUT/P0.out" 2>&1; rc=$?
cat "$OUT/P0.out"; echo "exit=$rc"
if grep -q "sorryAx" "$OUT/P0.out"; then echo "CONTROL P0: PASS (sorryAx detected)"; else echo "CONTROL P0: FAIL"; fail=1; fi

step "leanchecker: kernel replay of all 17 author modules and of our bridge"
LEAN_PATH="$OUT/olean" lake env leanchecker -v Erdos60 Solution ReplayBridge60 > "$OUT/leanchecker.out" 2>&1; rc=$?
cat "$OUT/leanchecker.out"; echo "exit=$rc"
[ $rc -eq 0 ] || fail=1

echo; [ $fail -eq 0 ] && echo "ALL LEAN CHECKS PASS" || echo "SOME LEAN CHECK FAILED"
exit $fail
