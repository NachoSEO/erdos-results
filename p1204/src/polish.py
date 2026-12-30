#!/usr/bin/env python3
"""Polish the chained search results: backward pass and deletion pass.

Input: a chain directory with best_<k>.out files (output of sa1204: SUM line, R lines, T line).
For each k (high to low) two more candidates are tried:
  * backward: descent (sa1204 with 0 iterations) seeded with the residues of the best (k+1)-set;
  * deletion: the k smallest elements of the best K-set, for every K > k in range
    (a subset of an admissible set is admissible).
The minimum is kept. Passes repeat until nothing changes.
Output: JSON list of {k, sum, tuple} to the given file.

usage: polish.py SA_BINARY CHAIN_DIR KMIN KMAX OUT.json
"""
import json
import subprocess
import sys


def read_out(path):
    tup = None
    for line in open(path):
        if line.startswith("T"):
            tup = [int(x) for x in line.split()[1:]]
    return tup


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


def missing_residues(tup, k):
    """one missed residue per prime p <= k (the smallest one)."""
    out = []
    for p in primes_upto(k):
        hit = {x % p for x in tup}
        r = next(r for r in range(p) if r not in hit)
        out.append((p, r))
    return out


def descent(sa, k, residues, tmp):
    with open(tmp, "w") as f:
        for p, r in residues:
            if p <= k:
                f.write(f"{p} {r}\n")
    res = subprocess.run([sa, str(k), str(8 * k + 600), "0", "1", "0", tmp],
                         capture_output=True, text=True, check=True).stdout
    for line in res.splitlines():
        if line.startswith("T"):
            return [int(x) for x in line.split()[1:]]
    raise RuntimeError("no tuple")


def main():
    sa, d, kmin, kmax, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    best = {k: read_out(f"{d}/best_{k}.out") for k in range(kmin, kmax + 1)}
    source = {k: "chain" for k in best}
    tmp = f"{d}/polish_seed.tmp"
    changed = True
    rounds = 0
    while changed:
        changed = False
        rounds += 1
        for k in range(kmax - 1, kmin - 1, -1):
            back = descent(sa, k, missing_residues(best[k + 1], k + 1), tmp)
            cands = [(sum(back), "backward", back)]
            for K in range(k + 1, kmax + 1):
                sub = best[K][:k]
                cands.append((sum(sub), f"deletion_from_{K}", sub))
            s, how, tup = min(cands, key=lambda c: c[0])
            if s < sum(best[k]):
                print(f"round {rounds} k={k}: {sum(best[k])} -> {s} ({how})", flush=True)
                best[k] = tup
                source[k] = how
                changed = True
        # forward: descent from the residues of the best (k-1)-set
        for k in range(kmin + 1, kmax + 1):
            tup = descent(sa, k, missing_residues(best[k - 1], k - 1), tmp)
            if sum(tup) < sum(best[k]):
                print(f"round {rounds} k={k}: {sum(best[k])} -> {sum(tup)} (forward)", flush=True)
                best[k] = tup
                source[k] = "forward"
                changed = True
    rows = [{"k": k, "sum": sum(best[k]), "diameter": best[k][-1], "source": source[k], "tuple": best[k]}
            for k in range(kmin, kmax + 1)]
    json.dump(rows, open(out, "w"))
    print("rounds", rounds)


if __name__ == "__main__":
    main()
