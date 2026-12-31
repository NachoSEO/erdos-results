#!/bin/bash
# usage: [LOG=name] scripts/build.sh [lake arguments...]   (default: lake build)
# 1. Outside the sandbox: copy the Lean sources from lean/ into the build folder lean.noindex/proj
#    (only .lean files, lakefile.toml, lean-toolchain, lake-manifest.json; never sandbox/ or scripts/).
# 2. Run `lake <args>` in lean.noindex/proj under sandbox/run.sh with the offline profile: no IP
#    connections, writes only in lean.noindex, no reads in the home folder except lean.noindex and the
#    elan toolchains, env -i, HOME=lean.noindex, nice 10, 2 Lean threads, no terminal.
# The log goes to lean.noindex/logs/<LOG>.log (default build.log). Exit status is lake's.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd -P)"           # lean/
WORK="$(cd "$HERE/../lean.noindex" && pwd -P)"        # lean.noindex/
PROJ="$WORK/proj"
mkdir -p "$PROJ" "$WORK/logs"
/usr/bin/rsync -a --delete --exclude '/.lake' --exclude '/sandbox' --exclude '/scripts' \
  --exclude '/README.md' --exclude '/LICENSE' --exclude '/logs' --exclude '/STATUS-LEAN.md' \
  "$HERE/" "$PROJ/"
LOGF="$WORK/logs/${LOG:-build}.log"
[ $# -ge 1 ] || set -- build
WORK="$WORK" PROJ="$PROJ" LEAN_TC=v4.35.0-rc2 "$HERE/sandbox/run.sh" build-offline.sb lake "$@" > "$LOGF" 2>&1
