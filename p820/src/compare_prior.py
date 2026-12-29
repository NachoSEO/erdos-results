"""Compare data/H820_1_50000.txt with earlier public data (files are not shipped here; fetch them first).

  jartox11/erdos-mining @ c6251c49d24fdbbb9e1f98b2febc15b14f264272:
      problems/820/results/H820.txt, problems/820/results/H820_extra.txt,
      problems/820/independent/salida/indep_10001_15120.txt
  backlands420/erdos-820-hn3-census-1e6 @ b4379a2aebfdc64d5a211988b010375af22f414f: data/good_n.txt.gz
  OEIS A263647 b-file: https://oeis.org/A263647/b263647.txt

Usage: python3 compare_prior.py TABLE H820.txt H820_extra.txt indep_10001_15120.txt good_n.txt.gz b263647.txt
"""
import gzip
import sys


def load(path):
    d = {}
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        x = line.split()
        d[int(x[0])] = (int(x[1]), int(x[2]))
    return d


def main(table, h820, extra, indep, good, bfile):
    ours = load(table)
    for name, path in (("jartox11 H820.txt (n <= 10000)", h820), ("jartox11 H820_extra.txt", extra),
                       ("reviewer run indep_10001_15120.txt", indep)):
        ref = load(path)
        mism = [n for n in ref if ours.get(n) != ref[n]]
        print(f"{name}: {len(ref)} values compared, {len(mism)} mismatches {mism[:5]}")
    lo, hi = min(ours), max(ours)
    mine = {n for n in ours if ours[n][0] == 3}
    bl = {int(x) for x in gzip.open(good, "rt") if lo <= int(x) <= hi}
    print(f"H(n) = 3 for n <= {hi}: ours {len(mine)}, backlands420 {len(bl)}, equal = {mine == bl}")
    terms = [int(l.split()[1]) for l in open(bfile) if l.strip() and not l.startswith("#")]
    top = max(terms)
    print(f"H(n) = 3 for n <= {top}: ours {len({n for n in mine if n <= top})}, A263647 {len(terms)}, "
          f"equal = {set(terms) == {n for n in mine if n <= top}}")


if __name__ == "__main__":
    main(*sys.argv[1:7])
