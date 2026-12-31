"""Parallel driver for rhox: keeps a pool of Golomb rulers, and for target n in a range runs
rhox jobs whose cap is strictly below the best bound the pool gives at n, guided by the pool's
best ruler for n - 1 or n (or unguided).  Every ruler rhox prints is re-checked here (Golomb,
starts at 0, strictly increasing) before it enters the pool.

Usage: python3 ladder.py POOL LO HI WORKERS SLICE_SECONDS TOTAL_SECONDS [EXE] [WEIGHTS]
WEIGHTS (optional): "a-b:w,c-d:w" repeats targets in a..b w times per cycle.
POOL lines: "tag: b_0,b_1,...,b_m".  Heuristic: failure excludes nothing."""
import os, random, subprocess, sys, time
from fractions import Fraction
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

POOL, LO, HI, WORKERS, SLICE, TOTAL = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
EXE = sys.argv[7] if len(sys.argv) > 7 else os.path.join(os.path.dirname(os.path.abspath(POOL)), 'rhox')
WORK = os.path.join(os.path.dirname(os.path.abspath(POOL)), 'jobs')
os.makedirs(WORK, exist_ok=True)
lock = threading.Lock()
WEIGHTS = sys.argv[8] if len(sys.argv) > 8 else ''
JARTOX = []


def is_golomb(b):
    if b[0] != 0 or any(b[i] >= b[i + 1] for i in range(len(b) - 1)):
        return False
    seen = set()
    for j in range(len(b)):
        for i in range(j):
            d = b[j] - b[i]
            if d in seen:
                return False
            seen.add(d)
    return True


def load_pool():
    pool = []
    for line in open(POOL):
        if ':' in line:
            tag, marks = line.split(':', 1)
            try:
                pool.append((tag.strip(), list(map(int, marks.replace(',', ' ').split()))))
            except ValueError:
                pass
    return pool


def prefix_max(b):
    out, m = [None], Fraction(0)
    for k in range(1, len(b)):
        m = max(m, Fraction(b[k], k * k))
        out.append(m)
    return out


def best_table(pool, nmax):
    best = {}
    for tag, b in pool:
        pm = prefix_max(b)
        for n in range(1, min(len(b) - 1, nmax) + 1):
            if n not in best or pm[n] < best[n][0]:
                best[n] = (pm[n], tag, b)
    return best


def run_job(n, args, jobid):
    path = os.path.join(WORK, f'job_{int(time.time())}_{jobid}_n{n}.out')   # kept, so no ruler is lost if the driver stops
    with open(path, 'w') as f:
        subprocess.run(['nice', '-n', '10', EXE, '-n', str(n)] + args, stdout=f)
    out = open(path).read()
    found = []
    for line in out.split('\n'):
        if line.startswith('ruler:'):
            found.append(list(map(int, line.split()[1:])))
    return n, args, found, out.strip().split('\n')[-1] if out.strip() else ''


def make_job(n, best):
    cur = best.get(n)
    if cur is None:
        P, Q, strict = 25000, 10000, 0
    else:
        P, Q, strict = cur[0].numerator, cur[0].denominator, 1
    mix = {'pfree': 0.6, 'noise': [20, 50, 100], 'per': [1000, 3000, 10000]}
    mixfile = os.path.join(os.path.dirname(os.path.abspath(POOL)), 'mix.json')
    if os.path.exists(mixfile):   # re-read before every job, so the mix can be tuned without a restart
        import json
        try:
            mix.update(json.load(open(mixfile)))
        except ValueError:
            pass
    noise = random.choice(mix['noise'])
    per = random.choice(mix['per'])
    args = ['-P', str(P), '-Q', str(Q), '-strict', str(strict), '-noise', str(noise), '-per', str(per),
            '-time', str(SLICE), '-seed', str(random.randrange(1, 10 ** 9))]
    # free randomised restarts (best in tests at these caps), else a guide from the pool
    mode = random.random()
    src = None
    pf = mix['pfree']; rest = 1 - pf
    if mode < pf:
        pass
    elif mode < pf + 0.375 * rest and (n - 1) in best:
        src = best[n - 1][2][:n]          # best (n-1)-ruler as a guide for the first n-1 marks
    elif mode < pf + 0.625 * rest and (n + 1) in best:
        src = best[n + 1][2][:n + 1]      # prefix of the best (n+1)-ruler
    elif mode < pf + 0.8 * rest and n in best:
        src = best[n][2][:n + 1]
    elif JARTOX:
        src = random.choice(JARTOX)[:n + 1]   # jartox11's published rulers (n = 50..60) as guides
    if src is not None:
        gpath = os.path.join(WORK, f'g_{n}_{random.randrange(10 ** 9)}.txt')
        with open(gpath, 'w') as f:
            f.write(' '.join(map(str, src)))
        gmax = random.choice([n, n - 5, n - 10, n - 20, 40])
        m = random.choice([0, 0, 20, 30])
        args += ['-g', gpath, '-gmax', str(gmax), '-m', str(m)]
    return args


def main():
    t0 = time.time()
    log = open(os.path.join(os.path.dirname(os.path.abspath(POOL)), 'ladder.log'), 'a')
    targets = []
    if WEIGHTS:
        for part in WEIGHTS.split(','):
            rng_, w = part.split(':'); a, c = map(int, rng_.split('-'))
            targets += list(range(a, c + 1)) * int(w)
    else:
        targets = list(range(LO, HI + 1))
    random.shuffle(targets)
    JARTOX.extend(b for t, b in load_pool() if t.startswith('jartox11_n') and int(t.split('_n')[1]) >= 50)
    jobid = 0
    with ThreadPoolExecutor(WORKERS) as ex:
        futs = set()
        ti = 0
        while True:
            workers = WORKERS
            try:   # the number of parallel jobs can be lowered (or raised) live via mix.json
                import json
                workers = int(json.load(open(os.path.join(os.path.dirname(os.path.abspath(POOL)), 'mix.json'))).get('workers', WORKERS))
            except (OSError, ValueError):
                pass
            while len(futs) < workers and time.time() - t0 < TOTAL - SLICE:
                with lock:
                    best = best_table(load_pool(), HI)
                n = targets[ti % len(targets)]; ti += 1
                futs.add(ex.submit(run_job, n, make_job(n, best), jobid)); jobid += 1
            if not futs:
                break
            done = next(as_completed(futs))
            futs.remove(done)
            n, args, found, last = done.result()
            with lock:
                pool = load_pool()
                before = best_table(pool, HI)
                new = []
                for b in found:
                    if is_golomb(b):
                        new.append(b)
                    else:
                        print('REJECTED non-Golomb output', n, file=log, flush=True)
                if new:
                    fd = os.open(POOL, os.O_WRONLY | os.O_APPEND)
                    for b in new:   # one write() per line, so concurrent drivers cannot interleave lines
                        os.write(fd, f"rhox_n{n}_{int(time.time())}: {','.join(map(str, b))}\n".encode())
                    os.close(fd)
                    after = best_table(load_pool(), HI)
                    imp = [k for k in range(LO, HI + 1) if k in after and (k not in before or after[k][0] < before[k][0])]
                    msg = f"{time.strftime('%H:%M:%S')} n={n} improved " + ' '.join(f"{k}:{float(after[k][0]):.5f}" for k in imp)
                    print(msg, flush=True); print(msg, file=log, flush=True)
                print(f"{time.strftime('%H:%M:%S')} done n={n} {' '.join(a for a in args if not a.startswith(WORK))} -> {last}", file=log, flush=True)
    best = best_table(load_pool(), HI)
    for k in range(LO, HI + 1):
        if k in best:
            print(k, best[k][0], f"{float(best[k][0]):.6f}", best[k][1])


if __name__ == '__main__':
    main()
