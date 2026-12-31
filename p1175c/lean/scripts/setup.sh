#!/bin/bash
# usage: scripts/setup.sh <existing project .lake/packages folder with Mathlib 0653561 built>
# Recreates lean.noindex/proj/.lake/packages as an APFS copy-on-write clone (cp -c) of an existing,
# already built checkout of the same pins, then checks every package's git HEAD against our
# lake-manifest.json. The source folder is only read. Used here with
#   ~/Workspace/erdos/pipeline/p1175/lean.noindex/proj/.lake/packages (the ShiftGraph1175 build, read only)
set -eu
HERE="$(cd "$(dirname "$0")/.." && pwd -P)"
SRC="$(cd "$1" && pwd -P)"
mkdir -p "$HERE/../lean.noindex/proj/.lake" "$HERE/../lean.noindex/tmp" "$HERE/../lean.noindex/logs"
DST="$(cd "$HERE/../lean.noindex/proj/.lake" && pwd -P)/packages"
[ -e "$DST" ] && { echo "setup.sh: $DST exists; remove it first"; exit 1; }
/bin/cp -cRp "$SRC" "$DST"
/usr/bin/python3 -I - "$HERE/lake-manifest.json" "$DST" <<'PY'
import json, os, re, sys
m = json.load(open(sys.argv[1])); ok = True
for p in m["packages"]:
    head = open(os.path.join(sys.argv[2], p["name"], ".git", "HEAD")).read().strip()
    good = re.fullmatch(r"[0-9a-f]{40}", head) is not None and head == p["rev"]
    print(("OK   " if good else "BAD  ") + p["name"] + " " + head); ok &= good
sys.exit(0 if ok else 1)
PY
echo "setup: packages in place; now run scripts/build.sh and scripts/check.sh"
