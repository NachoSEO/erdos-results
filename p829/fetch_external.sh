#!/bin/sh
# Download the OEIS b-files used by `verify.py --ext ext` and check them
# against the SHA-256 of the copies used on 29 Dec 2026. (Not redistributed here.)
set -e
mkdir -p ext
for a in 001235 018787 023051; do
  curl -sS -o ext/b$a.txt "https://oeis.org/A$a/b$a.txt"
done
cd ext
cat > SHA256SUMS.expected <<'H'
8a8159e81670ee5ad95d92802833385b072b818c947a234affa1fa63fc02bb72  b001235.txt
3a085f1b0334868bfae4e4a8d0563b97b56a27084c3b9d26594c2a15a2cc061a  b018787.txt
da9605d32d9443039919a0d986c29b1f033e97e15a392506a6f8e1580cc7e3d3  b023051.txt
H
if command -v sha256sum >/dev/null 2>&1; then sha256sum -c SHA256SUMS.expected;
else shasum -a 256 -c SHA256SUMS.expected; fi
