#!/bin/bash
# FC's 1199.lean imports FormalConjecturesUtil (which imports FormalConjecturesForMathlib); the bridge
# imports Mathlib only. This scan checks, by reading FC's sources at the pinned commit, that those two
# libraries declare nothing that could change the meaning of the statement's notation (`A+A` on
# `Set ℕ`, `∈`, `ℕ`, `Fin`). Reads files only; exit 0 only if every pattern has no hit.
# usage: scan_fc_util.sh <empty folder> <FC commit>
set -u -o pipefail
DIR="$1"; FC_COMMIT="$2"
GIT="env -i PATH=/usr/bin:/bin HOME=/nonexistent GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0 git -c core.hooksPath=/dev/null -c core.fsmonitor=false"
mkdir -p "$DIR"
[ -z "$(ls -A "$DIR")" ] || { echo "folder must be empty: $DIR"; exit 1; }
$GIT clone -q --filter=blob:none --no-checkout --sparse https://github.com/google-deepmind/formal-conjectures.git "$DIR/fc" || exit 1
cd "$DIR/fc" || exit 1
$GIT sparse-checkout set FormalConjecturesForMathlib FormalConjecturesUtil && $GIT checkout -q "$FC_COMMIT" || exit 1
[ "$($GIT rev-parse HEAD)" = "$FC_COMMIT" ] || { echo "FC pin mismatch"; exit 1; }
n=$($GIT ls-files 'FormalConjecturesForMathlib/*.lean' 'FormalConjecturesUtil/*.lean' FormalConjecturesForMathlib.lean FormalConjecturesUtil.lean | wc -l | tr -d ' ')
echo "formal-conjectures @ $FC_COMMIT: $n Lean files scanned (FormalConjecturesForMathlib, FormalConjecturesUtil)"
[ "$n" -gt 0 ] || exit 1
found=0
scan() {
  local label="$1" regex="$2" hits
  hits=$($GIT grep -nE "$regex" -- 'FormalConjecturesForMathlib*' 'FormalConjecturesUtil*' | head -20)
  printf "%-58s %s\n" "$label" "${hits:-none}"
  [ -z "$hits" ] || found=1
}
scan "instances of Add/HAdd/Membership/Mul on Set" 'instance[^:=]*:[^=]*(Add|HAdd|Membership|Mul|HMul)[^=]*\bSet\b'
scan "attribute [instance] on Set.add/Set.mul" 'attribute \[[^]]*instance[^]]*\][^=]*Set\.(add|mul)'
scan "notation/macro/syntax for ℕ, +, ∈ or Fin" '(notation|macro|syntax|infixl|infixr|infix)[^=]*"(ℕ|\+|∈|Fin)'
scan "redefinitions of Set.Infinite/Set.Finite/Fin" '^\s*(protected )?(def|abbrev|structure) (Set\.)?(Infinite|Finite|Fin)\b'
[ $found -eq 0 ] && echo "FC UTIL SCAN: PASS (no hit)" || { echo "FC UTIL SCAN: FAIL (read the hits)"; exit 1; }
