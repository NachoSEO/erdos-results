#!/bin/bash
# Chained search, best of two annealing runs per k.
# usage: SA=path/to/sa1204 chain2.sh OUTDIR KSTART KEND ITERS SEEDFILE
# For each k: two runs of sa1204 (temperatures 10 and 30, RNG seeds k and k+100000), both started from
# the forbidden residues of the best (k-1)-set; the smaller sum is kept and seeds k+1.
# Deterministic: same inputs give the same output.
SA=${SA:-./sa1204}
d=$1; ks=$2; ke=$3; it=$4; seed=$5
mkdir -p $d
cp $seed $d/best_$((ks-1)).seed
for k in $(seq $ks $ke); do
  L=$((8*k+600))
  $SA $k $L $it $k 10 $d/best_$((k-1)).seed > $d/a_$k.out &
  $SA $k $L $it $((k+100000)) 30 $d/best_$((k-1)).seed > $d/b_$k.out
  wait
  sa=$(head -1 $d/a_$k.out | cut -d' ' -f2); sb=$(head -1 $d/b_$k.out | cut -d' ' -f2)
  if [ $sa -le $sb ]; then w=a; s=$sa; else w=b; s=$sb; fi
  cp $d/${w}_$k.out $d/best_$k.out
  grep '^R ' $d/best_$k.out | awk '{print $2, $3}' > $d/best_$k.seed
  echo "$k $s $w $sa $sb"
done
