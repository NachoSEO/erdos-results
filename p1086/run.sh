#!/bin/sh
# Check the Erdos #1086 lower-bound witnesses. Needs Python 3 (standard library) and, for
# the baseline comparison, a C compiler.
#   sh run.sh            both verifiers with their negative controls (about a minute), then
#                        src/compare.py: recount the public-type baseline sets, margins, kagome remark
#   sh run.sh baseline   also rebuild our first baseline (grids, lattice hexagons, greedy-30)
#   sh run.sh search N D also run the annealer once for n = N, doubled area D (search only)
set -e
cd "$(dirname "$0")"
python3 check.py --self-test
python3 verify2.py --self-test
python3 check.py
python3 verify2.py
python3 src/compare.py
if [ "$1" = "baseline" ]; then
  mkdir -p bin
  cc -O2 -o bin/baseline src/baseline.c
  # the public 30-point set (Mandrilsquad1441/erdos-resultados, erdos1086/datos/testigos.txt,
  # commit 4d5a07f) is not redistributed here; it is fetched at that commit
  curl -sL https://raw.githubusercontent.com/Mandrilsquad1441/erdos-resultados/4d5a07fa2ea5967416358cbcad2ca8a3bd9214b2/erdos1086/datos/testigos.txt \
    | awk '$1 == 30 { for (i = 4; i <= NF; i++) printf "%s ", $i; print "" }' > bin/public_n30.txt
  ./bin/baseline 17 80 14 bin/public_n30.txt > bin/baseline_out.txt
  cmp bin/baseline_out.txt data/baseline.txt && echo "baseline table reproduced"
fi
if [ "$1" = "search" ]; then
  mkdir -p bin
  cc -O3 -o bin/anneal src/anneal.c -lm
  ./bin/anneal "$2" "$3" 30 20000000 1 2
fi
