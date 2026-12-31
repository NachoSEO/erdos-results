# Largest A in [1,2N] containing the pairwise sums of no k distinct integers. CEGAR with CaDiCaL 1.5.3 (pysat).
# Writes res_k{k}_N{N}.json: witness A, the final list of configurations (k-tuples) used as cuts.
import sys, numpy as np, time, subprocess, json
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
k=int(sys.argv[1]); N=int(sys.argv[2]); M=2*N
fn=f'm{k}_{N}.bin'
subprocess.run(['./enum',str(k),str(N),'25',fn],check=True,stderr=subprocess.DEVNULL)
t=time.time()
rec=np.dtype([('lo','<u8'),('hi','<u8'),('b','i1',(k,))])
raw=np.fromfile(fn,dtype=rec)
lo,hi,B=raw['lo'],raw['hi'],raw['b']
def violated(A):
    al=np.uint64(A & ((1<<64)-1)); ah=np.uint64(A>>64)
    return np.nonzero(((lo & al)==lo) & ((hi & ah)==hi))[0]
def elems(i):
    m=int(lo[i])|(int(hi[i])<<64); return [s+1 for s in range(M) if m>>s&1]
cuts=[]; cutb=[]
def exists(size):
    if size>M: return None
    S=Cadical153()
    enc=CardEnc.atleast(lits=list(range(1,M+1)),bound=size,top_id=M,encoding=EncType.seqcounter)
    for c in enc.clauses: S.add_clause(c)
    for c in cuts: S.add_clause(c)
    while True:
        if not S.solve(): return None
        mod=S.get_model(); A=0
        for v in range(1,M+1):
            if mod[v-1]>0: A|=1<<(v-1)
        bad=violated(A)
        if len(bad)==0: return A
        for i in bad[:200]:
            c=[-s for s in elems(i)]; cuts.append(c); cutb.append([int(x) for x in B[i]]); S.add_clause(c)
best=None; size=1
while True:
    A=exists(size)
    if A is None: break
    best=A; size=bin(A).count('1')+1
a=bin(best).count('1')
W=[s+1 for s in range(M) if best>>s&1]
json.dump({'k':k,'N':N,'max_avoiding':a,'g':a-N+1,'witness':W,'cut_tuples':cutb,'n_masks':int(len(lo))},open(f'res_k{k}_N{N}.json','w'))
print(f'k={k} N={N} masks={len(lo)} max_avoiding={a} g={a-N+1} cuts={len(cuts)} time={time.time()-t:.1f}s',flush=True)
