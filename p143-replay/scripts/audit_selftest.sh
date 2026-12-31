#!/bin/bash
# Negative control for audit_sources.sh. (1) Plants one line per pattern, a lakefile.lean and a
# lean_exe target in a throwaway folder: every pattern must report a hit and the audit must FAIL.
# (2) A clean folder whose only "sorry", "partial", "IO" and "axiom" words sit in comments,
# docstrings and strings must PASS. (3) A forbidden import must FAIL. Runs no Lean.
# usage: audit_selftest.sh <temp folder, created or emptied>
set -u -o pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
T="$1"; case "$T" in */tmp/*|*/audit-selftest*) ;; *) echo "refusing to empty $T"; exit 2;; esac
rm -rf "$T"; mkdir -p "$T/bad" "$T/good" "$T/imp" || exit 2

cd "$T/bad" || exit 2
printf 'name = "planted"\n\n[[lean_exe]]\nname = "x"\n' > lakefile.toml
echo 'import Lake' > lakefile.lean
cat > Planted.lean <<'EOF'
import Lean
#eval 1
run_cmd pure ()
initialize counter : IO.Ref Nat ← IO.mkRef 0
@[implemented_by other] def impl := 1
unsafe def u := 1
macro "planted" : term => `(1)
notation "ℕ'" => Nat
axiom bad : False
theorem t : 1 = 1 := by sorry
example : 2 = 2 := by native_decide
set_option debug.skipKernelTC true
attribute [simp] t
meta def m := 1
@[csimp] theorem c : 1 = 1 := rfl
open Lean.Elab in def e := 1
instance : Inhabited Nat := ⟨0⟩
EOF
out=$("$HERE/audit_sources.sh" "$T/bad" "$T/bad-code" 'Mathlib' toml Planted.lean); rc_bad=$?
table=$(echo "$out" | sed -n '/^pattern/,/^$/p' | sed '1d;/^$/d')
echo "$table"
missed=$(echo "$table" | grep -c ' none$')
total=$(echo "$table" | grep -c .)
echo "planted patterns detected: $((total - missed))/$total"
echo "$out" | grep -E '!!|^AUDIT' ; echo "audit exit on planted folder: $rc_bad"

cd "$T/good" || exit 2
printf 'name = "clean"\n\n[[lean_lib]]\nname = "Clean"\n' > lakefile.toml
cat > Clean.lean <<'EOF'
import Mathlib
/-- A docstring that says sorry, partial, IO and admit: comments are not code. -/
theorem t : 1 = 1 := rfl -- no axiom here, and no sorry
/- a block comment /- nested -/ with unsafe and #eval -/
def s : String := "sorry, IO, unsafe"
EOF
out=$("$HERE/audit_sources.sh" "$T/good" "$T/good-code" 'Mathlib' toml Clean.lean); rc_good=$?
echo "$out" | grep '^AUDIT'; echo "audit exit on clean folder: $rc_good"

cd "$T/imp" || exit 2
printf 'import Mathlib\nimport Other.Thing\ntheorem t : 1 = 1 := rfl\n' > Imp.lean
out=$("$HERE/audit_sources.sh" "$T/imp" "$T/imp-code" 'Mathlib' none Imp.lean); rc_imp=$?
echo "$out" | grep -E '!!|^AUDIT'; echo "audit exit on a forbidden import: $rc_imp"

echo
if [ "$missed" -eq 0 ] && [ "$total" -eq 19 ] && [ $rc_bad -ne 0 ] && [ $rc_good -eq 0 ] && [ $rc_imp -ne 0 ]; then
  echo "AUDIT SELF-TEST: PASS"; exit 0
else
  echo "AUDIT SELF-TEST: FAIL"; exit 1
fi
