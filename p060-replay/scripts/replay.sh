#!/bin/bash
# End-to-end replay of Mira Leung's Lean disproof of Erdős #60 against the Formal Conjectures
# statement, on macOS, with the build isolated by sandbox-exec.
#
# usage: scripts/replay.sh <empty work folder, e.g. ./build.noindex>
# needs: git, curl, python3, elan with leanprover/lean4:v4.35.0-rc2 installed
#        (elan toolchain install leanprover/lean4:v4.35.0-rc2), about 8 GB of disk.
# On Linux, drop the sandbox wrapper (or use a container) and run the same lake commands.
set -u -o pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
# The sandbox may write only inside $ROOT/sb (WORK). Logs and the FC statement stay outside it,
# so nothing run inside the sandbox can alter the evidence this script reports.
mkdir -p "$1"; ROOT="$(cd "$1" && pwd)"
[ -z "$(ls -A "$ROOT")" ] || { echo "work folder must be empty: $ROOT"; exit 1; }
export WORK="$ROOT/sb"; LOGS="$ROOT/logs"; mkdir -p "$WORK" "$LOGS"
LEUNG_REPO=https://github.com/miraleung/formal-conjectures-proofs.git
LEUNG_COMMIT=1c0bc1e398939d7f6bb512efbb0c844a60a33041
LEUNG_TREE=0930872ce390397d5ebade48c0a206db2b8ecfb5   # git tree of erdos-60/ at LEUNG_COMMIT
FC_COMMIT=384a0d0e79b08027ae992a3feda8fa75c794806a
RUN="$REPO/sandbox/run.sh"
GIT="env -i PATH=/usr/bin:/bin HOME=$ROOT GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0 git -c core.hooksPath=/dev/null -c core.fsmonitor=false"
say() { echo; echo "##### $*  [$(date -u +%FT%TZ)]"; }

say "1. fetch Leung's sources at the pinned commit (sparse: erdos-60 only)"
$GIT clone -q --filter=blob:none --no-checkout --sparse "$LEUNG_REPO" "$WORK/src" || exit 1
(cd "$WORK/src" && $GIT sparse-checkout set erdos-60 && $GIT checkout -q "$LEUNG_COMMIT") || exit 1
cd "$WORK/src" || exit 1
[ "$($GIT rev-parse HEAD)" = "$LEUNG_COMMIT" ] && [ "$($GIT rev-parse HEAD:erdos-60)" = "$LEUNG_TREE" ] \
  && echo "commit $LEUNG_COMMIT, erdos-60 tree $LEUNG_TREE: OK" || { echo "pin mismatch"; exit 1; }
(cd erdos-60 && shasum -a 256 -c <(/usr/bin/grep -v '^#' "$REPO/logs/source-sha256.txt") > "$LOGS/source-sha256.check") \
  || { echo "source hash mismatch"; /usr/bin/grep -v ': OK$' "$LOGS/source-sha256.check"; exit 1; }
echo "$(/usr/bin/grep -c ': OK$' "$LOGS/source-sha256.check") files match logs/source-sha256.txt"
# keep a hash-checked copy of the manifest outside the sandbox-writable area, before any sandboxed code runs
/bin/cp "$WORK/src/erdos-60/lake-manifest.json" "$ROOT/lake-manifest.json" || exit 1

say "2. static audit (no code run)"
"$REPO/scripts/audit_sources.sh" "$WORK/src/erdos-60" | tee "$LOGS/audit.txt" || { echo "audit failed"; exit 1; }

say "3. statement checks against Formal Conjectures @ ${FC_COMMIT:0:7}"
curl -fsSL "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/$FC_COMMIT/FormalConjectures/ErdosProblems/60.lean" \
  -o "$ROOT/fc60.lean" || exit 1
python3 -I "$REPO/scripts/check_statement.py" "$WORK/src/erdos-60" "$ROOT/fc60.lean" | tee "$LOGS/statement.txt" \
  || { echo "statement check failed"; exit 1; }
python3 -I "$REPO/scripts/compare_mathlib_defs.py" | tee "$LOGS/mathlib-defs.txt" || { echo "Mathlib definition check failed"; exit 1; }

say "4. fetch Mathlib v4.35.0-rc2 and its official build cache (sandbox: network on, writes only in WORK)"
"$RUN" fetch-online.sb lake exe cache get > "$LOGS/fetch.log" 2>&1 || { tail "$LOGS/fetch.log"; exit 1; }
tail -2 "$LOGS/fetch.log" | tr '\r' '\n' | tail -2
# read package HEADs inside the offline sandbox (home reads denied even through symlinks),
# accept only 40-hex commit ids, and require each to equal its rev in lake-manifest.json
"$RUN" build-offline.sb /bin/bash -c 'for d in .lake/packages/*; do printf "%s %s\n" "$(basename "$d")" "$(head -c 41 "$d/.git/HEAD")"; done' \
  > "$LOGS/packages.raw" 2>&1 || { echo "package read failed"; exit 1; }
python3 -I - "$LOGS/packages.raw" "$ROOT/lake-manifest.json" > "$LOGS/packages.txt" <<'PY' || { cat "$LOGS/packages.txt"; exit 1; }
import json, re, sys
raw = open(sys.argv[1]).read().split("\n")
man = {p["name"]: p.get("rev") for p in json.load(open(sys.argv[2]))["packages"]}
bad = 0
for line in raw:
    if not line.strip():
        continue
    m = re.fullmatch(r"([A-Za-z0-9_.-]+) ([0-9a-f]{40})", line.strip())
    if not m:
        print("REJECTED malformed package line (not logged)"); bad = 1; continue
    name, rev = m.groups()
    ok = man.get(name) == rev
    print(f"{name} {rev} {'matches manifest' if ok else 'MISMATCH with manifest'}")
    bad |= not ok
seen = {l.split()[0] for l in raw if re.fullmatch(r"[A-Za-z0-9_.-]+ [0-9a-f]{40}", l.strip())}
if not seen or seen != set(man):
    print(f"PACKAGE SET MISMATCH: reported {sorted(seen)}, manifest {sorted(man)}"); bad = 1
sys.exit(bad)
PY
cat "$LOGS/packages.txt"; rm -f "$LOGS/packages.raw"

say "5. build (sandbox: no network, writes only in WORK; 2 Lean threads, nice 10)"
start=$(date +%s)
"$RUN" build-offline.sb lake build Erdos60 Solution Challenge > "$LOGS/build.log" 2>&1; rc=$?
echo "lake build exit=$rc, wall $(( $(date +%s) - start )) s"; tail -2 "$LOGS/build.log"
[ $rc -eq 0 ] || exit 1

say "6. bridge, axioms, negative controls, leanchecker (same offline sandbox)"
rm -rf "$WORK/ours" "$WORK/out"; mkdir -p "$WORK/ours"; cp -R "$REPO/lean" "$REPO/scripts" "$WORK/ours/"
start=$(date +%s)
"$RUN" build-offline.sb /bin/bash "$WORK/ours/scripts/check_lean.sh" "$WORK/ours/lean" "$WORK/out" \
  > "$LOGS/check_lean.log" 2>&1; rc=$?
/usr/bin/grep -E "^(===|AXIOMS|CONTROL|ALL|SOME|'|exit=|replaying|Build)" "$LOGS/check_lean.log"
echo "check_lean exit=$rc, wall $(( $(date +%s) - start )) s"
exit $rc
