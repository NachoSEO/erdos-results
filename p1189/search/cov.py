"""Covering-system tools for #1189 searches (search side; the certificate checker is separate)."""
import subprocess, os, tempfile
from math import gcd
from sympy import factorint
def lcm_list(S):
    L=1
    for s in S: L=L*s//gcd(L,s)
    return L
def W(y):
    S=set(range(2,y+1))
    while True:
        L=lcm_list(S)
        for p,e in sorted(factorint(L).items()):
            pe=p**e; mult=[s for s in S if s%pe==0]
            if len(mult)<p: S-=set(mult); break
        else: return sorted(S)
def lemma1_ok(S):
    L=lcm_list(S)
    for p,e in factorint(L).items():
        pe=p**e
        if sum(1 for s in S if s%pe==0)<p: return False
    return True
def find_cover(T, tlim=10, tmpdir='.'):
    """Return dict modulus->residue covering Z, None if UNSAT, 'unknown' on timeout."""
    T=sorted(T); L=lcm_list(T)
    var={}; v=0
    for n in T:
        for a in range(n): v+=1; var[(n,a)]=v
    cl=[]
    for n in T:
        xs=[var[(n,a)] for a in range(n)]
        cl.append(xs)
        s=[]
        for i in range(len(xs)-1): v+=1; s.append(v)
        for i in range(len(xs)-1):
            cl.append([-xs[i], s[i]])
            if i>0: cl.append([-s[i-1], s[i]]); cl.append([-xs[i], -s[i-1]])
        cl.append([-xs[-1], -s[-1]])
    cl.append([var[(T[-1],0)]])
    for t in range(L): cl.append([var[(n,t%n)] for n in T])
    fd,path=tempfile.mkstemp(suffix='.cnf',dir=tmpdir); os.close(fd)
    with open(path,'w') as f:
        f.write(f"p cnf {v} {len(cl)}\n")
        f.write(''.join(' '.join(map(str,c))+' 0\n' for c in cl))
    r=subprocess.run(['nice','-n','10','kissat','-q',f'--time={int(tlim)}',path],capture_output=True,text=True)
    os.remove(path)
    if 's SATISFIABLE' in r.stdout:
        lits=set()
        for line in r.stdout.splitlines():
            if line.startswith('v '): lits|={int(x) for x in line[2:].split() if int(x)>0}
        res={n:next(a for a in range(n) if var[(n,a)] in lits) for n in T}
        assert covers(res)
        return res
    if 's UNSATISFIABLE' in r.stdout: return None
    return 'unknown'
def covers(res):
    L=lcm_list(list(res))
    cov=bytearray(L)
    for n,a in res.items():
        for t in range(a%n,L,n): cov[t]=1
    return all(cov)
