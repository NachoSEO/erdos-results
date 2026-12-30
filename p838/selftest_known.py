#!/usr/bin/env python3
"""Self-tests of the chain search against the known exact values f(10), f(11), f(12).

For N = 10 and 11: with budget B = f(N) - (1+N+C(N,2)+C(N,3)) - 1 the search must end with
no pattern of total < f(N) (negative control), and with B + 1 it must find patterns whose
least total is exactly f(N) (positive control).
For N = 12 the abstract search finds 6 order types with total 486 < f(12) = 487; each must
carry a valid biquadratic-final-polynomial certificate (data/certs12/, checked exactly by
verify_bfp.py), and data/witness12.txt must have 487 convex subsets.  This reproduces
f(10) = 245, f(11) = 350 (Savova) and f(12) = 487 (Arun) with the tools used for f(15).

usage: selftest_known.py PATH_TO_chain838
"""
import sys, os, subprocess, tempfile, json, struct, glob
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import verify_bfp
import verify_witness


def run(chain, N, B, outprefix):
    r = subprocess.run([chain, str(N), str(B), '8', '2', outprefix], capture_output=True, text=True, check=True)
    lines = r.stdout.splitlines()
    surv = [l for l in lines if l.startswith('survivors')]
    smallest = [l for l in lines if l.startswith('smallest')]
    lastlevel = [l for l in lines if l.startswith('level')][-1]
    npat = int(lastlevel.split()[3])
    lev = int(lastlevel.split()[1].rstrip(':'))
    mintot = int(surv[0].split()[-1]) if surv else None
    return lev, npat, mintot, (smallest[0] if smallest else '')


def main():
    chain = sys.argv[1]
    ok = True
    known = {10: 245, 11: 350}
    with tempfile.TemporaryDirectory() as td:
        for N, f in known.items():
            base = sum(comb(N, k) for k in range(4))
            lev, npat, mt, _ = run(chain, N, f - base - 1, os.path.join(td, f'a{N}'))
            neg = not (lev == N and npat > 0 and mt is not None and mt < f)
            lev2, npat2, mt2, _ = run(chain, N, f - base, os.path.join(td, f'b{N}'))
            pos = (lev2 == N and npat2 > 0 and mt2 == f)
            print(f"N={N}: budget {f-base-1}: {'no pattern below ' + str(f) if neg else 'FAIL'}; "
                  f"budget {f-base}: least total {mt2} {'(= f(%d))' % N if pos else 'FAIL'}")
            ok &= neg and pos
        # N = 12
        N, f = 12, 487
        base = sum(comb(N, k) for k in range(4))
        pref = os.path.join(td, 'c12')
        lev, npat, mt, sm = run(chain, N, f - base - 1, pref)
        with open(pref + '_m12.bin', 'rb') as fh:
            m, NN, K, cnt = struct.unpack('4i', fh.read(16)); fh.read(8)
            words = [struct.unpack('8Q', fh.read(104)[:64]) for _ in range(cnt)]
        certs = {}
        for fn in glob.glob(os.path.join(HERE, 'data', 'certs12', '*.json')):
            D = json.load(open(fn))
            certs[tuple(int(w) for w in D['words'])] = D
        allcert = True
        for w in words:
            D = certs.get(tuple(w))
            if D is None:
                allcert = False; continue
            chi = verify_bfp.chirotope(12, list(w))
            good, _ = verify_bfp.check_cert(12, chi, D['certificate'])
            allcert &= good
        wit = verify_witness.check(verify_witness.read_points(os.path.join(HERE, 'data', 'witness12.txt')), 487, verbose=False)
        print(f"N=12: budget {f-base-1}: {cnt} abstract order types with total < 487 (least {mt}); "
              f"all certified non-realizable: {allcert}; witness with 487 convex subsets: {wit}")
        ok &= allcert and wit and cnt > 0
    print("selftest_known", "PASSED" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
