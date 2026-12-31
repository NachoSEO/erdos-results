# N=2k-3 and N=2k-2: list hitting triples (sets of 3 sums meeting every configuration's sum set), and check no hitting pair.
import sys, subprocess, numpy as np, itertools
def masks(k,N):
    fn=f'pat_{k}_{N}.bin'  # run from a scratch dir containing the compiled ./enum
    subprocess.run(['./enum',str(k),str(N),'25',fn],check=True,stderr=subprocess.DEVNULL)
    rec=np.dtype([('lo','<u8'),('hi','<u8'),('b','i1',(k,))])
    r=np.fromfile(fn,dtype=rec); return np.array([int(a)|(int(b)<<64) for a,b in zip(r['lo'],r['hi'])],dtype=object)
for k in range(5,11):
  for N in (2*k-3,2*k-2):
    M=2*N; ms=list(masks(k,N))
    # reduce to minimal masks
    ms=sorted(set(ms),key=lambda m:bin(m).count('1'))
    mins=[]
    for m in ms:
        if not any((p & m)==p for p in mins): mins.append(m)
    hp=[(x,y) for x,y in itertools.combinations(range(1,M+1),2) if all(m>>(x-1)&1 or m>>(y-1)&1 for m in mins)]
    ht=[t for t in itertools.combinations(range(1,M+1),3) if all(any(m>>(x-1)&1 for x in t) for m in mins)]
    sym=[t for t in ht if t[1]==N or t[1]==N+1]
    print(f'k={k} N={N} minimal={len(mins)} pairs={hp} ntriples={len(ht)} triples_with_middle_N_or_N+1={sym[:30]}',flush=True)
