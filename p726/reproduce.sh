#!/bin/sh
# Rerun the whole census n = 1..N in J parallel chunks (default N = 10^11, J = 2) into ./rerun/,
# then compare with the shipped outputs. Chunk j starts from the exact state at its left end,
# computed by the independent program direct726; each chunk's final state is then checked
# against direct726 at its right end.
#   sh reproduce.sh [J] [N]        e.g.  sh reproduce.sh 8
set -e
J=${1:-2}; N=${2:-100000000000}
cd "$(dirname "$0")"
mkdir -p build rerun
cc -O3 -o build/census726 src/census726.c -lm
cc -O3 -o build/direct726 src/direct726.c
cp data/runs/checkpoints.txt rerun/
j=0
while [ $j -lt $J ]; do
  a=$(( N / J * j )); b=$(( N / J * (j + 1) )); [ $j -eq $((J - 1)) ] && b=$N
  (
    if [ $a -eq 0 ]; then
      build/census726 0 $b -k rerun/checkpoints.txt -o rerun/census_$j.txt 2> rerun/census_$j.log
    else
      build/direct726 $a > rerun/start_$j.txt
      set -- $(awk '{print $3, $4, $5, $6}' rerun/start_$j.txt)
      build/census726 $a $b "$1" "$2" "$3" "$4" -k rerun/checkpoints.txt -o rerun/census_$j.txt 2> rerun/census_$j.log
    fi
    build/direct726 $b > rerun/end_$j.txt
  ) &
  j=$((j + 1))
done
wait
j=0
while [ $j -lt $J ]; do
  f=$(grep FINAL rerun/census_$j.txt | awk '{print $2, $3, $4, $5, $6}')
  e=$(awk '{print $2, $3, $4, $5, $6}' rerun/end_$j.txt)
  if [ "$f" = "$e" ]; then echo "chunk $j: final state == direct state ($f)"; else echo "chunk $j: MISMATCH"; exit 1; fi
  j=$((j + 1))
done
python3 src/merge726.py rerun/census_*.txt > rerun/results.json
python3 - <<'PY'
import json
a = json.load(open('rerun/results.json'))['decades']; b = json.load(open('data/results.json'))['decades']
for k in sorted(a, key=int):
    if k in b:
        keys = ('count', 'minR', 'maxR', 'minD', 'maxD', 'R_lt_half_certified', 'R_gt_one_certified')
        ok = all(a[k][x] == b[k][x] for x in keys)
        print(f"decade {k}: {'same as shipped' if ok else 'DIFFERENT'}")
PY
