#!/usr/bin/env python3
"""Compare the class lists written by gen and gen2 for one level.

Usage: compare_levels.py FILE_A FILE_B

Both programs relabel each class by nauty's canonical labelling of the same
point/triple incidence graph, so a class has the same triple set in both
files (only the order of the triples on a line differs). Each line is
normalised (triples sorted), the two files are sorted with the system `sort`
(so that million-line levels need little memory) and compared line by line;
repeated lines inside a file are reported too.
"""
import os
import subprocess
import sys
import tempfile
from collections import Counter


def normalise(src, dst):
    with open(src) as fi, open(dst, "w") as fo:
        for line in fi:
            parts = line.split()
            if not parts:
                continue
            tris = sorted("".join(sorted(w)) for w in parts[1:])
            assert len(tris) == int(parts[0]), line
            fo.write(parts[0] + " " + " ".join(tris) + "\n")


def sorted_lines(path):
    p = subprocess.Popen(["sort", path], stdout=subprocess.PIPE, text=True,
                         env=dict(os.environ, LC_ALL="C"))
    for line in p.stdout:
        yield line.rstrip("\n")
    p.wait()


def main():
    a, b = sys.argv[1], sys.argv[2]
    with tempfile.TemporaryDirectory() as tmp:
        na, nb = os.path.join(tmp, "a"), os.path.join(tmp, "b")
        normalise(a, na)
        normalise(b, nb)
        ia, ib = sorted_lines(na), sorted_lines(nb)
        by_m = Counter()
        n_a = n_b = common = only_a = only_b = dup = 0
        prev_a = prev_b = None
        x, y = next(ia, None), next(ib, None)
        while x is not None or y is not None:
            if x is not None and x == prev_a:
                dup += 1; x = next(ia, None); continue
            if y is not None and y == prev_b:
                dup += 1; y = next(ib, None); continue
            if y is None or (x is not None and x < y):
                only_a += 1; n_a += 1; prev_a = x; x = next(ia, None)
            elif x is None or y < x:
                only_b += 1; n_b += 1; prev_b = y; y = next(ib, None)
            else:
                common += 1; n_a += 1; n_b += 1
                by_m[int(x.split()[0])] += 1
                prev_a, prev_b = x, y
                x, y = next(ia, None), next(ib, None)
    print(f"{os.path.basename(a)} vs {os.path.basename(b)}: {n_a} and {n_b} classes, "
          f"common {common}, only in first {only_a}, only in second {only_b}, repeated lines {dup}")
    print("common classes by number of triples:", dict(sorted(by_m.items())))
    ok = only_a == 0 and only_b == 0 and dup == 0
    print("IDENTICAL" if ok else "DIFFERENT")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
