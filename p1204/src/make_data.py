#!/usr/bin/env python3
"""Build the data/ files from the search output and from the cited earlier sources.

usage:
  make_data.py seeds  BL235_250.json BL251_260.json OUTDIR
      -> OUTDIR/seed_S235.txt, OUTDIR/seed_S260.txt (one missed residue per prime, smallest one,
         read off the published exact witnesses) and OUTDIR/exact_235_260.tsv (their exact values)
  make_data.py prior  BL235_250.json BL251_260.json UCEDA_results.txt DAVID_HEAD.json DAVID_82cb013.json
                      SUTHERLAND_DIR KMIN KMAX OUT.tsv
  make_data.py bounds POLISHED.json OUTPREFIX KMIN KMAX -> OUTPREFIX.json and OUTPREFIX.tsv
  make_data.py control CHAIN_DIR KMIN KMAX OUT.json
"""
import glob
import json
import os
import re
import sys


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def missed(tup, k):
    return [(p, next(r for r in range(p) if r not in {x % p for x in tup})) for p in primes_upto(k)]


def read_T(path):
    for line in open(path):
        if line.startswith("T"):
            return [int(x) for x in line.split()[1:]]


def cmd_seeds(a, b, outdir):
    rows = {r["k"]: r for f in (a, b) for r in json.load(open(f))}
    for k in (235, 260):
        with open(os.path.join(outdir, f"seed_S{k}.txt"), "w") as f:
            for p, r in missed(rows[k]["witness"], k):
                f.write(f"{p} {r}\n")
    with open(os.path.join(outdir, "exact_235_260.tsv"), "w") as f:
        f.write("# k\tS(k)  exact values of backlands420 (repos erdos-1204-minimal-sums-235-250 @36c0456,"
                " erdos-1204-minimal-sums-251-260 @679dea2); quoted numbers only\n")
        for k in sorted(rows):
            f.write(f"{k}\t{rows[k]['S']}\n")


def greedy_extend(seed, n_target):
    """Repeatedly add the smallest non-negative integer not in the set that keeps it admissible.
    A candidate rejected once stays rejected later (residue classes only fill up), so one forward scan suffices."""
    ps = primes_upto(n_target + 1)
    T = sorted(set(seed))
    inT = set(T)
    hit = {p: set(x % p for x in T) for p in ps}
    x = 0
    while len(T) < n_target:
        n = len(T) + 1
        while x in inT or any(p <= n and len(hit[p]) == p - 1 and x % p not in hit[p] for p in ps):
            x += 1
        T.append(x)
        inT.add(x)
        for p in ps:
            hit[p].add(x % p)
        x += 1
    return sorted(T)


def public_seeds(bl_files, uceda, dh, d0, sdir):
    """Every public admissible set we know of, as name -> sorted list starting at 0."""
    seeds = {}
    for line in open(uceda):
        m = re.match(r"k=(\d+) sum=\d+ max=\d+ : (.*)", line)
        if m:
            seeds[f"uceda_S{m.group(1)}"] = [int(v) for v in m.group(2).split()]
    for f in bl_files:
        for r in json.load(open(f)):
            seeds[f"backlands_S{r['k']}"] = r["witness"]
    for tag, f in (("david5980c54_k", dh), ("david82cb013_k", d0)):
        for r in json.load(open(f)):
            seeds[f"{tag}{r['k']}"] = r["tuple"]
    for f in sorted(glob.glob(os.path.join(sdir, "admissible_*.txt")),
                    key=lambda f: int(re.search(r"admissible_(\d+)_", f).group(1))):
        K = int(re.search(r"admissible_(\d+)_", f).group(1))
        t = sorted(int(x) for x in open(f).read().split())
        seeds[f"sutherland_K{K}"] = [x - t[0] for x in t]
        seeds[f"sutherland_K{K}_reflected"] = sorted(t[-1] - x for x in t)
    return seeds


def cmd_prior(bl_a, bl_b, uceda, dh, d0, sdir, kmin, kmax, out):
    """Best earlier bound per k: fqj8p6 at both commits, and for every public admissible set (exact witnesses of
    backlands420 and Uceda, fqj8p6 tuples, Sutherland tuples in both orientations) the sum of the k smallest
    elements of its greedy extension to kmax elements (sets of size >= k are not extended)."""
    D = {r["k"]: r["sum"] for r in json.load(open(dh))}
    D0 = {r["k"]: r["sum"] for r in json.load(open(d0))}
    seeds = public_seeds([bl_a, bl_b], uceda, dh, d0, sdir)
    tp = {k: None for k in range(kmin, kmax + 1)}   # plain prefixes of sets with >= k elements
    ge = {k: None for k in range(kmin, kmax + 1)}   # prefixes of greedy extensions
    for name, s in seeds.items():
        E = sorted(s) if len(s) >= kmax else greedy_extend(s, kmax)
        for k in range(kmin, kmax + 1):
            v = sum(E[:k])
            if ge[k] is None or v < ge[k][0]:
                ge[k] = (v, name)
            if len(s) >= k and name.startswith("sutherland"):
                w = sum(sorted(s)[:k])
                if tp[k] is None or w < tp[k][0]:
                    tp[k] = (w, name)
    with open(out, "w") as f:
        f.write("# k\tbest_prior\tsource\tdavid_5980c54\tdavid_82cb013\tsutherland_prefix\tsutherland_source"
                "\tgreedy_ext\tgreedy_ext_seed\n")
        f.write(f"# {len(seeds)} public sets; Sutherland tuples K = "
                f"{sorted(int(re.search(r'K(\d+)', n).group(1)) for n in seeds if n.startswith('sutherland'))[0]}.."
                f"{sorted(int(re.search(r'K(\d+)', n).group(1)) for n in seeds if n.startswith('sutherland'))[-1]}"
                " (math.mit.edu/~primegaps, fetched 2026-12-30); ties keep the first source listed\n")
        for k in range(kmin, kmax + 1):
            cands = [(ge[k][0], "greedy_ext:" + ge[k][1]), (tp[k][0], "prefix:" + tp[k][1])]
            if k in D:
                cands.append((D[k], "david_5980c54"))
            if k in D0:
                cands.append((D0[k], "david_82cb013"))
            best, src = min(cands, key=lambda c: c[0])
            f.write(f"{k}\t{best}\t{src}\t{D.get(k, '-')}\t{D0.get(k, '-')}\t{tp[k][0]}\t{tp[k][1]}"
                    f"\t{ge[k][0]}\t{ge[k][1]}\n")


def cmd_bounds(polished, prefix, kmin, kmax):
    rows = [r for r in json.load(open(polished)) if kmin <= r["k"] <= kmax]
    out = [{"k": r["k"], "sum": r["sum"], "diameter": r["tuple"][-1], "found_by": r["source"],
            "tuple": r["tuple"]} for r in rows]
    json.dump(out, open(prefix + ".json", "w"), indent=0)
    with open(prefix + ".tsv", "w") as f:
        f.write("# k\tsum\telements (comma separated)\n")
        for r in out:
            f.write(f"{r['k']}\t{r['sum']}\t{','.join(map(str, r['tuple']))}\n")


def cmd_control(d, kmin, kmax, out):
    rows = []
    for k in range(kmin, kmax + 1):
        t = read_T(os.path.join(d, f"best_{k}.out"))
        rows.append({"k": k, "sum": sum(t), "diameter": t[-1], "tuple": t})
    json.dump(rows, open(out, "w"), indent=0)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "seeds":
        cmd_seeds(*sys.argv[2:5])
    elif c == "prior":
        cmd_prior(*sys.argv[2:8], int(sys.argv[8]), int(sys.argv[9]), sys.argv[10])
    elif c == "bounds":
        cmd_bounds(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    elif c == "control":
        cmd_control(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
