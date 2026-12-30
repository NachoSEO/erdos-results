#!/bin/sh
# Rebuild every list from scratch into data/ and check everything (about 1 hour on 4 cores, ~25 GB of disk in data/).
# For a clean run, delete data/ first (finished levels in data/ are reused).
# Environment: PYTHON (default python3, needs numpy), NAUTY (prefix with lib/libnautyL1.a and include/nauty/,
# default /opt/homebrew), PROCS (default 4), CENSUS_DIR (McKay's c4_n*.s6 files; downloaded if missing, hashes checked).
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
PY=${PYTHON:-python3}; NAUTY=${NAUTY:-/opt/homebrew}; P=${PROCS:-4}; C=${CENSUS_DIR:-census}
cc -O3 -o c4ext c4ext.c "$NAUTY/lib/libnautyL1.a" -I"$NAUTY/include"
cc -O3 -o star star.c

echo "== stored lists, witnesses, counting code"
$PY check.py --self-test
$PY check.py --witness witnesses.txt
$PY check.py --lists lists/*.g6

echo "== Afzaly-McKay census files"
mkdir -p "$C"
for f in $(cut -c67- census.sha256); do
  [ -f "$C/$f" ] || curl -fsS -o "$C/$f" "https://users.cecs.anu.edu.au/~bdm/data/extremal/$f"
done
(cd "$C" && shasum -a 256 -c "$ROOT/census.sha256")

echo "== small-n controls against geng -f"
$PY controls_small.py

echo "== n = 34 from the census list L(33,96)"
mkdir -p data/n34
labelg -qg < "$C/c4_n33e96.s6" > data/n34/census_L_33_96.g6
./c4ext ext 5 -1 33 0 1 < data/n34/census_L_33_96.g6 | labelg -qg | sort -u > data/n34/L_34_101.g6
./c4ext ext 6 -1 33 0 1 < data/n34/census_L_33_96.g6 | labelg -qg | sort -u > data/n34/L_34_102.g6

echo "== ex(n) for n <= 29 by induction (builds L(n, ex(n)) and the lists the induction needs)"
$PY verify_ex.py

echo "== n = 20..23 (controls), 28, 29"
for ne in "20 45" "22 51" "28 75"; do set -- $ne; $PY star_run.py $1 $2 --procs $P --tag star_$1_$2 | grep -v '^   '; done
$PY star_run.py 29 79 --dmin 5 --low 3:data/star_28_76/L_28_76.g6 --low 4:data/star_28_75/L_28_75.g6 --nested \
    --procs $P --tag star_29_79 | grep -v '^   '

echo "== cross-checks: fully nested star for L(23,55); L(28,75) and L(29,80) split by minimum degree"
$PY star_run.py 23 55 --nested --procs $P --tag nested_23_55 | grep -v '^   '
$PY sameset.py data/nested_23_55/L_23_55.g6 lists/L_23_55.g6
$PY star_run.py 28 75 --dmin 5 --only --procs $P --tag split_28_75_d5 | grep -v '^   '
./c4ext ext 4 -1 27 0 1 < data/star_27_71/L_27_71.g6 > data/split_28_75_d4.g6
cat data/split_28_75_d4.g6 data/split_28_75_d5/L_28_75.g6 > data/split_28_75.g6
$PY sameset.py data/split_28_75.g6 data/star_28_75/L_28_75.g6
$PY star_run.py 29 80 --dmin 5 --only --procs $P --tag split_29_80_d5 | grep -v '^   '
./c4ext ext 4 -1 28 0 1 < data/star_28_76/L_28_76.g6 > data/split_29_80_d4.g6
cat data/split_29_80_d4.g6 data/split_29_80_d5/L_29_80.g6 > data/split_29_80.g6
$PY sameset.py data/split_29_80.g6 data/star_29_80/L_29_80.g6

echo "== rebuilt lists = stored lists; extremal lists = census"
for f in 20_45 20_46 21_49 21_50 22_51 22_52 23_55 23_56 24_59 25_63 26_67 27_71 28_75 28_76 29_79 29_80; do
  $PY sameset.py data/star_$f/L_$f.g6 lists/L_$f.g6
done
for f in 34_101 34_102; do $PY sameset.py data/n34/L_$f.g6 lists/L_$f.g6; done
for f in 20_46 21_50 22_52 23_56 24_59 25_63 26_67 27_71 28_76 29_80; do
  n=${f%_*}; e=${f#*_}; $PY sameset.py data/star_$f/L_$f.g6 "$C/c4_n${n}e${e}.s6"
done
$PY sameset.py data/n34/L_34_102.g6 "$C/c4_n34e102.s6"

echo "== h(n) from the rebuilt lists"
for ne in "20 46" "21 50" "22 52" "23 56" "28 76" "29 80"; do set -- $ne
  $PY check.py $1 data/star_$1_$2/L_$1_$2.g6 data/star_$1_$(($2 - 1))/L_$1_$(($2 - 1)).g6
done
$PY check.py 34 data/n34/L_34_102.g6 data/n34/L_34_101.g6
echo "== run_all.sh finished"
