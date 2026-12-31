"""Build one subtree of an exclusion certificate, so that one n can use several cores.

usage: gen_sub.py N A B DEPTH OUTDIR
Runs the generator's build() (same LP, same rounding, same branching on the smallest unfixed
prime) on the subproblem with a_7 = A and a_11 = B fixed, allowing at most DEPTH fixed primes
in all, and writes OUTDIR/sub_N_A_B.json = {"n", "a7", "a11", "depth", "node" (null if not
closed), "lp", "sec"}. assemble.py joins the subtrees under a mirror root on 7 and a full branch
on 11. The proof does not depend on this code: verify.py and verify2.py check the joined tree.
"""
import json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_certs as G

n, a7, a11, depth, outdir = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
os.makedirs(outdir, exist_ok=True)
# Scheduling only (does not change any output): OUTDIR/MIN_DEPTH raises the depth limit of jobs started
# later; OUTDIR/SKIP_N drops the jobs of N; a job whose closed result already exists is skipped; a lock file keeps two queues off one job.
if os.path.exists(os.path.join(outdir, "MIN_DEPTH")):
    depth = max(depth, int(open(os.path.join(outdir, "MIN_DEPTH")).read()))
if os.path.exists(os.path.join(outdir, f"SKIP_{n}")):
    sys.exit(0)
final = os.path.join(outdir, f"sub_{n}_{a7}_{a11}.json")
if os.path.exists(final) and json.load(open(final))["node"] is not None:
    sys.exit(0)
try:
    lock = os.open(os.path.join(outdir, f".lock_{n}_{a7}_{a11}"), os.O_CREAT | os.O_EXCL)
except FileExistsError:
    sys.exit(0)
primes_all = [p for p in G.primes_upto(n) if p >= 7]
covered = frozenset(x for x in range(1, n + 1) if x % 7 == a7 or x % 11 == a11)
t0 = time.time()
node = G.build(n, primes_all, [(7, a7), (11, a11)], covered, depth)
dt = time.time() - t0
res = {"n": n, "a7": a7, "a11": a11, "depth": depth, "node": node, "lp": G.stats["lp"], "sec": round(dt, 1)}
tmp = os.path.join(outdir, f".sub_{n}_{a7}_{a11}.tmp")
json.dump(res, open(tmp, "w"))
os.replace(tmp, final)
os.close(lock)
os.remove(os.path.join(outdir, f".lock_{n}_{a7}_{a11}"))
print(f"n={n} a7={a7} a11={a11} depth<={depth}: {'closed' if node else 'NOT closed'}, {G.stats['lp']} LPs, {dt:.1f}s", flush=True)
