#!/bin/bash
# Checks that the sandbox profiles block what the README says they block, with positive controls.
# Runs only /bin and /usr/bin tools inside the sandbox, no Lean. usage: sandbox_selftest.sh <empty folder>
# The folder must be inside the home folder (as the build folder is), so that the home-read rule applies.
set -u -o pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$1"; ROOT="$(cd "$1" && pwd)"
[ -z "$(ls -A "$ROOT")" ] || { echo "folder must be empty: $ROOT"; exit 1; }
case "$ROOT" in "$HOME"/*) ;; *) echo "folder must be inside $HOME"; exit 1;; esac
export WORK="$ROOT/sb"; mkdir -p "$WORK/src/erdos-1199"
echo "probe outside the sandbox folder" > "$ROOT/probe.txt"
echo "probe inside the sandbox folder" > "$WORK/inside.txt"
RUN="$REPO/sandbox/run.sh"
fail=0
expect() {  # expect <ok|blocked> <label> <profile> <command...>
  local want="$1" label="$2" profile="$3"; shift 3
  "$RUN" "$profile" "$@" > /dev/null 2>&1; local rc=$?
  local got=blocked; [ $rc -eq 0 ] && got=ok
  [ "$got" = "$want" ] && printf "PASS  %-62s %s\n" "$label" "$got" || { printf "FAIL  %-62s %s (wanted %s)\n" "$label" "$got" "$want"; fail=1; }
}
for p in build-offline.sb fetch-online.sb; do
  expect ok      "$p: read a file inside the sandbox folder"          $p /bin/cat "$WORK/inside.txt"
  expect ok      "$p: write inside the sandbox folder"                $p /usr/bin/touch "$WORK/written"
  expect blocked "$p: read a file in the home folder outside it"      $p /bin/cat "$ROOT/probe.txt"
  expect blocked "$p: write in the home folder outside it"            $p /usr/bin/touch "$ROOT/written-outside"
  expect blocked "$p: write in /tmp"                                  $p /usr/bin/touch /tmp/replay1199-sandbox-probe
  expect blocked "$p: open an app (lsopen)"                           $p /usr/bin/open -g -j -a TextEdit
  expect blocked "$p: read the pasteboard"                            $p /usr/bin/pbpaste
done
expect blocked "build-offline.sb: HTTPS connection to github.com"     build-offline.sb /usr/bin/curl -sS -m 10 -o /dev/null https://github.com
expect ok      "fetch-online.sb: HTTPS connection to github.com"      fetch-online.sb /usr/bin/curl -sS -m 10 -o /dev/null https://github.com
[ -e "$ROOT/written-outside" ] && { echo "FAIL  file appeared outside the sandbox folder"; fail=1; }
[ -e /tmp/replay1199-sandbox-probe ] && { echo "FAIL  file appeared in /tmp"; rm -f /tmp/replay1199-sandbox-probe; fail=1; }
echo; [ $fail -eq 0 ] && echo "SANDBOX SELF-TEST: PASS" || echo "SANDBOX SELF-TEST: FAIL"
exit $fail
