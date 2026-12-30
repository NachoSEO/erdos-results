#!/bin/bash
# Download the earlier data this package compares with or is seeded from, at pinned commits.
# Nothing here is redistributed in this repository; it goes to ./sources (git-ignored).
set -e
mkdir -p sources/suth
raw=https://raw.githubusercontent.com
curl -sfL $raw/backlands420/erdos-1204-minimal-sums-235-250/36c0456/results/results_235_250.json -o sources/bl_235_250.json
curl -sfL $raw/backlands420/erdos-1204-minimal-sums-251-260/679dea2/results/results_251_260.json -o sources/bl_251_260.json
curl -sfL $raw/VictorUceda/erdos-1204-minimal-sums/4656d96/results.txt -o sources/uceda_results.txt
curl -sfL $raw/davidbp87-droid/erdos-1204-admissible-sums-235-400/5980c54/bounds.json -o sources/david_5980c54.json
curl -sfL $raw/davidbp87-droid/erdos-1204-admissible-sums-235-400/82cb013/bounds.json -o sources/david_82cb013.json
# Sutherland et al., narrow admissible tuples: every K = 235..800, and K = 850..5000 in steps of 50
curl -sfL https://math.mit.edu/~primegaps/ -o sources/suth/index.html
for K in $(seq 235 800) $(seq 850 50 5000); do
  f=$(grep -o "tuples/admissible_${K}_[0-9]*\.txt" sources/suth/index.html | head -1)
  [ -n "$f" ] && [ ! -s sources/suth/$(basename $f) ] && curl -sfL "https://math.mit.edu/~primegaps/$f" -o sources/suth/$(basename $f)
done
ls sources/suth/admissible_*.txt | wc -l
