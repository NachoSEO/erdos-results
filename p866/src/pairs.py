import sys, subprocess, numpy as np, itertools
def masks(k,N):
    fn=f'pat_{k}_{N}.bin'  # run from a scratch dir containing the compiled ./enum
    subprocess.run(['./enum',str(k),str(N),'25',fn],check=True,stderr=subprocess.DEVNULL)
    rec=np.dtype([('lo','<u8'),('hi','<u8'),('b','i1',(k,))])
    r=np.fromfile(fn,dtype=rec); return [int(a)|(int(b)<<64) for a,b in zip(r['lo'],r['hi'])], r['b']
for k in range(4,12):
    N=2*k-4; M=2*N; ms,B=masks(k,N)
    hp=[(x,y) for x,y in itertools.combinations(range(1,M+1),2) if all((m>>(x-1)&1) or (m>>(y-1)&1) for m in ms)]
    # single elements: for each x, is there a config avoiding x?
    single=[x for x in range(1,M+1) if all(m>>(x-1)&1 for m in ms)]
    print(f'k={k} N={N} configs={len(ms)} common={single} hitting_pairs={hp}',flush=True)
