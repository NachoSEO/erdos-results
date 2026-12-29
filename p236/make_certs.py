#!/usr/bin/env python3
"""Build the certificate file data/witnesses.json from a list of n.

For every n and every k with 2^k < n, the number m = n - 2^k gets either
  - a Pratt certificate (if m is prime): for each prime q in the tree, a base a and the
    factorisation of q - 1 such that a^(q-1) = 1 and a^((q-1)/r) != 1 (mod q) for every
    prime r | q - 1; primes below 1000 are left to trial division; or
  - for composite m: a divisor d with 1 < d < m when one below 10^5 exists, otherwise a
    Fermat witness a with a^(m-1) != 1 (mod m); nothing when m < 2.
verify.py checks these certificates with plain integer arithmetic.
Requires sympy (only for factoring when building; the checker does not need it).

usage: python3 make_certs.py n1 n2 ...   (rewrites data/witnesses.json)
"""
import json
import os
import sys

from sympy import factorint, isprime

HERE = os.path.dirname(os.path.abspath(__file__))
SMALL = 1000


def pratt(q, book):
    """Add Pratt entries for prime q (and all primes in its tree) to book."""
    if q < SMALL or q in book:
        return
    fac = factorint(q - 1)
    for a in range(2, q):
        if pow(a, q - 1, q) != 1:
            continue
        if all(pow(a, (q - 1) // r, q) != 1 for r in fac):
            break
    else:
        raise RuntimeError(f"no primitive root found for {q}")
    book[q] = [a, sorted([int(r), int(e)] for r, e in fac.items())]
    for r in fac:
        pratt(int(r), book)


def certify(n):
    rows = []
    book = {}
    k = 0
    while (1 << k) < n:
        m = n - (1 << k)
        if m >= 2 and isprime(m):
            pratt(m, book)
            rows.append({"k": k, "prime": True})
        else:
            if m < 2:
                rows.append({"k": k, "prime": False, "divisor": None})
            else:
                # a small divisor if there is one below 10^5, else a Fermat witness a with
                # a^(m-1) != 1 (mod m), which also proves m composite
                d = next((p for p in range(3, 100000, 2) if m % p == 0 and p < m), None)
                if m % 2 == 0 and m > 2:
                    d = 2
                if d is not None:
                    rows.append({"k": k, "prime": False, "divisor": d})
                else:
                    a = next(a for a in range(2, 1000) if pow(a, m - 1, m) != 1)
                    rows.append({"k": k, "prime": False, "fermat": a})
        k += 1
    ks = [r["k"] for r in rows if r["prime"]]
    return {
        "n": n,
        "f": len(ks),
        "k": ks,
        "rows": rows,
        "pratt": {str(q): v for q, v in sorted(book.items())},
    }


def main():
    ns = [int(x) for x in sys.argv[1:]]
    out = {
        "definition": "f(n) = #{k >= 0 : 2^k < n and n - 2^k prime}",
        "witnesses": [certify(n) for n in ns],
    }
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    with open(os.path.join(HERE, "data", "witnesses.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    for w in out["witnesses"]:
        print(w["n"], w["f"])


if __name__ == "__main__":
    main()
