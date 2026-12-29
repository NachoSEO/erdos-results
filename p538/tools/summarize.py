"""Write results/table_r{r}.csv (one row per interval of constant optimal removal set) and print
values at selected N. M_r(N) = H_N - W_r(N); H_N is computed in high precision with mpmath-free
exact rationals for N <= 20000 and with the Euler-Maclaurin series beyond (error < 1e-30).
Usage: python3 tools/summarize.py data/table_r6.json.gz [N1,N2,...]"""
import sys, json, gzip, math, os
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 50


def harmonic(N):
    if N <= 20000:
        h = sum((F(1, a) for a in range(1, N + 1)), F(0))
        return Decimal(h.numerator) / Decimal(h.denominator)
    # H_N = ln N + gamma + 1/(2N) - 1/(12N^2) + 1/(120N^4) - 1/(252N^6) + ..., N >= 10^4: error < 1e-30
    gamma = Decimal('0.57721566490153286060651209008240243104215933593992')
    n = Decimal(N)
    return n.ln() + gamma + 1 / (2 * n) - 1 / (12 * n ** 2) + 1 / (120 * n ** 4) - 1 / (252 * n ** 6)


def dec(fr):
    return Decimal(fr.numerator) / Decimal(fr.denominator)


def main():
    path = sys.argv[1]
    d = json.load(gzip.open(path, 'rt') if path.endswith('.gz') else open(path))
    r, X, ch = d['r'], d['X'], d['changes']
    os.makedirs('results', exist_ok=True)
    out = f'results/table_r{r}.csv'
    R = set()
    rows = []
    with open(out, 'w') as f:
        f.write('r,N_start,N_end,removed_count,W_decimal,M_at_N_end_decimal,removed_added,removed_dropped\n')
        for i, c in enumerate(ch):
            R -= set(c['R_del'])
            R |= set(c['R_add'])
            L = ch[i + 1]['N'] - 1 if i + 1 < len(ch) else X
            W = F(c['W'])
            M = harmonic(L) - dec(W)
            rows.append((c['N'], L, len(R), W))
            f.write(f"{r},{c['N']},{L},{len(R)},{dec(W):.25f},{M:.25f},{' '.join(map(str, c['R_add']))},{' '.join(map(str, c['R_del']))}\n")
    print(f'{out}: {len(ch)} intervals, first change point N={ch[0]["N"]}')
    pts = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [X]
    for N in pts:
        W = max((w for s, e, n, w in rows if s <= N), default=F(0))
        n = max((n for s, e, n, w in rows if s <= N), default=0)
        H = harmonic(N)
        M = H - dec(W)
        ratio = float(M) * math.log(math.log(N)) / math.log(N)
        print(f'  N={N}: |R|={n}, W={dec(W):.15f}, M={M:.15f}, M*loglogN/logN={ratio:.4f}')


main()
