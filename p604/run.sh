#!/bin/sh
# Checks every set and the table with two separately written verifiers (Python 3 standard library only).
set -e
cd "$(dirname "$0")"
python3 -I verify.py --self-test
python3 -I verify2.py --self-test
python3 -I structure.py
