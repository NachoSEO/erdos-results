#!/bin/sh
# Main run (2 processes). A: census n = 1..5e10. B: direct state at 5e10, then census n = 5e10+1..1e11.
set -e
cd "$(dirname "$0")"
BIN=../../build
( $BIN/census726 0 50000000000 -k checkpoints.txt -o censusA.txt 2> censusA.log ) &
( $BIN/direct726 50000000000 > direct_5e10.txt &&
  set -- $(awk '{print $3, $4, $5, $6}' direct_5e10.txt) &&
  $BIN/census726 50000000000 100000000000 "$1" "$2" "$3" "$4" -k checkpoints.txt -o censusB.txt 2> censusB.log ) &
wait
