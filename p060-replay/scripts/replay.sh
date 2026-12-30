#!/bin/bash
# End-to-end replay of Mira Leung's Lean disproof of Erdős #60 against the Formal Conjectures
# statement, on macOS, with the build isolated by sandbox-exec.
#
# usage: scripts/replay.sh <empty work folder, e.g. ./build.noindex>
# needs: git, curl, python3, elan with leanprover/lean4:v4.35.0-rc2 installed
#        (elan toolchain install leanprover/lean4:v4.35.0-rc2), about 8 GB of disk.
# On Linux, drop the sandbox wrapper (or use a container) and run the same lake commands.
set -u
REPO="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$1"; export WORK="$(cd "$1" && pwd)"
mkdir -p "$WORK/logs"
LEUNG_REPO=https://github.com/miraleung/formal-conjectures-proofs.git
LEUNG_COMMIT=1c0bc1e398939d7f6bb512efbb0c844a60a33041
LEUNG_TREE=0930872ce390397d5ebade48c0a206db2b8ecfb5   # git tree of erdos-60/ at LEUNG_COMMIT
FC_COMMIT=384a0d0e79b08027ae992a3feda8fa75c794806a
RUN="$REPO/sandbox/run.sh"
GIT="env -i PATH=/usr/bin:/bin HOME=$WORK GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git"
say() { echo; echo "##### $*  [$(date -u +%FT%TZ)]"; }

say "1. fetch Leung's sources at the pinned commit (sparse: erdos-60 only)"
if [ ! -d "$WORK/src" ]; then
  $GIT clone -q --filter=blob:none --no-checkout --sparse "$LEUNG_REPO" "$WORK/src" || exit 1
  (cd "$WORK/src" && $GIT sparse-checkout set erdos-60 && $GIT checkout -q "$LEUNG_COMMIT") || exit 1
fi
cd "$WORK/src" || exit 1
[ "$(git rev-parse HEAD)" = "$LEUNG_COMMIT" ] && [ "$(git rev-parse HEAD:erdos-60)" = "$LEUNG_TREE" ] \
  && echo "commit $LEUNG_COMMIT, erdos-60 tree $LEUNG_TREE: OK" || { echo "pin mismatch"; exit 1; }
(cd erdos-60 && shasum -a 256 -c <(/usr/bin/grep -v '^#' "$REPO/logs/source-sha256.txt") | /usr/bin/grep -c ': OK$' \
  | sed 's/$/ files match logs\/source-sha256.txt/')

say "2. static audit (no code run)"
"$REPO/scripts/audit_sources.sh" "$WORK/src/erdos-60" | tee "$WORK/logs/audit.txt"

say "3. statement checks against Formal Conjectures @ ${FC_COMMIT:0:7}"
curl -fsSL "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/$FC_COMMIT/FormalConjectures/ErdosProblems/60.lean" \
  -o "$WORK/fc60.lean" || exit 1
python3 -I "$REPO/scripts/check_statement.py" "$WORK/src/erdos-60" "$WORK/fc60.lean" | tee "$WORK/logs/statement.txt"
python3 -I "$REPO/scripts/compare_mathlib_defs.py" | tee "$WORK/logs/mathlib-defs.txt"

say "4. fetch Mathlib v4.35.0-rc2 and its official build cache (sandbox: network on, writes only in WORK)"
"$RUN" fetch-online.sb lake exe cache get > "$WORK/logs/fetch.log" 2>&1 || { tail "$WORK/logs/fetch.log"; exit 1; }
tail -2 "$WORK/logs/fetch.log" | tr '\r' '\n' | tail -2
(cd "$WORK/src/erdos-60" && for d in .lake/packages/*; do echo "$(basename "$d") $(git -C "$d" rev-parse HEAD)"; done) \
  | tee "$WORK/logs/packages.txt"

say "5. build (sandbox: no network, writes only in WORK; 2 Lean threads, nice 10)"
start=$(date +%s)
"$RUN" build-offline.sb lake build Erdos60 Solution Challenge > "$WORK/logs/build.log" 2>&1; rc=$?
echo "lake build exit=$rc, wall $(( $(date +%s) - start )) s"; tail -2 "$WORK/logs/build.log"
[ $rc -eq 0 ] || exit 1

say "6. bridge, axioms, negative controls, leanchecker (same offline sandbox)"
rm -rf "$WORK/ours" "$WORK/out"; mkdir -p "$WORK/ours"; cp -R "$REPO/lean" "$REPO/scripts" "$WORK/ours/"
start=$(date +%s)
"$RUN" build-offline.sb /bin/bash "$WORK/ours/scripts/check_lean.sh" "$WORK/ours/lean" "$WORK/out" \
  > "$WORK/logs/check_lean.log" 2>&1; rc=$?
/usr/bin/grep -E "^(===|AXIOMS|CONTROL|ALL|SOME|'|exit=|replaying|Build)" "$WORK/logs/check_lean.log"
echo "check_lean exit=$rc, wall $(( $(date +%s) - start )) s"
exit $rc
