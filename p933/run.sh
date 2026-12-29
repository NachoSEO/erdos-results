#!/bin/sh
# Rebuild everything from scratch (about 8 CPU-minutes for scanA, 18 for scanB on an Apple M4).
# Needs GMP (brew install gmp) and a C compiler. Writes into data/.
set -e
cd "$(dirname "$0")"
INC="-I/opt/homebrew/include -L/opt/homebrew/lib"
cc -O3 -o scanA src/scanA.c $INC -lgmp -lm
cc -O3 -o scanB src/scanB.c $INC -lgmp -lm
cc -O2 -o exact933 src/exact933.c $INC -lgmp -lm
# small reference runs (compared with the pure-Python scan in verify933.py)
./scanA 3000 16 0 99999 50 data/ref3000_A.txt
./scanB 3000 16 0 99999 50 3 data/ref3000_B.txt
# the 10^300000 pass (reproduces records 9-14; t0 = 16, f >= 500)
./scanA 300000 16 0 99999999 500 data/check300k_A.txt
./scanB 300000 16 0 99999999 500 6 data/check300k_B.txt
# the main pass to 10^2000000 (t0 = 32, f >= 10^4), each program in two l-halves
./scanA 2000000 32 0 2095903 10000 data/main_A_lo.txt &
./scanA 2000000 32 2095904 99999999 10000 data/main_A_hi.txt &
wait
./scanB 2000000 32 0 2095903 10000 6 data/main_B_lo.txt &
./scanB 2000000 32 2095904 99999999 10000 6 data/main_B_hi.txt &
wait
python3 -I make_tables.py
