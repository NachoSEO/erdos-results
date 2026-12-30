#!/bin/bash
# End-to-end replay of Mira Leung's Lean proof of Erdős #1199 against the Formal Conjectures
# statement, on macOS, with the build isolated by sandbox-exec.
#
# Steps 1-6 replay Leung's project on his own pins (Lean v4.35.0-rc2, Mathlib 0653561); step 7 rebuilds
# the same sources on Formal Conjectures' pins (Lean v4.36.0, Mathlib fc4f59e).
# usage: scripts/replay.sh <empty work folder inside your home folder, e.g. ./build.noindex>
# needs: git, curl, python3, elan with leanprover/lean4:v4.35.0-rc2 and leanprover/lean4:v4.36.0
#        installed (elan toolchain install ...), about 8 GB of disk for steps 1-6 and about 8 GB more
#        for step 7.
# The git clones and the raw-file downloads run outside the sandbox; they run no fetched code (git
# hooks off, no global git config; downloaded files are only hashed, diffed or read as data by
# python3 -I). Everything that runs Lean or Lake runs inside the sandbox.
# On Linux, drop the sandbox wrapper (or use a container) and run the same lake commands.
set -u -o pipefail
unset LEAN_TC PROJ   # steps 1-6 use run.sh defaults (Leung's pins); step 7 sets both
REPO="$(cd "$(dirname "$0")/.." && pwd)"
# The sandbox may write only inside $ROOT/sb (WORK). Logs, the FC statement and the scans stay
# outside it, so nothing run inside the sandbox can alter the evidence this script reports.
mkdir -p "$1"; ROOT="$(cd "$1" && pwd)"
[ -z "$(ls -A "$ROOT")" ] || { echo "work folder must be empty: $ROOT"; exit 1; }
export WORK="$ROOT/sb"; LOGS="$ROOT/logs"; mkdir -p "$WORK" "$LOGS"
LEUNG_REPO=https://github.com/miraleung/formal-conjectures-proofs.git
LEUNG_COMMIT=fe89b6601e7a779f9a0a9832644ef2b1dbdcad17
LEUNG_TREE=3048b5431d93ead1eff6c35c90175bbdc27f90c9   # git tree of erdos-1199/ at LEUNG_COMMIT
FC_COMMIT=384a0d0e79b08027ae992a3feda8fa75c794806a
FC_MATHLIB=fc4f59e577feb1a4956671bc04ac18aaaf8cd842   # Mathlib in FC's lake-manifest.json at FC_COMMIT (tag v4.36.0)
FC_LEAN=v4.36.0                                       # FC's lean-toolchain at FC_COMMIT
ML_MANIFEST_SHA=11887e45895bc6c521059db7957e78e9fd7aec1884e8c931db4a42be6c1af9b5  # Mathlib's lake-manifest.json at FC_MATHLIB
RUN="$REPO/sandbox/run.sh"
GIT="env -i PATH=/usr/bin:/bin HOME=$ROOT GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0 git -c core.hooksPath=/dev/null -c core.fsmonitor=false"
say() { echo; echo "##### $*  [$(date -u +%FT%TZ)]"; }

say "1. fetch Leung's sources at the pinned commit (sparse: erdos-1199 only)"
$GIT clone -q --filter=blob:none --no-checkout --sparse "$LEUNG_REPO" "$WORK/src" || exit 1
(cd "$WORK/src" && $GIT sparse-checkout set erdos-1199 && $GIT checkout -q "$LEUNG_COMMIT") || exit 1
cd "$WORK/src" || exit 1
[ "$($GIT rev-parse HEAD)" = "$LEUNG_COMMIT" ] && [ "$($GIT rev-parse HEAD:erdos-1199)" = "$LEUNG_TREE" ] \
  && echo "commit $LEUNG_COMMIT, erdos-1199 tree $LEUNG_TREE: OK" || { echo "pin mismatch"; exit 1; }
(cd erdos-1199 && shasum -a 256 -c <(/usr/bin/grep -v '^#' "$REPO/logs/source-sha256.txt") > "$LOGS/source-sha256.check") \
  || { echo "source hash mismatch"; /usr/bin/grep -v ': OK$' "$LOGS/source-sha256.check"; exit 1; }
echo "$(/usr/bin/grep -c ': OK$' "$LOGS/source-sha256.check") files match logs/source-sha256.txt"

say "2. static audit (no code run), and the audit's own negative control"
"$REPO/scripts/audit_sources.sh" "$WORK/src/erdos-1199" | tee "$LOGS/audit.txt" || { echo "audit failed"; exit 1; }
"$REPO/scripts/audit_selftest.sh" "$ROOT/tmp/audit-selftest" > "$LOGS/audit-selftest.txt" 2>&1 \
  || { echo "audit self-test failed"; tail -5 "$LOGS/audit-selftest.txt"; exit 1; }
tail -1 "$LOGS/audit-selftest.txt"

say "3. statement checks against Formal Conjectures @ ${FC_COMMIT:0:7}"
curl -fsSL "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/$FC_COMMIT/FormalConjectures/ErdosProblems/1199.lean" \
  -o "$ROOT/fc1199.lean" || exit 1
python3 -I "$REPO/scripts/check_statement.py" "$WORK/src/erdos-1199" "$ROOT/fc1199.lean" | tee "$LOGS/statement.txt" \
  || { echo "statement check failed"; exit 1; }
python3 -I "$REPO/scripts/compare_mathlib_defs.py" | tee "$LOGS/mathlib-defs.txt" || { echo "Mathlib definition check failed"; exit 1; }
"$REPO/scripts/scan_fc_util.sh" "$ROOT/fcscan" "$FC_COMMIT" | tee "$LOGS/fc-util-scan.txt" || { echo "FC util scan failed"; exit 1; }

say "4a. sandbox self-test: the profiles block reads and writes outside WORK, apps, pasteboard, network"
"$REPO/scripts/sandbox_selftest.sh" "$ROOT/sandbox-selftest" > "$LOGS/sandbox-selftest.txt" 2>&1 \
  || { echo "sandbox self-test failed"; cat "$LOGS/sandbox-selftest.txt"; exit 1; }
tail -1 "$LOGS/sandbox-selftest.txt"

say "4b. fetch Mathlib v4.35.0-rc2 and its official build cache (sandbox: network on, writes only in WORK)"
"$RUN" fetch-online.sb lake exe cache get > "$LOGS/fetch.log" 2>&1 || { tail "$LOGS/fetch.log"; exit 1; }
tail -2 "$LOGS/fetch.log" | tr '\r' '\n' | tail -2
(cd "$WORK/src/erdos-1199" && for d in .lake/packages/*; do echo "$(basename "$d") $(/bin/cat "$d/.git/HEAD")"; done) \
  | tee "$LOGS/packages.txt"

say "5. build (sandbox: no network, writes only in WORK; 2 Lean threads, nice 10)"
start=$(date +%s)
"$RUN" build-offline.sb lake build Erdos1199 Solution Challenge > "$LOGS/build.log" 2>&1; rc=$?
echo "lake build exit=$rc, wall $(( $(date +%s) - start )) s"; tail -3 "$LOGS/build.log"
[ $rc -eq 0 ] || exit 1

say "6. bridge, axioms, negative controls, leanchecker (same offline sandbox)"
rm -rf "$WORK/ours" "$WORK/out"; mkdir -p "$WORK/ours"; cp -R "$REPO/lean" "$REPO/scripts" "$WORK/ours/"
start=$(date +%s)
"$RUN" build-offline.sb /bin/bash "$WORK/ours/scripts/check_lean.sh" "$WORK/ours/lean" "$WORK/out" \
  > "$LOGS/check_lean.log" 2>&1; rc=$?
/usr/bin/grep -E "^(===|AXIOMS|CONTROL|ALL|SOME|'|exit=|replaying|Build)" "$LOGS/check_lean.log"
echo "check_lean exit=$rc, wall $(( $(date +%s) - start )) s"
[ $rc -eq 0 ] || exit 1

say "7a. FC-pin project: FC's own pins, and a copy of Leung's project moved to them"
FCRAW="https://raw.githubusercontent.com/google-deepmind/formal-conjectures/$FC_COMMIT"
curl -fsSL "$FCRAW/lean-toolchain" -o "$ROOT/fc-lean-toolchain" || exit 1
curl -fsSL "$FCRAW/lake-manifest.json" -o "$ROOT/fc-lake-manifest.json" || exit 1
curl -fsSL "https://raw.githubusercontent.com/leanprover-community/mathlib4/$FC_MATHLIB/lake-manifest.json" \
  -o "$ROOT/mathlib-manifest.json" || exit 1
{
  echo "FC @ ${FC_COMMIT:0:7} lean-toolchain: $(cat "$ROOT/fc-lean-toolchain")"
  python3 -I -c 'import json,sys; m=[p for p in json.load(open(sys.argv[1]))["packages"] if p["name"]=="mathlib"][0]; print("FC @ '"${FC_COMMIT:0:7}"' Mathlib:", m["rev"], m.get("inputRev"))' \
    "$ROOT/fc-lake-manifest.json"
  echo "Mathlib @ ${FC_MATHLIB:0:7} lake-manifest.json sha256: $(shasum -a 256 "$ROOT/mathlib-manifest.json" | cut -d' ' -f1)"
} | tee "$LOGS/fcpin-pins.txt"
/usr/bin/grep -qx "FC @ ${FC_COMMIT:0:7} lean-toolchain: leanprover/lean4:$FC_LEAN" "$LOGS/fcpin-pins.txt" \
  && /usr/bin/grep -qx "FC @ ${FC_COMMIT:0:7} Mathlib: $FC_MATHLIB $FC_LEAN" "$LOGS/fcpin-pins.txt" \
  && /usr/bin/grep -qx "Mathlib @ ${FC_MATHLIB:0:7} lake-manifest.json sha256: $ML_MANIFEST_SHA" "$LOGS/fcpin-pins.txt" \
  && echo "FC pins: OK" || { echo "FC pins do not match"; exit 1; }
"$REPO/scripts/make_fcpin_project.sh" "$WORK/src/erdos-1199" "$ROOT/mathlib-manifest.json" "$FC_MATHLIB" \
  "$WORK/fcpin" "$ROOT/fcpin-expected-packages.txt" | tee "$LOGS/fcpin-project.txt" || { echo "FC-pin project failed"; exit 1; }

say "7b. fetch Mathlib ${FC_MATHLIB:0:7} and its official build cache (sandbox: network on, writes only in WORK)"
export LEAN_TC="$FC_LEAN" PROJ="$WORK/fcpin"
"$RUN" fetch-online.sb lake exe cache get > "$LOGS/fcpin-fetch.log" 2>&1 || { tail "$LOGS/fcpin-fetch.log"; exit 1; }
tail -2 "$LOGS/fcpin-fetch.log" | tr '\r' '\n' | tail -2
(cd "$WORK/fcpin" && for d in .lake/packages/*; do echo "$(basename "$d") $(/bin/cat "$d/.git/HEAD")"; done) \
  | tee "$LOGS/fcpin-packages.txt"
diff <(LC_ALL=C sort "$ROOT/fcpin-expected-packages.txt") <(LC_ALL=C sort "$LOGS/fcpin-packages.txt") \
  && echo "packages match Mathlib's manifest at ${FC_MATHLIB:0:7}: OK" || { echo "package pins differ"; exit 1; }

say "7c. build on FC's pins (sandbox: no network, writes only in WORK; 2 Lean threads, nice 10)"
start=$(date +%s)
"$RUN" build-offline.sb lake build Erdos1199 Solution Challenge > "$LOGS/fcpin-build.log" 2>&1; rc=$?
echo "lake build exit=$rc, wall $(( $(date +%s) - start )) s"; tail -3 "$LOGS/fcpin-build.log"
[ $rc -eq 0 ] || exit 1

say "7d. bridge, axioms, negative controls, leanchecker one module at a time, on FC's pins"
rm -rf "$WORK/ours-fcpin" "$WORK/out-fcpin"; mkdir -p "$WORK/ours-fcpin"; cp -R "$REPO/lean" "$REPO/scripts" "$WORK/ours-fcpin/"
start=$(date +%s); touch "$ROOT/crash-marker"
"$RUN" build-offline.sb /bin/bash "$WORK/ours-fcpin/scripts/check_lean.sh" "$WORK/ours-fcpin/lean" "$WORK/out-fcpin" per-module \
  > "$LOGS/fcpin-check_lean.log" 2>&1; rc=$?
/usr/bin/grep -E "^(===|AXIOMS|CONTROL|LEANCHECKER|ALL|SOME|'|exit=|replaying|stack|Build)" "$LOGS/fcpin-check_lean.log"
echo "check_lean (FC pins) exit=$rc, wall $(( $(date +%s) - start )) s"
# informational: what macOS recorded about any leanchecker crash in this step (symbols only)
python3 -I "$REPO/scripts/summarize_crashes.py" "$HOME/Library/Logs/DiagnosticReports" "$ROOT/crash-marker" \
  | tee "$LOGS/fcpin-leanchecker-crashes.txt"
exit $rc
