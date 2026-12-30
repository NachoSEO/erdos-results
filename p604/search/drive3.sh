#!/bin/bash
# monotone start: n = max(baseline(k'), witnesses(k') for k' <= k) + 1. usage: drive3.sh "k list" seeds iters
cd "$(dirname "$0")"
for k in $1; do
  b=0
  while read kk v; do [ $kk -le $k ] && [ $v -gt $b ] && b=$v; done < base.txt
  for f in wit/k*_n*.txt; do kk=$(basename $f .txt | sed 's/^k//; s/_n.*//'); m=$(basename $f .txt | sed 's/.*_n//'); [ $kk -le $k ] && [ $m -gt $b ] && b=$m; done
  n=$((b+1))
  while true; do
    ok=0
    for s in $(seq 1 $2); do for c in 0 1 2; do
      M=$(( (n*22)/10 ))
      out=$(nice -n 10 ./pin_sa $k $n $M $c $s $3)
      if [ $? -eq 0 ]; then echo "$out" > wit/k${k}_n${n}.txt; ok=1; break 2; fi
    done; done
    if [ $ok -eq 1 ]; then echo "k=$k n=$n FOUND"; n=$((n+1)); else echo "k=$k n=$n none"; break; fi
  done
done
