#!/bin/sh
# Check the shipped data without the long run (about two minutes). Needs a C compiler and python3.
set -e
cd "$(dirname "$0")"
mkdir -p bin
cc -O3 -o bin/census50a src/census50a.c -lm
cc -O3 -o bin/census50b src/census50b.c
shasum -a 256 -c SHA256SUMS
python3 -I verify50.py --windows
python3 -I verify50.py --self-test
