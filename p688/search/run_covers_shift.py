"""Driver variant: seed the local search with an earlier covering shifted by s (translation
invariance: classes a_p cover [1, m0] iff classes a_p + s cover [1+s, m0+s])."""
import json, subprocess, sys, tempfile, os
from gen_certs import primes_upto

exe, q, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
Ps = [int(a) for a in sys.argv[4:]]
covers = json.load(open(out))
allp = primes_upto(10000)
for P in Ps:
    m = next(p for p in allp if p > P) - 1
    key = f"{m}_{q}"
    if key in covers:
        continue
    prev = max((c for c in covers.values() if c["q"] == q and c["n"] < m), key=lambda c: c["n"])
    done = False
    for s in range(0, m - prev["n"] + 1):
        fd, path = tempfile.mkstemp(dir=os.environ.get("TMPDIR"))
        with os.fdopen(fd, "w") as f:
            for p, a in prev["residues"].items():
                f.write(f"{p} {(a + s) % int(p)}\n")
        for seed in range(1, 4):
            r = subprocess.run([exe, str(m), str(q), str(P), str(seed), "1000000", path], capture_output=True, text=True)
            if r.returncode == 0:
                res = {l.split()[0]: int(l.split()[1]) for l in r.stdout.strip().splitlines()}
                covers[key] = {"n": m, "q": q, "max_prime": P, "residues": res}
                json.dump(covers, open(out, "w"), indent=0)
                print(f"m={m} q={q} P={P}: found (shift {s} of n={prev['n']}, seed {seed})", flush=True)
                done = True
                break
        os.unlink(path)
        if done:
            break
    if not done:
        print(f"m={m} q={q} P={P}: not found", flush=True)
