#!/bin/sh
# Exact verification, Python 3 standard library only.
set -e
python3 verify856.py --self-test data/cert_1_400.jsonl.gz
python3 verify856.py data/cert_1_400.jsonl.gz --values data/values_1_400.tsv
python3 verify856.py --standalone data/cert_large.jsonl.gz
sha256sum -c SHA256SUMS 2>/dev/null || shasum -a 256 -c SHA256SUMS
