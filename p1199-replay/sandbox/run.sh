#!/bin/bash
# usage: WORK=<sandbox-writable folder, <work>/sb> [LEAN_TC=v4.35.0-rc2] [PROJ=<folder inside WORK>] \
#        run.sh <fetch-online.sb|build-offline.sb> <command...>
# Runs <command> inside PROJ (default $WORK/src/erdos-1199) under sandbox-exec, with an empty
# environment except a minimal PATH (the LEAN_TC Lean toolchain first), HOME=$WORK and no git
# credential helpers; nice 10, 2 Lean threads.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
TOOLCHAINS="${ELAN_HOME:-$HOME/.elan}/toolchains"
T="$TOOLCHAINS/leanprover--lean4---${LEAN_TC:-v4.35.0-rc2}/bin"
[ -x "$T/lake" ] || { echo "toolchain not installed: $T"; exit 9; }
PROJ="${PROJ:-$WORK/src/erdos-1199}"
case "$PROJ" in "$WORK"/*) ;; *) echo "PROJ must be inside WORK"; exit 9 ;; esac
PROFILE="$HERE/$1"; shift
cd "$PROJ" || exit 9
mkdir -p "$WORK/tmp"
exec /usr/bin/nice -n 10 /usr/bin/sandbox-exec \
  -D WORK="$WORK" -D TOOLCHAINS="$TOOLCHAINS" -D USERHOME="$HOME" -f "$PROFILE" \
  /usr/bin/env -i PATH="$T:/usr/bin:/bin" HOME="$WORK" TMPDIR="$WORK/tmp" XDG_CACHE_HOME="$WORK/.cache" \
  GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=/usr/bin/false SSH_ASKPASS=/usr/bin/false \
  LEAN_NUM_THREADS=2 LANG=C.UTF-8 "$@"
