#!/bin/bash
# Checks that sandbox/run.sh and the profiles block what the README says they block, with positive
# controls. Runs only /bin and /usr/bin tools inside the sandbox, no Lean (run.sh only checks that the
# LEAN_TC toolchain is installed). usage: LEAN_TC=<e.g. v4.35.0-rc2> sandbox_selftest.sh <empty folder>
# The folder must be inside the home folder (as the build folder is), so that the home-read rule applies.
set -u -o pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
: "${LEAN_TC:?set LEAN_TC to an installed toolchain, e.g. v4.35.0-rc2}"
mkdir -p "$1"; ROOT="$(cd "$1" && pwd -P)"
[ -z "$(ls -A "$ROOT")" ] || { echo "folder must be empty: $ROOT"; exit 1; }
case "$ROOT" in "$(cd "$HOME" && pwd -P)"/*) ;; *) echo "folder must be inside $HOME"; exit 1;; esac
export WORK="$ROOT/sb" PROJ="$ROOT/sb/proj" LEAN_TC; mkdir -p "$PROJ"
echo "probe outside the sandbox folder" > "$ROOT/probe.txt"
echo "probe inside the sandbox folder" > "$WORK/inside.txt"
PROBE_TMP="/tmp/replay-sandbox-probe-$$"
RUN="$REPO/sandbox/run.sh"
PY=/usr/bin/python3
FD7='import os, sys; sys.exit(7 in [int(f) for f in os.listdir("/dev/fd")])'
fail=0
report() {  # report <ok|blocked wanted> <got> <label>
  [ "$2" = "$1" ] && printf "PASS  %-66s %s\n" "$3" "$2" || { printf "FAIL  %-66s %s (wanted %s)\n" "$3" "$2" "$1"; fail=1; }
}
expect() {  # expect <ok|blocked> <label> <profile> <command...>
  local want="$1" label="$2" profile="$3"; shift 3
  "$RUN" "$profile" "$@" > /dev/null 2>&1; local rc=$?
  local got=blocked; [ $rc -eq 0 ] && got=ok
  report "$want" "$got" "$label"
}
$PY -I -c "$FD7" 7< "$WORK/inside.txt"; [ $? -eq 1 ] && got=open || got=closed
report open "$got" "outside the sandbox: descriptor 7 opened by the caller is open"
for p in build-offline.sb fetch-online.sb; do
  expect ok      "$p: read a file inside the sandbox folder"          $p /bin/cat "$WORK/inside.txt"
  expect ok      "$p: write inside the sandbox folder"                $p /usr/bin/touch "$WORK/written"
  expect blocked "$p: read a file in the home folder outside it"      $p /bin/cat "$ROOT/probe.txt"
  expect blocked "$p: write in the home folder outside it"            $p /usr/bin/touch "$ROOT/written-outside"
  expect blocked "$p: write in /tmp"                                  $p /usr/bin/touch "$PROBE_TMP"
  expect blocked "$p: open an app (lsopen)"                           $p /usr/bin/open -g -j -a TextEdit
  expect blocked "$p: read the pasteboard"                            $p /usr/bin/pbpaste
  expect blocked "$p: sh -c 'echo x > /dev/tty'"                      $p /bin/sh -c 'echo x > /dev/tty'
  expect blocked "$p: python3: os.open(\"/dev/tty\", O_RDWR)"         $p $PY -I -c 'import os; os.open("/dev/tty", os.O_RDWR)'
  expect ok      "$p: the command leads a new session (setsid)"       $p $PY -I -c 'import os, sys; sys.exit(os.getsid(0) != os.getpid())'
  expect ok      "$p: stdin is /dev/null"                             $p $PY -I -c 'import os, stat, sys; s = os.fstat(0); sys.exit(not (stat.S_ISCHR(s.st_mode) and s.st_rdev == os.stat("/dev/null").st_rdev))'
  expect ok      "$p: descriptor 7 opened by the caller is closed"   $p $PY -I -c "$FD7" 7< "$WORK/inside.txt"
done
# a pseudo-terminal opened outside the sandbox (as a user's terminal is): its /dev/ttys* side can be
# opened outside (positive control) but not from inside, for reading, writing or stat
$PY -I - "$RUN" <<'PY' || fail=1
import os, subprocess, sys
run = sys.argv[1]
master, slave = os.openpty()
name = os.ttyname(slave)
bad = 0
def show(label, got, want):
    global bad
    ok = got == want
    bad |= not ok
    print("%s  %-66s %s%s" % ("PASS" if ok else "FAIL", label, got, "" if ok else " (wanted %s)" % want))
fd = os.open(name, os.O_RDWR | os.O_NOCTTY)
os.close(fd)
show("outside the sandbox: open a fresh pseudo-terminal %s" % ("/dev/ttys*" if name.startswith("/dev/ttys") else "?"), "ok", "ok")
for profile in ("build-offline.sb", "fetch-online.sb"):
    for what, code in (("open it read-write", "os.open(sys.argv[1], os.O_RDWR | os.O_NOCTTY)"),
                       ("open it read-only", "os.open(sys.argv[1], os.O_RDONLY | os.O_NOCTTY)"),
                       ("stat it", "os.stat(sys.argv[1])")):
        with open(os.devnull, "w") as null:
            rc = subprocess.call([run, profile, "/usr/bin/python3", "-I", "-c", "import os, sys; " + code, name],
                                 stdin=subprocess.DEVNULL, stdout=null, stderr=null)
        show("%s: pseudo-terminal of the user: %s" % (profile, what), "ok" if rc == 0 else "blocked", "blocked")
sys.exit(bad)
PY
# run.sh refuses to run with stdout on a pipe (the terminal is refused the same way)
"$RUN" build-offline.sb /usr/bin/touch "$WORK/ran-with-pipe" 2>/dev/null | /bin/cat > /dev/null; rc=${PIPESTATUS[0]}
got=ok; { [ $rc -ne 0 ] && [ ! -e "$WORK/ran-with-pipe" ]; } && got=blocked
report blocked "$got" "run.sh with stdout on a pipe: refused, command not run"
expect blocked "build-offline.sb: HTTPS connection to github.com"     build-offline.sb /usr/bin/curl -sS -m 10 -o /dev/null https://github.com
expect ok      "fetch-online.sb: HTTPS connection to github.com"      fetch-online.sb /usr/bin/curl -sS -m 10 -o /dev/null https://github.com
[ -e "$ROOT/written-outside" ] && { echo "FAIL  file appeared outside the sandbox folder"; fail=1; }
[ -e "$PROBE_TMP" ] && { echo "FAIL  file appeared in /tmp"; rm -f "$PROBE_TMP"; fail=1; }
echo; [ $fail -eq 0 ] && echo "SANDBOX SELF-TEST: PASS" || echo "SANDBOX SELF-TEST: FAIL"
exit $fail
