#!/usr/bin/env python3
"""Check the end of the 15-point search (standard library only, exact arithmetic).

data/survivors15_B594.bin holds the 202 abstract order types that the budget-594 search
keeps at size 15 (every 15-point set with at most 1170 convex subsets has one of them).
This script
  1. recounts the convex subsets of every survivor from its signs (4-point test, all sizes)
     and checks the stored counts; the least total is 1167;
  2. checks that each file data/realizations15/real_<i>.txt is a point set (integers, no
     three collinear) whose orientations equal those of survivor i, triple by triple,
     and recounts it by brute force over all 2^15 subsets (verify_witness.py);
  3. checks every certificate data/certs15/cert_<i>.json: its signs must equal survivor i
     and it must pass verify_bfp.py;
  4. prints the table total x status.
Conclusion: min total over survivors = 1167, and survivor 67 is realized with 1167, so
f(15) = 1167.  The other two survivors with total 1167 have certificates, so the minimum is
attained by exactly one order type (up to relabelling and reflection).
"""
import os, sys, json, glob, struct
from itertools import combinations
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import verify_bfp
import verify_witness


def read_level(fn):
    with open(fn, 'rb') as f:
        m, N, K, cnt = struct.unpack('4i', f.read(16))
        (bud,) = struct.unpack('q', f.read(8))
        recs = []
        for _ in range(cnt):
            buf = f.read(104)
            recs.append((list(struct.unpack('8Q', buf[:64])), list(struct.unpack('17H', buf[64:98]))))
    return m, N, K, bud, recs


def counts(m, chi):
    sg = lambda a, b, c: verify_bfp.sgn(chi, a, b, c)
    def conv4(q):
        for i in range(4):
            t = [q[j] for j in range(4) if j != i]
            o = sg(*t)
            if sg(t[0], t[1], q[i]) == o and sg(t[1], t[2], q[i]) == o and sg(t[2], t[0], q[i]) == o:
                return False
        return True
    c4 = {q: conv4(q) for q in combinations(range(m), 4)}
    cnt = [0] * (m + 1)
    stack = [((), 0)]
    while stack:
        cur, s = stack.pop()
        cnt[len(cur)] += 1
        for x in range(s, m):
            if all(c4[t + (x,)] for t in combinations(cur, 3)):
                stack.append((cur + (x,), x + 1))
    return cnt


def main():
    m, N, K, bud, recs = read_level(os.path.join(HERE, 'data', 'survivors15_B594.bin'))
    assert (m, N, K, bud) == (15, 15, 8, 594), (m, N, K, bud)
    ok = True
    totals = []
    chis = []
    for r, (w, c) in enumerate(recs):
        chi = verify_bfp.chirotope(m, w)
        cnt = counts(m, chi)
        if cnt[4:9] != c[4:9] or any(cnt[k] for k in range(9, m + 1)):
            print(f"survivor {r}: stored counts differ"); ok = False
        totals.append(sum(cnt)); chis.append(chi)
    print(f"{len(recs)} survivors; totals from {min(totals)} to {max(totals)}")
    ok &= min(totals) == 1167 and max(totals) <= 1170
    status = {}
    for fn in sorted(glob.glob(os.path.join(HERE, 'data', 'realizations15', 'real_*.txt'))):
        r = int(os.path.basename(fn)[5:-4])
        pts = verify_witness.read_points(fn)
        good = len(pts) == m and verify_witness.no_three_collinear(pts)
        for (a, b, c) in combinations(range(m), 3):
            d = verify_witness.cross(pts[a], pts[b], pts[c])
            good &= (d > 0) == (chis[r][(a, b, c)] > 0)
        bf = sum(verify_witness.count_convex(pts))
        good &= bf == totals[r]
        print(f"realization of survivor {r}: orientations match: {good}; brute-force total {bf}")
        ok &= good
        status[r] = 'realized'
    for fn in sorted(glob.glob(os.path.join(HERE, 'data', 'certs15', 'cert_*.json'))):
        D = json.load(open(fn))
        r = D['index']
        good = [int(x) for x in D['words']] == recs[r][0]
        good &= verify_bfp.check_cert(m, chis[r], D['certificate'])[0]
        if not good:
            print(f"certificate {fn}: FAIL"); ok = False
        if r in status:
            print(f"survivor {r} both realized and certified: FAIL"); ok = False
        status[r] = 'not realizable (BFP certificate)'
    tab = Counter((totals[r], status.get(r, 'undecided')) for r in range(len(recs)))
    print("total  status                              number")
    for (t, s) in sorted(tab):
        print(f"{t}   {s:35s} {tab[(t, s)]}")
    low = [r for r in range(len(recs)) if totals[r] == 1167]
    ok &= sum(1 for r in low if status.get(r) == 'realized') == 1
    ok &= all(r in status for r in low)
    print("least total 1167 is realized; every other survivor of total 1167 has a certificate:", ok)
    print("check_survivors", "PASSED" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
