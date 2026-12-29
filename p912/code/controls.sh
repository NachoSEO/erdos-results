#!/bin/sh
# Negative controls for the census programs: h912.c and hdirect.c must agree with brute.py on n <= 2e5,
# and two deliberately broken builds of h912.c must not. Run from the repository root.
set -e
mkdir -p build ctl
cc -O3 -o build/h912 code/h912.c
cc -O3 -DMUT_NOSQ -o build/h912_mut_nosq code/h912.c
cc -O3 -DMUT_NOLEAVE -o build/h912_mut_noleave code/h912.c
cc -O3 -o build/hdirect code/hdirect.c
python3 code/brute.py 200000 | tail -n +2 > ctl/brute.txt
head -10000 ctl/brute.txt > /dev/null
./build/h912 2 200000 1 200000 ctl/good ctl/good_dump.txt
./build/h912_mut_nosq 2 200000 1 200000 ctl/nosq ctl/nosq_dump.txt || true
./build/h912_mut_noleave 2 200000 1 200000 ctl/noleave ctl/noleave_dump.txt || true
./build/hdirect 200000 ctl/direct
status=0
if cmp -s ctl/brute.txt ctl/good_dump.txt; then echo "PASS h912 = brute force for 2 <= n <= 200000"; else echo "FAIL h912 differs from brute force"; status=1; fi
for m in nosq noleave; do
  d=$(paste -d' ' ctl/brute.txt ctl/${m}_dump.txt | awk '$2 != $4' | wc -l | tr -d ' ')
  if [ "$d" -gt 0 ]; then echo "PASS control: mutant h912 ($m) differs from brute force at $d values"; else echo "FAIL control: mutant $m not detected"; status=1; fi
done
if python3 code/compare_prefix.py ctl/direct ctl/good > ctl/compare.txt; then echo "PASS hdirect = h912 on n <= 200000 (all tables and counts)"; else echo "FAIL hdirect vs h912"; status=1; fi
# starting a range in the middle (state from prime counts) must give the same values
for lo in 44100 44101 150001; do
  ./build/h912 $lo 200000 1 200000 ctl/mid ctl/mid_dump.txt
  if awk -v lo=$lo '$1>=lo' ctl/brute.txt | cmp -s - ctl/mid_dump.txt; then echo "PASS h912 started at $lo = brute force"; else echo "FAIL h912 started at $lo"; status=1; fi
done
exit $status
