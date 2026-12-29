"""Brute-force reference for h(n) = number of distinct exponents in n! (A071626).

Independent of h912.c: it keeps every exponent e_p(n!) explicitly (Legendre's
formula updated by factoring n), and a multiset of exponent values.
Usage: python3 brute.py N  -> prints "n h(n)" for 1 <= n <= N
"""
import sys


def main(N: int) -> None:
    spf = list(range(N + 1))
    for i in range(2, int(N ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    exponent = {}
    multiplicity = {}
    out = sys.stdout
    out.write("1 0\n")
    for n in range(2, N + 1):
        m = n
        while m > 1:
            p = spf[m]
            a = 0
            while m % p == 0:
                m //= p
                a += 1
            old = exponent.get(p, 0)
            new = old + a
            exponent[p] = new
            if old:
                multiplicity[old] -= 1
                if multiplicity[old] == 0:
                    del multiplicity[old]
            multiplicity[new] = multiplicity.get(new, 0) + 1
        out.write(f"{n} {len(multiplicity)}\n")


if __name__ == "__main__":
    main(int(sys.argv[1]))
