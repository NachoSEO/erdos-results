"""Check claims of the census at single points with the independent routine hpoint.c.

Usage: python3 point_checks.py HPOINT_BINARY > results/point_checks.txt
Checks (each line: PASS/FAIL, what, values):
  * every point of every run in long_runs.txt with length >= 7 (increasing) or >= 7 (decreasing), plus its two
    outer neighbours, and the same for the first 20 increasing runs of length 6;
  * the two ends and both outer neighbours of every record run in A357387_records.txt, and every interior
    point of the record runs that start below 10^9;
  * the two ends and outer neighbours of the first run of each length in first_eq.txt, for every 7th
    length >= 150 and the last 20 lengths (72 runs);
  * h(a(v)) = v and h(a(v) - 1) = v - 1 for 80 rows v of first_val.txt (A342091);
  * 85 checkpoints (50 random multiples of 10^8 above 10^9, and the special points);
  * 8 values published by thealex9817 (7yvftt) that are not among our checkpoints.
"""
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"


def pairs(name):
    out = {}
    for line in (RES / name).read_text().split("\n"):
        if line.strip():
            a, b = map(int, line.split()[:2])
            out[a] = b
    return out


def main():
    hpoint = sys.argv[1]
    random.seed(912)
    wanted = set()
    tests = []  # (label, points, predicate on dict)
    inc6_seen = 0

    for line in (RES / "long_runs.txt").read_text().split("\n"):
        if not line.strip():
            continue
        parts = line.split()
        kind, s, L = parts[0], int(parts[1]), int(parts[2])
        vals = list(map(int, parts[3:]))
        if kind == "inc" and L == 6:
            inc6_seen += 1
            if inc6_seen > 20:
                continue
        if (kind == "inc" and L >= 6) or (kind == "dec" and L >= 7):
            pts = list(range(s - 1, s + L + 1))
            tests.append((f"{kind} run s={s} L={L} values {vals}", pts,
                          lambda H, pts=pts, vals=vals: [H[p] for p in pts] == vals))
    recs = pairs("A357387_records.txt")
    for s, L in recs.items():
        if s < 3:
            continue
        pts = [s - 1, s, s + L - 1, s + L] if s >= 10 ** 9 else list(range(s - 1, s + L + 1))
        tests.append((f"A357387 record run s={s} L={L}", pts,
                      lambda H, s=s, L=L, pts=pts: H[s - 1] != H[s] and H[s] == H[s + L - 1] and H[s + L - 1] != H[s + L]
                      and all(H[p] == H[s] for p in pts if s <= p <= s + L - 1)))
    eq = pairs("first_eq.txt")
    lengths = sorted(k for k in eq if k >= 150)
    chosen = sorted(set(lengths[::7] + lengths[-20:]))
    for L in chosen:
        s = eq[L]
        pts = [s - 1, s, s + L - 1, s + L]
        tests.append((f"A357386 run of exactly {L} equal values at {s} (ends)", pts,
                      lambda H, s=s, L=L: H[s - 1] != H[s] and H[s] == H[s + L - 1] and H[s + L - 1] != H[s + L]))
    val = pairs("first_val.txt")
    keys = sorted(val)
    for v in sorted(set(random.sample(keys[2110:], 70) + keys[-10:])):
        n = val[v]
        tests.append((f"A342091 a({v}) = {n}", [n - 1, n], lambda H, n=n, v=v: H[n] == v and H[n - 1] == v - 1))
    ck = pairs("checkpoints.txt")
    cks = sorted(ck)
    for n in sorted(set(random.sample([c for c in cks if c > 10 ** 9], 50) + [c for c in cks if c % 10 ** 8 != 0])):
        tests.append((f"checkpoint h({n}) = {ck[n]}", [n], lambda H, n=n, h=ck[n]: H[n] == h))
    thealex = {165493254316: 207871, 165493254317: 207872, 165493254318: 207873, 165493254319: 207873,
               165493254320: 207873, 165493254325: 207873, 165493254330: 207873, 250000000000: 253282}
    for n, h in thealex.items():
        tests.append((f"thealex9817 value h({n}) = {h}", [n], lambda H, n=n, h=h: H[n] == h))

    for _, pts, _ in tests:
        wanted.update(pts)
    pts = sorted(wanted)
    H = {}
    for i in range(0, len(pts), 200):
        chunk = pts[i:i + 200]
        out = subprocess.run([hpoint] + [str(p) for p in chunk], capture_output=True, text=True, check=True).stdout
        for line in out.split("\n"):
            if line.strip():
                n, h = map(int, line.split())
                H[n] = h
    fails = 0
    for label, pts_, pred in tests:
        ok = pred(H)
        fails += not ok
        print(("PASS " if ok else "FAIL ") + label)
    print(f"\n{len(tests)} checks, {len(pts)} point evaluations, {fails} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
