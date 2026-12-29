#!/bin/sh
# Rebuild the two search programs and regenerate the seven witness rulers (about a minute in total).
# The searches are heuristic; they only produce witnesses.  verify.py checks the witnesses.
set -e
cd "$(dirname "$0")"
mkdir -p build
cc -O3 -o build/rhodfs src/rhodfs.c
cc -O3 -o build/rhors src/rhors.c
: > build/reproduced.txt
for a in "39 14922 10000 50" "41 15597 10000 20" "47 16689 10000 20" "48 16809 10000 20" "50 17194 10000 20" "60 19500 10000 60"; do
  build/rhodfs $a | sed -n 's/^ruler: //p' | tr ' ' ',' >> build/reproduced.txt
done
build/rhors 70 21400 10000 0 100000 1 1 | sed -n 's/^ruler: //p' | tr ' ' ',' >> build/reproduced.txt
grep -v '^#' data/witnesses.txt | sort > build/a.txt
sort build/reproduced.txt > build/b.txt
if cmp -s build/a.txt build/b.txt; then echo "REPRODUCED: all 7 witnesses regenerated exactly"; else echo "MISMATCH"; exit 1; fi
