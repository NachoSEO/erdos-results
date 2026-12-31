#!/bin/bash
# Recheck on the work folder of an earlier scripts/replay.sh run (used on 31 Dec 2026): hardened sandbox self-test, statement checks, fcpin Lean checks, source hashes.
set -u -o pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$(cd "${1:?usage: recheck.sh <work folder of an earlier replay.sh run>}" && pwd)"
export WORK="$ROOT/sb"; LOGS="$ROOT/logs"; PIN="$ROOT/pinned"; RUN="$REPO/sandbox/run.sh"
fail=0
say() { echo; echo "##### $*  [$(date -u +%FT%TZ)]"; }
say "R1. sandbox self-test with the hardened run.sh and profiles (terminal detach, no /dev/tty*)"
rm -rf "$ROOT/sandbox-selftest-2"
LEAN_TC=v4.33.1 "$REPO/scripts/sandbox_selftest.sh" "$ROOT/sandbox-selftest-2" > "$LOGS/sandbox-selftest.txt" 2>&1 || fail=1
grep -c '^PASS' "$LOGS/sandbox-selftest.txt" | sed 's/^/PASS lines: /'; grep '^FAIL' "$LOGS/sandbox-selftest.txt"; tail -1 "$LOGS/sandbox-selftest.txt"
say "R2. statement checks (text only)"
python3 -I "$REPO/scripts/check_statement.py" "$ROOT/fcmain-143.lean" "$ROOT/fc9097-143.lean" "$WORK/src/dd" "$WORK/src/lts" > "$LOGS/statement.txt" 2>&1 || fail=1
tail -1 "$LOGS/statement.txt"
say "R3. our Lean on FC's pins (fcpin), offline sandbox, after renaming the two unused binders in FcPin143.lean"
rm -rf "$WORK/ours" "$WORK/out-fcpin"; mkdir -p "$WORK/ours"; cp -R "$REPO/lean" "$REPO/scripts" "$WORK/ours/" || exit 1
rm -f "$LOGS"/lean-fcpin-*.out.txt
start=$(date +%s)
PROJ="$WORK/src/fcmain" LEAN_TC=v4.36.0 "$RUN" build-offline.sb /bin/bash "$WORK/ours/scripts/check_lean.sh" fcpin \
  "$WORK/ours/lean" "$WORK/out-fcpin" "$WORK/lts/olean" > "$LOGS/check_lean-fcpin.log" 2>&1; rc=$?
/usr/bin/grep -E "^(===|AXIOMS|CONTROL|LEANCHECKER|ALL|SOME|exit=|stack|  !!)" "$LOGS/check_lean-fcpin.log"
echo "check_lean fcpin exit=$rc, wall $(( $(date +%s) - start )) s"; [ $rc -eq 0 ] || fail=1
for f in "$WORK/out-fcpin"/*.out; do [ -f "$f" ] && cp "$f" "$LOGS/lean-fcpin-$(basename "$f" .out).out.txt"; done
say "R4. the sources are unchanged (sha256, no git)"
for p in lts dd fc9097 fcmain; do
  (cd "$WORK/src/$p" && shasum -a 256 -c "$PIN/$p.sha256" > "$LOGS/$p-after.check" 2>&1) \
    && echo "$p: $(/usr/bin/grep -c ': OK$' "$LOGS/$p-after.check") files unchanged" || { echo "$p: CHANGED"; fail=1; }
done
cmp -s "$WORK/src/lts/proofs/Erdos143.erdos_143.parts.i.lean" "$WORK/lts/src/LtsOne.lean" && cmp -s "$WORK/src/lts/proofs/Erdos143.erdos_143.parts.ii.lean" "$WORK/lts/src/LtsTwo.lean" \
  && echo "LtsOne.lean, LtsTwo.lean: byte-identical to the pinned LtS files" || { echo "LtS module copies CHANGED"; fail=1; }
echo; [ $fail -eq 0 ] && echo "RECHECK: ALL CHECKS PASS" || echo "RECHECK: SOME CHECK FAILED"
exit $fail
