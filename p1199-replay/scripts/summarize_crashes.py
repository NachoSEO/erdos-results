#!/usr/bin/env python3
"""Summarize the macOS crash reports of leanchecker written after a marker file (informational).

usage: summarize_crashes.py <DiagnosticReports folder> <marker file>

For each leanchecker-*.ips newer than the marker, prints the exception and the top frames of the
faulting thread: symbol names only, with no paths or machine details. Always exits 0: the pass
condition of the replay is the leanchecker exit codes, not this summary.
"""
import json
import os
import sys
import time

folder, marker = sys.argv[1], sys.argv[2]
since = os.path.getmtime(marker)
try:
    names = sorted(n for n in os.listdir(folder) if n.startswith("leanchecker-") and n.endswith(".ips"))
except OSError as err:
    print(f"no crash reports readable: {err.strerror}")
    sys.exit(0)


def written_at(name):
    # the report's own time stamp, in its name (local time): leanchecker-YYYY-MM-DD-HHMMSS.ips
    try:
        return time.mktime(time.strptime(name[len("leanchecker-"):-len(".ips")], "%Y-%m-%d-%H%M%S"))
    except ValueError:
        return os.path.getmtime(os.path.join(folder, name))


reports = [n for n in names if written_at(n) >= since - 1]
print(f"leanchecker crash reports written during this step: {len(reports)}")
for name in reports:
    try:
        raw = open(os.path.join(folder, name), encoding="utf-8").read()
        data = json.loads(raw.partition("\n")[2])
        exc = data.get("exception", {})
        thread = data["threads"][data.get("faultingThread", 0)]
        frames = " < ".join(f.get("symbol", "?") for f in thread["frames"][:4])
        print(f"{name}: {exc.get('type', '?')} ({exc.get('signal', '?')}) in {frames}")
    except (OSError, ValueError, KeyError, IndexError) as err:
        print(f"{name}: unreadable ({type(err).__name__})")
