#!/bin/bash
# run.sh tag "geng-args" n mod : split the class into mod parts (geng res/mod), run 10 in parallel.
# Commands used (nauty 2.9.3):
#   n12: geng -cq -D4 12 | ./sq149 -p          (single part)
#   ./run.sh n13 "-D4" 13 20 ; ./run.sh n14 "-D4" 14 100 ; ./run.sh n15 "-D4" 15 400
#   ./run.sh r15 "-d4 -D4" 15 20 ; ./run.sh r16 "-d4 -D4" 16 40 ; ./run.sh r17 "-d4 -D4" 17 200
# Log fields: $2 total $4 skipped(D!=4) $6 sq<=19 $8 sq=20 $10 sq>20 $12 exact_calls $14 max_greedy $16 nodes
tag=$1; args=$2; n=$3; mod=$4
mkdir -p out
seq 0 $((mod-1)) | xargs -P 10 -I{} bash -c "geng -cq $args $n {}/$mod | ./sq149 -p > out/$tag.{}.sq20 2> out/$tag.{}.log"
cat out/$tag.*.log | awk 'BEGIN{mg=0} {t+=$2; s+=$4; a+=$6; b+=$8; c+=$10; e+=$12; if($14>mg) mg=$14} END {print "'$tag' total",t,"skipped",s,"le19",a,"eq20",b,"gt20",c,"exact_calls",e,"max_greedy",mg}'
