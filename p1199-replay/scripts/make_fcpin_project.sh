#!/bin/bash
# Make the FC-pin copy of Leung's erdos-1199 project: his four Lean files byte for byte, his
# lakefile.toml with one line changed (Mathlib rev v4.35.0-rc2 -> v4.36.0), lean-toolchain
# leanprover/lean4:v4.36.0, and a lake-manifest.json built from Mathlib's own manifest at the FC pin.
# Uses cp, sed, diff and python3 -I on JSON only; runs no fetched code.
# usage: make_fcpin_project.sh <Leung's erdos-1199 folder> <Mathlib manifest at the FC pin>
#                              <Mathlib commit> <new, absent output folder> <expected packages file>
set -u -o pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$1"; ML_MANIFEST="$2"; ML_COMMIT="$3"; OUT="$4"; EXPECTED="$5"
PINNED="$HERE/../logs/source-sha256.txt"
[ ! -e "$OUT" ] || { echo "output folder exists: $OUT"; exit 1; }
FILES="Challenge.lean Erdos1199.lean Erdos1199/Proof.lean Solution.lean lakefile.toml lake-manifest.json"

pinned_lines() { for f in $FILES; do /usr/bin/grep -E "^[0-9a-f]{64}  ${f//./\\.}\$" "$PINNED"; done; }
[ "$(pinned_lines | wc -l | tr -d ' ')" -eq 6 ] || { echo "pinned hashes missing for $FILES"; exit 1; }

echo "inputs in Leung's folder (sandbox-writable after the build, so re-checked here):"
(cd "$SRC" && shasum -a 256 -c <(pinned_lines)) || { echo "FC-PIN PROJECT: FAIL (inputs changed)"; exit 1; }

mkdir -p "$OUT/Erdos1199"
for f in Challenge.lean Erdos1199.lean Erdos1199/Proof.lean Solution.lean; do cp "$SRC/$f" "$OUT/$f" || exit 1; done
echo "copies in the FC-pin project:"
(cd "$OUT" && shasum -a 256 -c <(pinned_lines | /usr/bin/grep '\.lean$')) || { echo "FC-PIN PROJECT: FAIL (copy)"; exit 1; }

sed 's/^rev = "v4\.35\.0-rc2"$/rev = "v4.36.0"/' "$SRC/lakefile.toml" > "$OUT/lakefile.toml" || exit 1
echo "lakefile.toml, diff against Leung's:"
diff "$SRC/lakefile.toml" "$OUT/lakefile.toml" | sed 's/^/  /'
changed=$(diff "$SRC/lakefile.toml" "$OUT/lakefile.toml" | /usr/bin/grep -cE '^[<>]')
[ "$changed" -eq 2 ] && /usr/bin/grep -qx 'rev = "v4.36.0"' "$OUT/lakefile.toml" \
  || { echo "FC-PIN PROJECT: FAIL (lakefile edit)"; exit 1; }

printf 'leanprover/lean4:v4.36.0\n' > "$OUT/lean-toolchain"
echo "lean-toolchain: $(cat "$OUT/lean-toolchain")"

python3 -I "$HERE/make_fcpin_manifest.py" "$SRC/lake-manifest.json" "$ML_MANIFEST" "$ML_COMMIT" v4.36.0 \
  "$OUT/lake-manifest.json" "$EXPECTED" || { echo "FC-PIN PROJECT: FAIL (manifest)"; exit 1; }
echo "sha256 of the generated files:"
(cd "$OUT" && shasum -a 256 lakefile.toml lean-toolchain lake-manifest.json | sed 's/^/  /')
echo "FC-PIN PROJECT: READY"
