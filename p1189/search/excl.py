"""Search driver: for given k and y range, exclude every candidate k-set with max y (Lemma 1 or a
covering proper subset). Writes coverings to covers.txt (modulus:residue ...). Usage:
  excl.py k ystop [tlim]   -> processes all y < ystop with y in W(y), |W(y)| >= k"""
import sys, itertools, time, json, os
from cov import W, find_cover, covers, lcm_list
from sympy import factorint
k=int(sys.argv[1]); ystop=int(sys.argv[2]); tlim=int(sys.argv[3]) if len(sys.argv)>3 else 10
CF='covers.txt'
def load():
    C=[]
    if os.path.exists(CF):
        for line in open(CF):
            if line.strip():
                C.append({int(a):int(b) for a,b in (t.split(':') for t in line.split())})
    return C
C=load()
fac={n:factorint(n) for n in range(2,400)}
def lemma1_ok(S):
    top={}
    for s in S:
        for p,e in fac[s].items():
            if e>top.get(p,(0,0))[0]: top[p]=(e,1)
            elif e==top[p][0]: top[p]=(e,top[p][1]+1)
    return all(c>=p for p,(e,c) in top.items())
def minimize(res):
    T=sorted(res)
    for s in sorted(T,reverse=True):
        if len(T)<=2: break
        r=find_cover([x for x in T if x!=s], 2)
        if isinstance(r,dict): T=[x for x in T if x!=s]; res=r
    return res
stats={}
for y in range(2,ystop):
    w=W(y)
    if y not in w or len(w)<k: continue
    rest=[x for x in w if x!=y]; d=len(w)-k
    idx={x:i for i,x in enumerate(w)}
    cm=[(sum(1<<idx[n] for n in c), c) for c in C if all(n in idx for n in c)]
    full=(1<<len(w))-1
    n_c=n_l=n_cov=0; t0=time.time()
    for D in itertools.combinations(rest,d):
        n_c+=1
        S=[x for x in w if x not in D]
        if not lemma1_ok(S): n_l+=1; continue
        Sm=full & ~sum(1<<idx[x] for x in D)
        if any((m & ~Sm)==0 and m!=Sm for m,_ in cm): n_cov+=1; continue
        found=None
        for s in sorted(S,reverse=True):
            r=find_cover([x for x in S if x!=s], tlim)
            if isinstance(r,dict): found=r; break
        if found is None:
            print(f"UNRESOLVED k={k} y={y} S={S}", flush=True)
            json.dump({'k':k,'y':y,'S':S}, open(f'unresolved_k{k}.json','w'))
            print(json.dumps(stats)); sys.exit(0)
        found=minimize(found)
        C.append(found)
        with open(CF,'a') as f: f.write(' '.join(f'{n}:{a}' for n,a in sorted(found.items()))+'\n')
        cm=[(sum(1<<idx[n] for n in c), c) for c in C if all(n in idx for n in c)]
        n_cov+=1
    stats[y]=(n_c,n_l,n_cov)
    print(f"k={k} y={y} |W|={len(w)} candidates={n_c} lemma1={n_l} covered={n_cov} coverings={len(C)} {time.time()-t0:.1f}s", flush=True)
print(f"DONE k={k}: m(k) >= {ystop} (all y < {ystop} excluded)", flush=True)
