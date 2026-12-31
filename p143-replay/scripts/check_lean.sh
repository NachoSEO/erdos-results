#!/bin/bash
# Our Lean checks for the Erdős #143 replay, run inside the offline sandbox from the project folder of
# one environment, with that project's `lake` and `lean` on PATH:
#   dd    : DanDaDaDanDan/lean @ ed285fe, built with `lake build Erdos143` (Lean v4.33.1)
#   lts   : formal-conjectures @ 9097e2f, 143.lean built, LtsOne/LtsTwo compiled into <lts olean dir> (v4.33.1)
#   fcpin : formal-conjectures @ 384a0d0, 143.lean built (Lean v4.36.0)
# usage: check_lean.sh <dd|lts|fcpin> <our lean/ folder> <output folder> <lts olean dir>
# Compiles our files, prints and checks every axiom report, runs the tampered and placeholder controls,
# and replays our modules and the third-party modules through the kernel with leanchecker, one module
# per call. Exit 0 only if every check passes.
set -u
ENV="$1"; OURS="$2"; OUT="$3"; LTSO="$4"
mkdir -p "$OUT/olean"
export LEAN_PATH="$OUT/olean:$LTSO"   # `lake env` puts the project's own paths in front of these
fail=0
STD='[propext, Classical.choice, Quot.sound]'
step() { echo; echo "=== $*"; }

case "$ENV" in
  dd)    OURMODS="Reduction143 Bridge143"
         MAIN="Replay143.erdos_143.parts.iii Replay143.erdos_143.parts.i Replay143Reduction.reduction Erdos143.erdos_143_log_sum Erdos143.erdos_143.parts.i"
         NREPORTS=5
         THEIRMODS="Erdos143.Basic Erdos143.AnalyticNT Erdos143.Bipartite Erdos143.Behrend Erdos143.GCDGraphs Erdos143.GCDStructure Erdos143.OverlapBasic Erdos143.OverlapRational Erdos143.RationalProp Erdos143"
         AUTHOR_BUILD="lake build Erdos143" ;;
  lts)   OURMODS="Bridge143LtS"
         MAIN="Replay143.erdos_143.parts.i Replay143.erdos_143.parts.ii OMA.solution OMA.disproof"
         NREPORTS=4
         THEIRMODS="LtsOne LtsTwo FormalConjectures.ErdosProblems.«143»"
         AUTHOR_BUILD="lake build FormalConjectures.ErdosProblems.«143»" ;;
  fcpin) OURMODS="Reduction143 FcPin143"
         MAIN="Replay143Reduction.reduction Replay143.parts_iii_of_kll_theorem1"
         NREPORTS=2
         THEIRMODS="FormalConjectures.ErdosProblems.«143»"
         AUTHOR_BUILD="lake build FormalConjectures.ErdosProblems.«143»" ;;
  *) echo "unknown environment $ENV"; exit 2 ;;
esac

step "$ENV: $AUTHOR_BUILD (already built in step 5; must be up to date and succeed)"
$AUTHOR_BUILD 2>&1 | tail -2; [ "${PIPESTATUS[0]}" -eq 0 ] || fail=1

for m in $OURMODS; do
  step "$ENV: compile our $m.lean"
  lake env lean --root="$OURS" -o "$OUT/olean/$m.olean" -i "$OUT/olean/$m.ilean" "$OURS/$m.lean" > "$OUT/$m.out" 2>&1
  rc=$?; cat "$OUT/$m.out"; echo "exit=$rc"
  [ $rc -eq 0 ] || fail=1
  /usr/bin/grep -qE "(^|: )(error|warning)" "$OUT/$m.out" && { echo "  !! errors or warnings in $m"; fail=1; }
done

step "$ENV: axiom reports (each must be exactly $STD)"
last="${OURMODS##* }"
n_reports=$(/usr/bin/grep -cE "depends on axioms|does not depend on any axioms" "$OUT/$last.out")
main_ok=1
for t in $MAIN; do
  if /usr/bin/grep -qF "'$t' depends on axioms: $STD" "$OUT/$last.out"; then echo "  $t: standard"; else echo "  $t: NOT STANDARD OR MISSING"; main_ok=0; fi
done
if [ "$n_reports" -ne "$NREPORTS" ] || [ $main_ok -ne 1 ] || /usr/bin/grep -qE "sorryAx" "$OUT/$last.out"; then
  echo "AXIOMS: FAIL (reports=$n_reports, expected $NREPORTS)"; fail=1
else echo "AXIOMS: PASS ($NREPORTS/$NREPORTS reports are exactly $STD)"; fi

for f in "$OURS/controls/$ENV"/M*.lean; do
  c=$(basename "$f" .lean)
  step "$ENV: tampered control $c (must be rejected)"
  lake env lean "$f" > "$OUT/$c.out" 2>&1; rc=$?
  head -12 "$OUT/$c.out"; echo "exit=$rc"
  if [ $rc -ne 0 ] && /usr/bin/grep -q "error" "$OUT/$c.out"; then echo "CONTROL $c: PASS (rejected)"; else echo "CONTROL $c: FAIL (accepted)"; fail=1; fi
done
step "$ENV: placeholder control (sorry must show up as sorryAx in every report)"
lake env lean "$OURS/controls/$ENV/P0_sorry_placeholder.lean" > "$OUT/P0.out" 2>&1; rc=$?
cat "$OUT/P0.out"; echo "exit=$rc"
n_p=$(/usr/bin/grep -c "depends on axioms" "$OUT/P0.out"); n_s=$(/usr/bin/grep -c "depends on axioms: .*sorryAx" "$OUT/P0.out")
if [ "$n_p" -ge 1 ] && [ "$n_p" -eq "$n_s" ]; then echo "CONTROL P0: PASS (sorryAx detected in $n_s/$n_p reports)"; else echo "CONTROL P0: FAIL"; fail=1; fi

step "$ENV: leanchecker, kernel replay, one module per call"
[ "$ENV" = fcpin ] && { ulimit -s 65520 || { echo "cannot raise the stack limit"; fail=1; }; echo "stack limit: $(ulimit -s) KB"; }
for m in $THEIRMODS $OURMODS; do
  lake env leanchecker -v "$m" > "$OUT/leanchecker-$m.out" 2>&1; rc=$?
  echo "leanchecker $m: exit=$rc, $(/usr/bin/grep -c '^replaying' "$OUT/leanchecker-$m.out") module(s) replayed: $(/usr/bin/grep '^replaying' "$OUT/leanchecker-$m.out" | sed 's/^replaying //' | tr '\n' ' ')"
  other=$(/usr/bin/grep -v '^replaying' "$OUT/leanchecker-$m.out" | head -5)
  if [ $rc -eq 0 ] && /usr/bin/grep -qx "replaying $m" "$OUT/leanchecker-$m.out" && [ -z "$other" ]; then
    echo "LEANCHECKER $m: PASS"; else echo "LEANCHECKER $m: FAIL $other"; fail=1; fi
done

echo; [ $fail -eq 0 ] && echo "ALL LEAN CHECKS PASS ($ENV)" || echo "SOME LEAN CHECK FAILED ($ENV)"
exit $fail
