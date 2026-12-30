"""Small-n controls against plain geng -f (squarefree = C4-free graphs), compared as sets of isomorphism classes.

1. Unpruned chain (gen.py --unpruned) == geng -f for L(n,e), n = 11..15, e = ex(n)-3 .. ex(n).
2. Pruned chain (class C(n,e,k) + max degree + reachability filter): every top level L(n,e) (all graphs, as requested)
   equals geng -f, for tops near the extremal number.
3. Every intermediate pruned level equals what geng -f gives after the same class/degree/vector filter (c4ext filter):
   this checks the extension step and the canonical construction path, level by level.
4. Star method (star_run.py) == geng -f for several (n,e), and the nested star (--nested) for two of them.
usage: controls_small.py"""
import os, subprocess, sys, glob
from gen import EX
HERE = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable
D = os.path.join(HERE, 'data')


def canon(lines):
    out = subprocess.run(['labelg', '-qg'], input=''.join(l + '\n' for l in lines), capture_output=True, text=True, check=True).stdout
    return set(out.split())


_cache = {}
def geng(n, e):
    if (n, e) not in _cache:
        _cache[(n, e)] = subprocess.run(['geng', '-fq', str(n), f'{e}:{e}'], capture_output=True, text=True,
                                        check=True).stdout.split()
    return _cache[(n, e)]


def rd(p):
    return open(p).read().split()


ok = True
def report(name, a, b):
    global ok
    same = canon(a) == canon(b)
    ok &= same
    print(f"{'OK ' if same else 'BAD'} {name}: {len(a)} vs geng {len(b)}", flush=True)


# 1. unpruned chain
for n in range(11, 16):
    tops = ','.join(f"{n}:{e}" for e in range(EX[n] - 3, EX[n] + 1))
    subprocess.run([PY, os.path.join(HERE, 'gen.py'), f'ctl_unpruned_{n}', tops, '--unpruned', '--procs', '2'], check=True, stdout=subprocess.DEVNULL)
    for e in range(EX[n] - 3, EX[n] + 1):
        report(f"unpruned L({n},{e})", rd(f"{D}/ctl_unpruned_{n}/L_{n}_{e}.g6"), geng(n, e))

# 2.+3. pruned chain with reachability filter
for n, es in ((14, (25, 26, 27)), (15, (27, 28, 29, 30)), (16, (31, 32, 33))):
    tag = f'ctl_pruned_{n}'
    tops = ','.join(f"{n}:{e}" for e in es)
    subprocess.run([PY, os.path.join(HERE, 'gen.py'), tag, tops, '--procs', '2'], check=True, stdout=subprocess.DEVNULL)
    for e in es:
        report(f"pruned top L({n},{e})", rd(f"{D}/{tag}/L_{n}_{e}.g6"), geng(n, e))
    import json
    sizes = json.load(open(f"{D}/{tag}/sizes.json"))
    dmax = int(open(f"{D}/{tag}/log.txt").readline().split('DMAX=')[1].split()[0])
    for key, (k, s) in sorted(sizes.items(), key=lambda kv: tuple(map(int, kv[0].split(',')))):
        m, e = map(int, key.split(','))
        if m < 11 or m == n:
            continue
        g = subprocess.run(['geng', '-fq', f'-d{max(k, 0)}', f'-D{dmax}', str(m), f'{e}:{e}'], capture_output=True, check=True).stdout
        f = subprocess.run([os.path.join(HERE, 'c4ext'), 'filter', str(k), str(dmax), f"{D}/{tag}/L_{m}_{e}.allow"],
                           input=g, capture_output=True, check=True).stdout.decode().split()
        report(f"pruned level C({m},{e},k={k}) [top n={n}]", rd(f"{D}/{tag}/L_{m}_{e}.g6"), f)

# 4. star method
for n, e in ((14, 26), (14, 27), (15, 28), (15, 29), (15, 30), (16, 31), (16, 32), (16, 33)):
    subprocess.run([PY, os.path.join(HERE, 'star_run.py'), str(n), str(e), '--procs', '2', '--tag', f'ctl_star_{n}_{e}'],
                   check=True, stdout=subprocess.DEVNULL)
    report(f"star L({n},{e})", rd(f"{D}/ctl_star_{n}_{e}/L_{n}_{e}.g6"), geng(n, e))

for n, e in ((15, 28), (16, 31)):
    subprocess.run([PY, os.path.join(HERE, 'star_run.py'), str(n), str(e), '--nested', '--procs', '2', '--tag', f'ctl_nested_{n}_{e}'],
                   check=True, stdout=subprocess.DEVNULL)
    report(f"nested star L({n},{e})", rd(f"{D}/ctl_nested_{n}_{e}/L_{n}_{e}.g6"), geng(n, e))

print("ALL CONTROLS OK" if ok else "SOME CONTROL FAILED")
sys.exit(0 if ok else 1)
