"""Driver: for each prime P in the list, find a covering of [1, m] with primes q..P, where
m = nextprime(P) - 1 (so the covering restricts to every n in [P, m]). Uses cover_ls (C)."""
import json, subprocess, sys
from gen_certs import primes_upto

exe, q, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
Ps = [int(a) for a in sys.argv[4:]]
try:
    covers = json.load(open(out))
except FileNotFoundError:
    covers = {}
allp = primes_upto(10000)
for P in Ps:
    m = next(p for p in allp if p > P) - 1
    key = f"{m}_{q}"
    if key in covers:
        continue
    for seed in range(1, 40):
        r = subprocess.run([exe, str(m), str(q), str(P), str(seed), "3000000"], capture_output=True, text=True)
        if r.returncode == 0:
            res = {l.split()[0]: int(l.split()[1]) for l in r.stdout.strip().splitlines()}
            covers[key] = {"n": m, "q": q, "max_prime": P, "residues": res}
            json.dump(covers, open(out, "w"), indent=0)
            print(f"m={m} q={q} P={P}: found (seed {seed})", flush=True)
            break
        print(f"m={m} q={q} P={P}: seed {seed} failed: {r.stderr.strip()}", flush=True)
