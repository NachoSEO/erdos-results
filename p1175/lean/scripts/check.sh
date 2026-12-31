#!/bin/bash
# usage: scripts/check.sh [formal-conjectures clone] (default: ~/Workspace/erdos/refs/formal-conjectures)
# Runs every check and writes the logs to lean/logs/ (outside the sandbox's writable folder):
#   1. statement check against FC 384a0d0 (outside the sandbox, python3 -I, git read-only);
#   2. source audit (outside the sandbox, python3 -I);
#   3. inside the offline sandbox: fresh build, axioms, controls, leanchecker (checks/check_lean.sh).
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd -P)"
WORK="$(cd "$HERE/../lean.noindex" && pwd -P)"
FC="${1:-$HOME/Workspace/erdos/refs/formal-conjectures}"
LOGS="$HERE/logs"; mkdir -p "$LOGS"
fail=0
/usr/bin/python3 -I "$HERE/scripts/check_statements.py" "$HERE" "$FC" 384a0d0e79b08027ae992a3feda8fa75c794806a \
  > "$LOGS/statements.txt" 2>&1 || fail=1
/usr/bin/python3 -I "$HERE/scripts/audit_sources.py" "$HERE" > "$LOGS/audit.txt" 2>&1 || fail=1
/usr/bin/rsync -a --delete --exclude '/.lake' --exclude '/sandbox' --exclude '/scripts' \
  --exclude '/README.md' --exclude '/LICENSE' --exclude '/logs' --exclude '/STATUS-LEAN.md' \
  "$HERE/" "$WORK/proj/"
WORK="$WORK" PROJ="$WORK/proj" LEAN_TC=v4.35.0-rc2 "$HERE/sandbox/run.sh" build-offline.sb \
  /bin/bash checks/check_lean.sh > "$LOGS/check-lean.txt" 2>&1 || fail=1
tail -1 "$LOGS/statements.txt"; tail -1 "$LOGS/audit.txt"; tail -1 "$LOGS/check-lean.txt"
[ $fail -eq 0 ] && echo "CHECK: ALL PASS" || echo "CHECK: FAIL"
exit $fail
