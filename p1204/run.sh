#!/bin/bash
# Full recomputation, about 45 CPU-minutes (about 25 minutes on 2 cores). Needs ./fetch_sources.sh first.
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
mkdir -p work
cc -O2 -o work/sa1204 src/sa1204.c -lm
export SA=work/sa1204
$PY -I src/make_data.py seeds sources/bl_235_250.json sources/bl_251_260.json work
# positive control: from the exact S(235) witness only, recover S(236..260)
bash src/chain2.sh work/control 236 260 2000000 work/seed_S235.txt | tee work/control_chain.log
# main chain from the exact S(260) witness
bash src/chain2.sh work/main 261 406 2000000 work/seed_S260.txt | tee work/main_chain.log
$PY -I src/polish.py work/sa1204 work/main 261 406 work/polished.json | tee work/polish.log
$PY -I src/make_data.py prior sources/bl_235_250.json sources/bl_251_260.json sources/uceda_results.txt \
    sources/david_5980c54.json sources/david_82cb013.json sources/suth 261 400 work/prior_best.tsv
$PY -I src/make_data.py bounds work/polished.json work/bounds_269_371 269 371
$PY -I src/make_data.py control work/control 236 260 work/control_236_260.json
for f in bounds_269_371.json bounds_269_371.tsv prior_best.tsv control_236_260.json seed_S235.txt seed_S260.txt exact_235_260.tsv; do
  if cmp -s work/$f data/$f; then echo "same: $f"; else echo "DIFFERENT: $f"; fi
done
