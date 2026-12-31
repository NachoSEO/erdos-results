# For each k, N: number of configurations, common sums (in every sum set), min hitting set size tau = 2N - a_k(N).
import sys, subprocess, numpy as np, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
def masks(k,N):
    fn=f'pat_{k}_{N}.bin'  # run from a scratch dir containing the compiled ./enum
    subprocess.run(['./enum',str(k),str(N),'24',fn],check=True,stderr=subprocess.DEVNULL)
    rec=np.dtype([('lo','<u8'),('hi','<u8'),('b','i1',(k,))])
    r=np.fromfile(fn,dtype=rec); return [int(a)|(int(b)<<64) for a,b in zip(r['lo'],r['hi'])], r['b']
def tau(ms,M):
    if not ms: return 0
    for t in range(1,M+1):
        S=Cadical153()
        for m in ms: S.add_clause([s+1 for s in range(M) if m>>s&1])
        enc=CardEnc.atmost(lits=list(range(1,M+1)),bound=t,top_id=M,encoding=EncType.seqcounter)
        for c in enc.clauses: S.add_clause(c)
        if S.solve():
            mod=S.get_model(); return t,[v for v in range(1,M+1) if mod[v-1]>0]
k0,k1=int(sys.argv[1]),int(sys.argv[2])
for k in range(k0,k1+1):
    for N in range(k-2,2*k-1):
        M=2*N; ms,B=masks(k,N)
        common=None
        for m in ms: common = m if common is None else common & m
        com=[s+1 for s in range(M) if common and common>>s&1]
        t=tau(ms,M) if ms else (0,[])
        print(f'k={k} N={N} configs={len(ms)} common={com} tau={t[0]} g={N+1-t[0]} hit={t[1]}',flush=True)
