#!/bin/bash
# usage: WORK=<sandbox-writable folder> PROJ=<project folder inside WORK> LEAN_TC=<e.g. v4.35.0-rc2> \
#        run.sh <fetch-online.sb|build-offline.sb> <command...>  > <log file> 2>&1
# Runs <command> inside PROJ under sandbox-exec, with an empty environment except a minimal PATH (the
# LEAN_TC Lean toolchain first), HOME=$WORK and no git credential helpers; nice 10, 2 Lean threads.
# No terminal: stdout and stderr must be regular files or /dev/null (run.sh refuses a terminal, a pipe
# or a socket), stdin is /dev/null, every other inherited file descriptor is closed, and the command
# runs in a new session with no controlling terminal (setsid, in a small python3 -I wrapper that
# sandbox-exec starts inside the sandbox). The profiles also deny any access to /dev/tty*.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
case "${1:-}" in fetch-online.sb|build-offline.sb) PROFILE="$HERE/$1"; shift ;;
  *) echo "run.sh: first argument must be fetch-online.sb or build-offline.sb" >&2; exit 9 ;; esac
[ $# -ge 1 ] || { echo "run.sh: no command" >&2; exit 9; }
[[ "${LEAN_TC:-}" =~ ^v[0-9]+\.[0-9]+\.[0-9]+(-rc[0-9]+)?$ ]] || { echo "run.sh: set LEAN_TC, e.g. v4.35.0-rc2" >&2; exit 9; }
WORK="$(cd "${WORK:?run.sh: set WORK}" && pwd -P)" || exit 9
PROJ="$(cd "${PROJ:?run.sh: set PROJ}" && pwd -P)" || exit 9
case "$PROJ" in "$WORK"/*) ;; *) echo "run.sh: PROJ must be inside WORK" >&2; exit 9 ;; esac
TOOLCHAINS="$(cd "${ELAN_HOME:-$HOME/.elan}/toolchains" && pwd -P)" || exit 9
USERHOME="$(cd "$HOME" && pwd -P)" || exit 9   # resolved, as the sandbox matches resolved paths
T="$TOOLCHAINS/leanprover--lean4---$LEAN_TC/bin"
[ -x "$T/lake" ] || { echo "run.sh: toolchain not installed: $T" >&2; exit 9; }
# stdout and stderr: log files or /dev/null only, never the terminal (checked here, outside the sandbox,
# so that the message can be shown; the wrapper checks again inside)
/usr/bin/python3 -I -S -c '
import os, stat, sys
null = os.stat("/dev/null").st_rdev
for fd in (1, 2):
    st = os.fstat(fd)
    if not (stat.S_ISREG(st.st_mode) or (stat.S_ISCHR(st.st_mode) and st.st_rdev == null)):
        sys.exit("run.sh: redirect stdout and stderr to a log file (or /dev/null); fd %d is not one" % fd)
' || exit 9
# Inside the sandbox: check fds 0-2, close all others, fork, and in the child setsid() (a new session
# with no controlling terminal; the fork makes this work even when run.sh leads a process group) and
# exec the command. The parent forwards INT/TERM/HUP to the child's process group and returns its status.
NOTTY='
import os, signal, stat, sys
null = os.stat("/dev/null").st_rdev
for fd in (0, 1, 2):
    st = os.fstat(fd)
    if not ((stat.S_ISCHR(st.st_mode) and st.st_rdev == null) or (fd > 0 and stat.S_ISREG(st.st_mode))):
        os._exit(125)
for name in os.listdir("/dev/fd"):
    if int(name) > 2:
        try:
            os.close(int(name))
        except OSError:
            pass
pid = os.fork()
if pid == 0:
    try:
        os.setsid()
        os.execv(sys.argv[1], sys.argv[1:])
    except OSError as error:
        os.write(2, ("run.sh: cannot start %s: %s\n" % (sys.argv[1], error)).encode())
    os._exit(127)
def forward(signum, frame):
    try:
        os.killpg(pid, signum)
    except OSError:
        pass
for signum in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
    signal.signal(signum, forward)
status = os.waitpid(pid, 0)[1]
code = os.waitstatus_to_exitcode(status)
sys.exit(128 - code if code < 0 else code)
'
cd "$PROJ" || exit 9
mkdir -p "$WORK/tmp" || exit 9
exec /usr/bin/nice -n 10 /usr/bin/sandbox-exec \
  -D WORK="$WORK" -D TOOLCHAINS="$TOOLCHAINS" -D USERHOME="$USERHOME" -f "$PROFILE" \
  /usr/bin/python3 -I -S -c "$NOTTY" \
  /usr/bin/env -i PATH="$T:/usr/bin:/bin" HOME="$WORK" TMPDIR="$WORK/tmp" XDG_CACHE_HOME="$WORK/.cache" \
  GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 GIT_ASKPASS=/usr/bin/false SSH_ASKPASS=/usr/bin/false \
  LEAN_NUM_THREADS=2 LANG=C.UTF-8 "$@" < /dev/null
