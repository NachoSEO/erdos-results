#!/bin/bash
# End-to-end replay for Erdős #143 against the Formal Conjectures (FC) statements, on macOS, with
# every Lean and Lake run isolated by sandbox-exec.
#
#   env "lts"   : FC @ 9097e2f (Lean v4.33.1, Mathlib 0df444a) + the two Left to Solve proof files
#                 for parts (i) and (ii), and our lean/Bridge143LtS.lean.
#   env "dd"    : DanDaDaDanDan/lean @ ed285fe (Lean v4.33.1, Mathlib 0df444a), its 10 Erdos143
#                 modules (KLL Theorem 1 = Erdos143.erdos_143_log_sum), and our lean/Reduction143.lean
#                 and lean/Bridge143.lean (part iii).
#   env "fcpin" : FC main @ 384a0d0 (Lean v4.36.0, Mathlib fc4f59e): FC's own 143.lean, our
#                 lean/Reduction143.lean again and lean/FcPin143.lean.
#
# usage: scripts/replay.sh <empty work folder inside your home folder, e.g. ./build.noindex>
# needs: git, curl, python3, elan with leanprover/lean4:v4.33.1 and leanprover/lean4:v4.36.0 installed
#        (elan toolchain install ...), about 25 GB of disk (three Mathlib build caches).
# The git fetches and raw downloads run outside the sandbox; they run no fetched code (git hooks and
# fsmonitor off, no global or system git config; downloaded files are only hashed, diffed or read as
# data by python3 -I). Everything that runs Lean or Lake runs inside the sandbox.
# On Linux, drop the sandbox wrapper (or use a container) and run the same lake commands.
set -u -o pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
# The sandbox may write only inside $ROOT/sb (WORK). Logs, manifests, hash lists and the FC statement
# files stay outside it, so nothing run inside the sandbox can alter the evidence this script reports.
mkdir -p "$1"; ROOT="$(cd "$1" && pwd)"
[ -z "$(ls -A "$ROOT")" ] || { echo "work folder must be empty: $ROOT"; exit 1; }
export WORK="$ROOT/sb"; LOGS="$ROOT/logs"; PIN="$ROOT/pinned"; mkdir -p "$WORK/src" "$LOGS" "$PIN"
unset PROJ LEAN_TC

LTS_REPO=https://github.com/lefttosolve2/open-math-agents.git
LTS_COMMIT=0d981b55e84d9529c277e16bfe41f38dd23acdd4
LTS_I=proofs/Erdos143.erdos_143.parts.i.lean;   LTS_I_BLOB=7b2beee6f17bd265e5c750a20584b087cf3ba0b1
LTS_II=proofs/Erdos143.erdos_143.parts.ii.lean; LTS_II_BLOB=2033b92e501d2390c3f6fff8a77259cc2a003b33
DD_REPO=https://github.com/DanDaDaDanDan/lean.git
DD_COMMIT=ed285fe0957c0cef90bf8cadfa9912f592c65860
DD_TREE=53ee7c5dfb633bfc82aa9a4f36fd7ee874fc5177      # git tree of Erdos143/ at DD_COMMIT
FC_REPO=https://github.com/google-deepmind/formal-conjectures.git
FC_PIN=9097e2f90e66d2f6244209cb1c07f7120d17ec53       # LtS catalogue pin (data/catalog.json meta.upstreamCommit)
FC_MAIN=384a0d0e79b08027ae992a3feda8fa75c794806a      # FC main, 30 Dec 2026
# git object ids at the two FC commits: Util tree, ForMathlib tree, ErdosProblems/143.lean blob
FC_PIN_OBJS="9658b10b46b11ee635048bb63d48924d4cbcc86f c67eef7a85844a67fa7d988a82b583e31e422d81 bbe8c2643aff5477a6fdf6f439bc50b72b6f9a50"
FC_MAIN_OBJS="e19fe7a0373937f2a94d6faae80f1f50b9db27a9 d62f0c25926f92cb9045a211e69764149657ce33 3337390b1c7c52dd918d83f6159b38b7909c73e1"
RUN="$REPO/sandbox/run.sh"
GIT="env -i PATH=/usr/bin:/bin HOME=$ROOT GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0 git -c core.hooksPath=/dev/null -c core.fsmonitor=false"
say() { echo; echo "##### $*  [$(date -u +%FT%TZ)]"; }
die() { echo "FAILED: $*"; exit 1; }

# fetch <repo url> <commit> <dest> <sparse path>...: one commit, no blobs outside the sparse paths
# (up to 3 attempts, 60 s apart, for GitHub's transient HTTP 429 rate limit; the folder is emptied between them)
fetch() {
  local url="$1" commit="$2" dest="$3" try; shift 3
  for try in 1 2 3; do
    rm -rf "$dest"; mkdir -p "$dest"
    (cd "$dest" && $GIT init -q . && $GIT remote add origin "$url" \
      && $GIT fetch -q --depth 1 --filter=blob:none origin "$commit" \
      && $GIT sparse-checkout set --no-cone "$@" && $GIT checkout -q "$commit") && break
    [ $try -lt 3 ] && { echo "fetch attempt $try failed, retrying in 60 s"; sleep 60; } || return 1
  done
  [ "$(cd "$dest" && $GIT rev-parse HEAD)" = "$commit" ]
}
# hashlist <folder> <out file>: sha256 of every regular file outside .git, before any sandboxed code runs
hashlist() { (cd "$1" && find . -path ./.git -prune -o -type f -print | LC_ALL=C sort | xargs shasum -a 256) > "$2"; }

say "1a. Left to Solve @ ${LTS_COMMIT:0:7}: the two proof files (sparse, shallow)"
fetch "$LTS_REPO" "$LTS_COMMIT" "$WORK/src/lts" "/$LTS_I" "/$LTS_II" /data/catalog.json /LICENSE /NOTICE || die "LtS fetch"
cd "$WORK/src/lts" || exit 1
[ "$($GIT rev-parse "HEAD:$LTS_I")" = "$LTS_I_BLOB" ] && [ "$($GIT rev-parse "HEAD:$LTS_II")" = "$LTS_II_BLOB" ] \
  && echo "commit $LTS_COMMIT, blobs $LTS_I_BLOB (i) and $LTS_II_BLOB (ii): OK" || die "LtS pin mismatch"
shasum -a 256 -c <(/usr/bin/grep -v '^#' "$REPO/logs/source-sha256-lts.txt") > "$LOGS/source-sha256-lts.check" \
  || { /usr/bin/grep -v ': OK$' "$LOGS/source-sha256-lts.check"; die "LtS source hash mismatch"; }
python3 -I -c 'import json,sys; c=json.load(open(sys.argv[1]))["meta"]["upstreamCommit"]; print("LtS catalogue pins FC at", c); sys.exit(c!=sys.argv[2])' \
  data/catalog.json "$FC_PIN" | tee "$LOGS/lts-catalog-pin.txt" || die "LtS catalogue pin is not $FC_PIN"
hashlist "$WORK/src/lts" "$PIN/lts.sha256"

say "1b. DanDaDaDanDan/lean @ ${DD_COMMIT:0:7}: the Erdos143 modules (sparse, shallow)"
fetch "$DD_REPO" "$DD_COMMIT" "$WORK/src/dd" /Erdos143/ /Erdos143.lean /lakefile.toml /lake-manifest.json /lean-toolchain \
  /LICENSE /README.md /ATTRIBUTION.md || die "DD fetch"
cd "$WORK/src/dd" || exit 1
[ "$($GIT rev-parse HEAD:Erdos143)" = "$DD_TREE" ] && echo "commit $DD_COMMIT, Erdos143/ tree $DD_TREE: OK" || die "DD pin mismatch"
shasum -a 256 -c <(/usr/bin/grep -v '^#' "$REPO/logs/source-sha256-dd.txt") > "$LOGS/source-sha256-dd.check" \
  || { /usr/bin/grep -v ': OK$' "$LOGS/source-sha256-dd.check"; die "DD source hash mismatch"; }
hashlist "$WORK/src/dd" "$PIN/dd.sha256"

say "1c. Formal Conjectures @ ${FC_PIN:0:7} (LtS pin) and @ ${FC_MAIN:0:7} (main): Util, ForMathlib, 143.lean"
FC_SPARSE="/FormalConjecturesUtil/ /FormalConjecturesForMathlib/ /FormalConjecturesUtil.lean /FormalConjecturesForMathlib.lean /FormalConjectures/ErdosProblems/143.lean /lakefile.toml /lake-manifest.json /lean-toolchain /LICENSE"
for pair in "fc9097:$FC_PIN:$FC_PIN_OBJS" "fcmain:$FC_MAIN:$FC_MAIN_OBJS"; do
  name="${pair%%:*}"; rest="${pair#*:}"; commit="${rest%%:*}"; objs="${rest#*:}"
  fetch "$FC_REPO" "$commit" "$WORK/src/$name" $FC_SPARSE || die "FC fetch $name"
  got="$(cd "$WORK/src/$name" && $GIT rev-parse HEAD:FormalConjecturesUtil HEAD:FormalConjecturesForMathlib "HEAD:FormalConjectures/ErdosProblems/143.lean" | tr '\n' ' ')"
  [ "$got" = "$objs " ] && echo "$name: commit $commit, Util/ForMathlib trees and 143.lean blob: OK" || die "FC pin mismatch ($name)"
  hashlist "$WORK/src/$name" "$PIN/$name.sha256"
  cp "$WORK/src/$name/FormalConjectures/ErdosProblems/143.lean" "$ROOT/$name-143.lean" || exit 1
done
# hash-checked copies of the manifests, outside the sandbox-writable area, before any sandboxed code runs
for p in lts dd fc9097 fcmain; do [ -f "$WORK/src/$p/lake-manifest.json" ] && cp "$WORK/src/$p/lake-manifest.json" "$PIN/$p-lake-manifest.json"; done
cat "$WORK/src/dd/lean-toolchain" "$WORK/src/fc9097/lean-toolchain" "$WORK/src/fcmain/lean-toolchain" | tee "$LOGS/toolchains.txt"

say "2. static audit (no code run) of the third-party sources, and the audit's own negative control"
{
  echo "=== Left to Solve proof files"
  "$REPO/scripts/audit_sources.sh" "$WORK/src/lts/proofs" "$ROOT/audit/lts" 'Mathlib|FormalConjectures\.ErdosProblems\.«143»' none \
    "${LTS_I#proofs/}" "${LTS_II#proofs/}" || exit 1
  echo; echo "=== DanDaDaDanDan Erdos143 modules"
  (cd "$WORK/src/dd" && "$REPO/scripts/audit_sources.sh" . "$ROOT/audit/dd" 'Mathlib(\..+)?|Erdos143(\..+)?' toml \
    Erdos143.lean $(ls Erdos143/*.lean)) || exit 1
} > "$LOGS/audit.txt" 2>&1 || { cat "$LOGS/audit.txt"; die "audit"; }
/usr/bin/grep -E '^(===|Lean files|AUDIT)' "$LOGS/audit.txt"
"$REPO/scripts/audit_selftest.sh" "$ROOT/tmp/audit-selftest" > "$LOGS/audit-selftest.txt" 2>&1 \
  || { tail -5 "$LOGS/audit-selftest.txt"; die "audit self-test"; }
tail -1 "$LOGS/audit-selftest.txt"
"$REPO/scripts/scan_fc_util.sh" "$WORK/src/fc9097" "$WORK/src/fcmain" > "$LOGS/fc-util-scan.txt" 2>&1 \
  || { cat "$LOGS/fc-util-scan.txt"; die "FC util scan"; }
tail -1 "$LOGS/fc-util-scan.txt"

say "3. statement checks (text only): our copies against FC main, FC main against the LtS pin, DD's definitions"
python3 -I "$REPO/scripts/check_statement.py" "$ROOT/fcmain-143.lean" "$ROOT/fc9097-143.lean" "$WORK/src/dd" "$WORK/src/lts" \
  > "$LOGS/statement.txt" 2>&1 || { cat "$LOGS/statement.txt"; die "statement check"; }
/usr/bin/grep -E '^(FAIL|STATEMENT)' "$LOGS/statement.txt"

say "4a. sandbox self-test: the profiles block reads and writes outside WORK, apps, pasteboard, network"
LEAN_TC=v4.33.1 "$REPO/scripts/sandbox_selftest.sh" "$ROOT/sandbox-selftest" > "$LOGS/sandbox-selftest.txt" 2>&1 \
  || { cat "$LOGS/sandbox-selftest.txt"; die "sandbox self-test"; }
tail -1 "$LOGS/sandbox-selftest.txt"

# check_packages <project> <toolchain>: read package HEADs inside the offline sandbox (home reads denied even
# through symlinks), accept only 40-hex commit ids, and require each to equal its rev in the pinned manifest
check_packages() {
  local p="$1"
  PROJ="$WORK/src/$p" LEAN_TC="$2" "$RUN" build-offline.sb /bin/bash -c \
    'for d in .lake/packages/*; do printf "%s %s\n" "$(basename "$d")" "$(head -c 41 "$d/.git/HEAD")"; done' \
    > "$LOGS/$p-packages.raw" 2>&1 || { echo "package read failed"; return 1; }
  python3 -I - "$LOGS/$p-packages.raw" "$PIN/$p-lake-manifest.json" > "$LOGS/$p-packages.txt" <<'PY' || { cat "$LOGS/$p-packages.txt"; return 1; }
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
  rm -f "$LOGS/$p-packages.raw"; cat "$LOGS/$p-packages.txt"
}

say "4b. fetch Mathlib and the other pinned packages with Mathlib's official build cache (sandbox: network on, writes only in WORK)"
for pt in fc9097:v4.33.1 dd:v4.33.1 fcmain:v4.36.0; do
  p="${pt%%:*}"; tc="${pt#*:}"
  echo "--- $p ($tc)"
  PROJ="$WORK/src/$p" LEAN_TC="$tc" "$RUN" fetch-online.sb lake exe cache get > "$LOGS/$p-fetch.log" 2>&1 || { tail "$LOGS/$p-fetch.log"; die "cache get $p"; }
  tail -2 "$LOGS/$p-fetch.log" | tr '\r' '\n' | tail -1
  check_packages "$p" "$tc" || die "package pins $p"
done

say "5. builds (sandbox: no network, writes only in WORK; 2 Lean threads, nice 10)"
build() {  # build <project> <toolchain> <log> <command...>
  local p="$1" tc="$2" log="$3" start rc; shift 3
  start=$(date +%s)
  PROJ="$WORK/src/$p" LEAN_TC="$tc" "$RUN" build-offline.sb "$@" > "$LOGS/$log" 2>&1; rc=$?
  echo "$log: exit=$rc, wall $(( $(date +%s) - start )) s"; tail -2 "$LOGS/$log"
  return $rc
}
build fc9097 v4.33.1 fc9097-build.log lake build "FormalConjectures.ErdosProblems.«143»" || die "build FC @ ${FC_PIN:0:7}"
# the two LtS files, byte for byte, as modules LtsOne and LtsTwo (compiled as LtS's CI does, with `lake env lean`)
mkdir -p "$WORK/lts/src" "$WORK/lts/olean"
cp "$WORK/src/lts/$LTS_I" "$WORK/lts/src/LtsOne.lean" && cp "$WORK/src/lts/$LTS_II" "$WORK/lts/src/LtsTwo.lean" || exit 1
for m in LtsOne LtsTwo; do
  build fc9097 v4.33.1 "lts-$m-build.log" lake env lean --root="$WORK/lts/src" -o "$WORK/lts/olean/$m.olean" \
    -i "$WORK/lts/olean/$m.ilean" "$WORK/lts/src/$m.lean" || die "compile $m"
done
build dd v4.33.1 dd-build.log lake build Erdos143 || die "build DD Erdos143"
build fcmain v4.36.0 fcmain-build.log lake build "FormalConjectures.ErdosProblems.«143»" || die "build FC @ ${FC_MAIN:0:7}"

say "6. our Lean: bridges, axioms, negative controls, leanchecker one module at a time (same offline sandbox)"
rm -rf "$WORK/ours"; mkdir -p "$WORK/ours"; cp -R "$REPO/lean" "$REPO/scripts" "$WORK/ours/" || exit 1
fail=0
for et in dd:dd:v4.33.1 lts:fc9097:v4.33.1 fcpin:fcmain:v4.36.0; do
  env="${et%%:*}"; rest="${et#*:}"; p="${rest%%:*}"; tc="${rest#*:}"
  start=$(date +%s)
  PROJ="$WORK/src/$p" LEAN_TC="$tc" "$RUN" build-offline.sb /bin/bash "$WORK/ours/scripts/check_lean.sh" "$env" \
    "$WORK/ours/lean" "$WORK/out-$env" "$WORK/lts/olean" > "$LOGS/check_lean-$env.log" 2>&1; rc=$?
  /usr/bin/grep -E "^(===|AXIOMS|CONTROL|LEANCHECKER|ALL|SOME|exit=|stack)" "$LOGS/check_lean-$env.log"
  echo "check_lean $env exit=$rc, wall $(( $(date +%s) - start )) s"
  [ $rc -eq 0 ] || fail=1
  # full Lean outputs, for the record
  for f in "$WORK/out-$env"/*.out; do [ -f "$f" ] && cp "$f" "$LOGS/lean-$env-$(basename "$f" .out).out.txt"; done
done

say "7. the sources are unchanged after every sandboxed step (sha256, no git)"
for p in lts dd fc9097 fcmain; do
  (cd "$WORK/src/$p" && shasum -a 256 -c "$PIN/$p.sha256" > "$LOGS/$p-after.check" 2>&1) \
    && echo "$p: $(/usr/bin/grep -c ': OK$' "$LOGS/$p-after.check") files unchanged" || { echo "$p: CHANGED"; fail=1; }
done
cmp -s "$WORK/src/lts/$LTS_I" "$WORK/lts/src/LtsOne.lean" && cmp -s "$WORK/src/lts/$LTS_II" "$WORK/lts/src/LtsTwo.lean" \
  && echo "LtsOne.lean, LtsTwo.lean: byte-identical to the pinned LtS files" || { echo "LtS module copies CHANGED"; fail=1; }

echo; [ $fail -eq 0 ] && echo "REPLAY: ALL CHECKS PASS" || echo "REPLAY: SOME CHECK FAILED"
exit $fail
