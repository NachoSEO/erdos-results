#!/bin/bash
# Run from inside Leung's erdos-1199 folder (miraleung/formal-conjectures-proofs @ fe89b66, already built
# with `lake build Erdos1199 Solution Challenge`), with that project's `lake` and `lean` on PATH
# (v4.35.0-rc2 for Leung's own pins, v4.36.0 for the FC-pin copy).
# usage: check_lean.sh <our lean/ folder> <output folder> [per-module]
# Prints the axiom reports, runs the controls and leanchecker. Exit 0 only if every check passes.
# per-module (for the v4.36.0 leanchecker): leanchecker treats each argument as a module-name prefix and
# replays every matching module in its own parallel task. With two or more modules in one call this
# version crashes intermittently (exit 139; macOS crash reports: a bad memory access in Lean.findOLean
# while the modules are being imported, before any kernel replay). So each module that declares
# something gets its own call, where the prefix matches that module alone, with the stack raised to
# 65520 KB. Erdos1199 is not called alone: its prefix also matches Erdos1199.Proof, and the file is
# import-only, which is checked byte for byte instead. The two-module and four-module calls are then
# run once for the record, not as pass conditions.
set -u
OURS="$1"; OUT="$2"; MODE="${3:-}"
MODULES="Erdos1199 Erdos1199.Proof Solution ReplayBridge1199"
mkdir -p "$OUT/olean"
fail=0
STD='propext|Classical.choice|Quot.sound'
step() { echo; echo "=== $*"; }

step "lake --wfail build Erdos1199 Solution (author modules, warnings are errors)"
lake --wfail build Erdos1199 Solution 2>&1 | tail -3; [ "${PIPESTATUS[0]}" -eq 0 ] || fail=1

step "compile ReplayBridge1199.lean (our bridge) and print axioms"
lake env lean --root="$OURS" -o "$OUT/olean/ReplayBridge1199.olean" -i "$OUT/olean/ReplayBridge1199.ilean" \
  "$OURS/ReplayBridge1199.lean" > "$OUT/bridge.out" 2>&1
rc=$?; cat "$OUT/bridge.out"; echo "exit=$rc"
[ $rc -eq 0 ] || fail=1
# 7 reports expected; every axiom named must be one of the three standard ones, and the two
# statements that carry the result must use exactly those three.
n_reports=$(grep -cE "depends on axioms|does not depend on any axioms" "$OUT/bridge.out")
other=$(grep "depends on axioms" "$OUT/bridge.out" | sed -E 's/.*\[(.*)\].*/\1/' | tr ',' '\n' | tr -d ' ' \
  | grep -vxE "$STD" | sort -u | tr '\n' ' ')
main_ok=1
for t in Erdos1199.erdos_1199 Replay1199.erdos_1199; do
  grep -qF "'$t' depends on axioms: [propext, Classical.choice, Quot.sound]" "$OUT/bridge.out" || main_ok=0
done
if [ "$n_reports" -ne 7 ] || [ -n "$other" ] || [ $main_ok -ne 1 ] || grep -qE "sorryAx|error" "$OUT/bridge.out"; then
  echo "AXIOMS: FAIL (reports=$n_reports, other axioms: ${other:-none}, main exact=$main_ok)"; fail=1
else
  echo "AXIOMS: PASS (7/7 reports use only propext, Classical.choice, Quot.sound; both main statements use exactly these)"
fi

for f in M1_three_colours M2_distinct_colours M3_swapped_quantifiers; do
  step "negative control $f (must be rejected)"
  lake env lean "$OURS/controls/$f.lean" > "$OUT/$f.out" 2>&1; rc=$?
  head -14 "$OUT/$f.out"; echo "exit=$rc"
  if [ $rc -ne 0 ] && grep -q "error" "$OUT/$f.out"; then echo "CONTROL $f: PASS (rejected)"; else echo "CONTROL $f: FAIL (accepted)"; fail=1; fi
done

step "placeholder control P0 (sorry must show up as sorryAx)"
lake env lean "$OURS/controls/P0_sorry_placeholder.lean" > "$OUT/P0.out" 2>&1; rc=$?
cat "$OUT/P0.out"; echo "exit=$rc"
if grep -q "sorryAx" "$OUT/P0.out"; then echo "CONTROL P0: PASS (sorryAx detected)"; else echo "CONTROL P0: FAIL"; fail=1; fi

if [ "$MODE" = per-module ]; then
  step "leanchecker: kernel replay, one module per call, stack 65520 KB"
  ulimit -s 65520 || { echo "cannot raise the stack limit"; fail=1; }
  echo "stack limit: $(ulimit -s) KB"
  for m in Erdos1199.Proof Solution ReplayBridge1199; do
    LEAN_PATH="$OUT/olean" lake env leanchecker -v "$m" > "$OUT/leanchecker-$m.out" 2>&1; rc=$?
    cat "$OUT/leanchecker-$m.out"; echo "exit=$rc"
    if [ $rc -eq 0 ] && [ "$(cat "$OUT/leanchecker-$m.out")" = "replaying $m" ]; then
      echo "LEANCHECKER $m: PASS (one module, exit 0)"; else echo "LEANCHECKER $m: FAIL"; fail=1; fi
  done
  if [ "$(cat Erdos1199.lean)" = "$(printf 'module\n\npublic import Erdos1199.Proof')" ]; then
    echo "LEANCHECKER Erdos1199: PASS (import-only: the file is exactly 'module' and 'public import Erdos1199.Proof', so it declares nothing; Erdos1199.Proof is checked above)"
  else echo "LEANCHECKER Erdos1199: FAIL (Erdos1199.lean is not import-only)"; fail=1; fi
  for mods in "Erdos1199" "$MODULES"; do
    step "for the record, not a pass condition: leanchecker -v $mods (several modules in one call; 139 = segfault)"
    LEAN_PATH="$OUT/olean" lake env leanchecker -v $mods > "$OUT/leanchecker-record.out" 2>&1; rc=$?
    cat "$OUT/leanchecker-record.out"; echo "exit=$rc"
    cat "$OUT/leanchecker-record.out" >> "$OUT/leanchecker-records.out"; echo "[$mods] exit=$rc" >> "$OUT/leanchecker-records.out"
  done
else
  step "leanchecker: kernel replay of the author modules and of our bridge"
  LEAN_PATH="$OUT/olean" lake env leanchecker -v $MODULES > "$OUT/leanchecker.out" 2>&1; rc=$?
  cat "$OUT/leanchecker.out"; echo "exit=$rc"
  [ $rc -eq 0 ] || fail=1
fi

echo; [ $fail -eq 0 ] && echo "ALL LEAN CHECKS PASS" || echo "SOME LEAN CHECK FAILED"
exit $fail
