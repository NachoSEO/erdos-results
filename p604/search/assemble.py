#!/usr/bin/env python3
"""Build data/sets.json, data/baseline.json and data/table.json from the search witnesses.
Usage: assemble.py WITNESS_DIR REPO_DIR. For every k keeps the largest witness that beats the
baseline; witnesses are files k<K>_n<N>.txt written by pin_sa (header line, then 'q r' lines)."""
import json, os, re, sys

AS13 = {7:16,8:19,9:21,10:24,11:27,12:27,13:31,14:34,15:37,16:36,17:42,18:45,19:48,20:49,21:55,
        22:58,23:61,24:63,25:64,26:69,27:72,28:75,29:73,30:79,31:80,32:85,33:88,34:91,35:96,36:96,
        37:102,38:105,39:108,40:109,41:109,42:115,43:115,44:121,45:124,46:127,47:129,48:135,49:135,50:141}
BY25 = {7:16,8:19,9:21,10:24,11:27,12:27,13:31,14:34,15:37,16:37,17:42,18:45,19:48,20:49,21:55,
        22:58,23:61,24:63,25:63,26:69,27:72,28:75,29:75,30:79,31:79,32:85,33:88,34:91}
SMALL = {1:3, 2:5, 3:8, 4:10, 5:12, 6:13}   # g(1..6) exact (Erdos-Fishburn, Wei); L(2)=5, L(3)=8 (Nozaki-Shinohara); L(4)>=10 (site report)
BALSA = {12:28}
AS13_PIN = {19:49}   # the A-S figure for g(20) >= 49 has max pin 19 (checked; data/as2013_g20_figure.json)

def sqd(p, q):
    a, b = p[0]-q[0], p[1]-q[1]; return a*a+a*b+b*b

def main(wd, repo):
    base = {}
    src = {}
    for name, d in (("small", SMALL), ("Ahmed-Snevily 2013", AS13), ("Bao-Yu 2025", BY25), ("Balsa 2026", BALSA),
                    ("Ahmed-Snevily 2013 (pin count of the g(20) figure)", AS13_PIN)):
        for k, v in d.items():
            if v > base.get(k, 0): base[k] = v; src[k] = [name]
            elif v == base.get(k, 0): src[k].append(name)
    Lold = lambda k: max(v for kk, v in base.items() if kk <= k)
    best = {}
    for f in os.listdir(wd):
        m = re.fullmatch(r"k(\d+)_n(\d+)\.txt", f)
        if not m: continue
        k, n = int(m.group(1)), int(m.group(2))
        pts = [tuple(map(int, l.split())) for l in open(os.path.join(wd, f)).read().splitlines()[1:] if l.strip()]
        assert len(pts) == n == len(set(pts))
        mx = max(len({sqd(p, q) for q in pts if q != p}) for p in pts)
        assert mx <= k
        if n > Lold(k) and n > best.get(k, (0,))[0]:
            best[k] = (n, pts, mx)
    sets = []
    for k in sorted(best):
        n, pts, mx = best[k]
        # normalise: translate so that the minimum q and r are 0, sort
        q0 = min(p[0] for p in pts); r0 = min(p[1] for p in pts)
        pts = sorted((p[0]-q0, p[1]-r0) for p in pts)
        tot = len({sqd(p, q) for i, p in enumerate(pts) for q in pts[i+1:]})
        sets.append({"k": mx, "n": n, "total_distances": tot, "points": [list(p) for p in pts]})
    # a set found for k may have max pin < k; keep only sets that beat the baseline at their own max pin
    sets = [e for e in sets if e["n"] > Lold(e["k"])]
    ks = {}
    for e in sets:
        if e["n"] > ks.get(e["k"], {"n": 0})["n"]: ks[e["k"]] = e
    sets = [ks[k] for k in sorted(ks)]
    os.makedirs(os.path.join(repo, "data"), exist_ok=True)
    json.dump(sets, open(os.path.join(repo, "data", "sets.json"), "w"), indent=0)
    json.dump({"L_lower_bound": {str(k): base[k] for k in sorted(base)},
               "sources": {str(k): src[k] for k in sorted(src)},
               "note": "largest published planar set in which every point sees at most k distances; "
                       "k-distance sets count. L(k) is monotone, so the baseline for k is the maximum over k' <= k."},
              open(os.path.join(repo, "data", "baseline.json"), "w"), indent=1)
    # table: n from min witness size - 1 to the largest baseline value (141 at k = 50)
    best_new = dict(base)
    for e in sets: best_new[e["k"]] = max(best_new.get(e["k"], 0), e["n"])
    Lnew = lambda k: max(v for kk, v in best_new.items() if kk <= k)
    ks_all = sorted(best_new)
    nmax = max(base.values())
    rows = []
    for n in range(min(e["n"] for e in sets) - 1, nmax + 1):
        new = next(k for k in ks_all if Lnew(k) >= n)
        prev = next(k for k in ks_all if Lold(k) >= n)
        rows.append([n, new, prev])
    json.dump({"nmax": nmax, "columns": ["n", "f(n) <= (this work)", "f(n) <= (previous)"], "rows": rows},
              open(os.path.join(repo, "data", "table.json"), "w"))
    for e in sets: print(f"k={e['k']} n={e['n']} (baseline {Lold(e['k'])}) total={e['total_distances']}")
    imp = [r for r in rows if r[1] < r[2]]
    print(len(imp), "improved n:", [tuple(r) for r in imp])

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
