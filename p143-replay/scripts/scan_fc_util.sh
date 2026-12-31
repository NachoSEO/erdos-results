#!/bin/bash
# FC's 143.lean imports FormalConjecturesUtil (which imports all of Mathlib and FormalConjecturesForMathlib).
# Our bridges restate the statements in files that import Mathlib (and the replayed modules) but not these
# two libraries. This scan reads FC's sources at both pinned commits and checks that the two libraries declare
# nothing that could change the meaning of the notation the statements use (`Set ℝ`, `Set.Icc/Ioi/Iio`, `∩`,
# `∈`, `ncard`, `liminf`, `atTop`, `Summable`, `∑ᶠ`, `=o[atTop]`, `Real.log`, `|·|`, `/`, `*`, `-`, `ℕ → ℝ`).
# Reads files only; exit 0 only if every pattern has no hit.
# usage: scan_fc_util.sh <FC checkout> [<FC checkout>...]
set -u -o pipefail
found=0
for FC in "$@"; do
  cd "$FC" || exit 2
  FILES=$(find FormalConjecturesForMathlib FormalConjecturesUtil FormalConjecturesForMathlib.lean FormalConjecturesUtil.lean \
    -name '*.lean' -type f | LC_ALL=C sort)
  n=$(echo "$FILES" | /usr/bin/grep -c .)
  echo "$FC: $n Lean files scanned (FormalConjecturesForMathlib, FormalConjecturesUtil)"
  [ "$n" -gt 0 ] || exit 1
  # scan <label> <regex> [<exclude regex>]: `local` attributes and notations never leave their file, and
  # `scoped[NS]` ones apply only where NS is opened; those are excluded here and the scoped ones that the
  # statements' `open Filter Finset` / `open scoped Topology` would activate are scanned separately below.
  scan() {
    local label="$1" regex="$2" exclude="${3:-^$}" hits
    hits=$(/usr/bin/grep -nHE "$regex" $FILES | /usr/bin/grep -vE "$exclude" | head -20)
    printf "  %-62s %s\n" "$label" "${hits:-none}"
    [ -z "$hits" ] || found=1
  }
  scan "instances of arithmetic/order/membership/coercion classes on Set, ℝ or ℕ" \
    'instance[^:=]*:[^=]*\b(Add|HAdd|Sub|HSub|Mul|HMul|Div|HDiv|Inv|Abs|Neg|Membership|Inter|LE|LT|Preorder|PartialOrder|LinearOrder|NatCast|Coe[A-Za-z]*|CoeSort|TopologicalSpace|Norm|SupSet|InfSet)\b[^=]*\b(Set|ℝ|Real|ℕ|Nat)\b'
  scan "attribute [instance]/[default_instance]/[coe] or unif_hint" '(attribute \[[^]]*\b(instance|default_instance|coe)\b|@\[[^]]*\bdefault_instance\b|\bunif_hint\b)' \
    ':[0-9]+:\s*attribute \[local '

  scan "notation/macro/syntax for ∑ᶠ, =o[, |, ∩, ∈, /, ℝ, ℕ, ↦" \
    '(notation|macro|syntax|infixl|infixr|infix|prefix|postfix)[^=]*"(∑ᶠ|=o\[|\||∩|∈|/|ℝ|ℕ|↦)' \
    ':[0-9]+:\s*(local |scoped\[[A-Za-z.]+\] |scoped )'
  # `scoped` declarations (not `open scoped`) in files that open a Filter, Finset or Topology namespace,
  # and `scoped[Filter|Finset|Topology]` anywhere: these would be active in 143.lean and in our copies
  NSFILES=$(/usr/bin/grep -lE '^\s*namespace (Filter|Finset|Topology)\b' $FILES | tr '\n' ' ')
  hits=$( { [ -n "$NSFILES" ] && /usr/bin/grep -nHE '\bscoped\b' $NSFILES | /usr/bin/grep -vE ':[0-9]+:\s*open scoped\b'; \
            /usr/bin/grep -nHE 'scoped\[(Filter|Finset|Topology)\]' $FILES; } | head -20)
  printf "  %-62s %s\n" "scoped declarations in Filter, Finset, Topology" "${hits:-none}  ($(echo $NSFILES | wc -w | tr -d ' ') files open those namespaces)"
  [ -z "$hits" ] || found=1

  scan "macro_rules/elab_rules for terms" '^\s*(macro_rules|elab_rules)\b[^|]*:\s*term'
  scan "redefinitions of the names the statements use" \
    '^\s*(protected |noncomputable |private )*(def|abbrev|structure|class|opaque) (Set\.)?(Icc|Ioi|Iio|ncard|Infinite|Countable|liminf|Summable|finsum|tsum|IsLittleO|atTop|log|Real\.log|Filter\.liminf|Asymptotics\.IsLittleO)\b'
done
[ $found -eq 0 ] && echo "FC UTIL SCAN: PASS (no hit)" || { echo "FC UTIL SCAN: FAIL (read the hits)"; exit 1; }
