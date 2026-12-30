#!/usr/bin/env python3
"""Write the lake-manifest.json of the FC-pin copy of Leung's project.

usage: make_fcpin_manifest.py <Leung's lake-manifest.json> <Mathlib's lake-manifest.json at the FC pin>
                              <Mathlib commit> <Mathlib tag> <output file> <expected packages file>

The result keeps Leung's top-level fields (name "Green25Upper", as in Leung's manifest: Lake reads the
package name from lakefile.toml) and his Mathlib entry, with only rev and inputRev changed to the FC
pin. Every other package is copied from Mathlib's own manifest at that commit, marked inherited.
Reads JSON only; runs nothing. Exit 0 only if the package sets match and the output is written.
"""
import json
import sys

leung_path, mathlib_path, ml_commit, ml_tag, out_path, expected_path = sys.argv[1:7]
leung = json.load(open(leung_path, encoding="utf-8"))
mathlib = json.load(open(mathlib_path, encoding="utf-8"))

fail = []
if mathlib.get("name") != "mathlib":
    fail.append("second file is not Mathlib's manifest")
leung_pkgs = {p["name"]: p for p in leung["packages"]}
ml_pkgs = {p["name"]: p for p in mathlib["packages"]}
if set(leung_pkgs) != set(ml_pkgs) | {"mathlib"}:
    fail.append(f"package sets differ: Leung {sorted(leung_pkgs)} vs Mathlib+mathlib {sorted(ml_pkgs)}")
if len(ml_commit) != 40:
    fail.append("Mathlib commit must be a full sha")
if fail:
    print("FC-PIN MANIFEST: FAIL"); print("\n".join(fail)); sys.exit(1)

ml_entry = dict(leung_pkgs["mathlib"], rev=ml_commit, inputRev=ml_tag)
out = dict(leung)
out["version"] = mathlib["version"]
out["packages"] = [ml_entry] + [dict(p, inherited=True) for p in mathlib["packages"]]
with open(out_path, "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)
    fh.write("\n")
with open(expected_path, "w", encoding="utf-8") as fh:
    for p in sorted(out["packages"], key=lambda p: p["name"]):
        fh.write(f"{p['name']} {p['rev']}\n")

print(f"manifest version {leung['version']} -> {out['version']}, name {out['name']}")
print(f"{'package':<18} {'Leung (Mathlib 0653561)':<42} FC pin (from Mathlib {ml_commit[:7]})")
for p in out["packages"]:
    print(f"{p['name']:<18} {leung_pkgs[p['name']]['rev']:<42} {p['rev']}")
print("FC-PIN MANIFEST: WRITTEN")
