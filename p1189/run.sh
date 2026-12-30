#!/bin/sh
# Python 3 standard library only.
set -e
cd "$(dirname "$0")"
python3 -I check_theorem.py 10000 --self-test     # about 3 minutes; use 1200 for a 1-second run
python3 -I check_theorem2.py 2500                 # about 1 minute, separately written
python3 -I check_lower.py data/coverings.txt 37:112 38:120 39:126 40:132 41:132 42:132 51:135 52:140 53:144 54:150 55:150 56:150
