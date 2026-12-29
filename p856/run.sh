#!/bin/sh
# Regenerate the certificates (needs: pip install ortools). Single core, about 26 min + 14 min.
set -e
rm -f data/cert_1_400.jsonl.gz data/cert_large.jsonl.gz
python3 gen856.py --max 400 --out data/cert_1_400.jsonl.gz
python3 gen856.py --max 0 --standalone 500,600,800 --out data/cert_large.jsonl.gz
