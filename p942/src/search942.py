#!/usr/bin/env python3
"""Search for n with many powerful numbers strictly between n^2 and (n+1)^2.
Forces a set S of squarefree b: for each b in S some a has n^2 < a^2 b^3 < (n+1)^2,
i.e. n = floor(a*b^1.5). Lattice in (n, c_1..c_m): coordinates (n/X, n - c_i*beta_i);
box (0,1) x (-1,0)^m. LLL (sympy), then C enumeration (enum942), exact re-check here."""
import sys, json, math, subprocess, time, argparse
import mpmath as mp
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ, QQ
from math import isqrt

def squarefree_list(B):
    sf = bytearray([1])*(B+1); sf[0]=0; sf[1]=0
    p=2
    while p*p<=B:
        for q in range(p*p,B+1,p*p): sf[q]=0
        p+=1
    return [b for b in range(2,B+1) if sf[b]]

def icbrt(x):
    if x<0: raise ValueError
    r=int(round(x**(1/3))) if x<2**1000 else 1<<((x.bit_length()+2)//3)
    while r**3>x: r-=1
    while (r+1)**3<=x: r+=1
    return r

def hit(n,b):
    """exact: is there a with n^2 < a^2 b^3 < (n+1)^2 ? returns a or 0"""
    b3=b**3
    a=isqrt(((n+1)**2-1)//b3)
    return a if a*a*b3>n*n else 0

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--m',type=int,required=True)
    ap.add_argument('--forced',type=str,default='')
    ap.add_argument('--X',type=str,required=True)
    ap.add_argument('--kmin',type=int,required=True)
    ap.add_argument('--bmax',type=int,default=2000)
    ap.add_argument('--Q',type=int,default=48)
    ap.add_argument('--out',type=str,required=True)
    ap.add_argument('--enum',type=str,default='./enum942')
    ap.add_argument('--lll',type=str,default='c')
    ap.add_argument('--lllbin',type=str,default='./lll')
    ap.add_argument('--step',type=int,default=30)
    ap.add_argument('--maxbox',type=int,default=0)
    ap.add_argument('--maxnode',type=int,default=0)
    a=ap.parse_args()
    bs=squarefree_list(a.bmax)
    if a.forced:
        S=[int(t) for t in a.forced.split(',')]
    else:
        S=bs[:a.m]
    rest=[b for b in bs if b not in S]
    order=S+rest
    m=len(S); D=m+1
    mp.mp.dps=60+int(float(a.X.split('e')[1]) if 'e' in a.X else len(a.X))
    X=int(mp.nint(mp.mpf(a.X))) if ('e' in a.X or '.' in a.X) else int(a.X)
    lx=math.log10(X)
    mp.mp.dps=int(lx)+60
    bits=X.bit_length()+80
    scale=1<<bits
    beta=[mp.mpf(b)**mp.mpf(1.5) for b in order]
    t0=time.time()
    if a.lll=='sympy':
        rows=[[int(mp.nint(mp.mpf(scale)/X))]+[scale]*m]
        for i in range(m):
            r=[0]*D; r[i+1]=-int(mp.nint(scale*beta[i])); rows.append(r)
        Mx=DomainMatrix(rows,(D,D),ZZ)
        R,Tm=Mx.lll_transform(delta=QQ(99,100))
        Tl=[[int(z) for z in row] for row in Tm.to_list()]
    else:
        # progressive floating LLL with exact recomputation of coordinates at each stage
        Tl=[[int(i==j) for j in range(D)] for i in range(D)]
        lX2=X.bit_length()
        stages=list(range(a.step,lX2,a.step))+[None,None]
        for st in stages:
            eps = (mp.mpf(1)/X) if st is None else mp.mpf(2)**(-st)
            Vs=[]
            for j in range(D):
                n_j=Tl[j][0]
                Vs.append([float(mp.mpf(n_j)*eps)]+[float(n_j-Tl[j][i+1]*beta[i]) for i in range(m)])
            inp=str(D)+'\n'+'\n'.join(' '.join(repr(z) for z in row) for row in Vs)+'\n'
            pr=subprocess.run([a.lllbin],input=inp,capture_output=True,text=True)
            if pr.returncode!=0: raise SystemExit('lll failed: '+pr.stderr[-300:])
            Um=[[int(z) for z in ln.split()] for ln in pr.stdout.strip().splitlines()]
            Tl=[[sum(Um[r][q]*Tl[q][c] for q in range(D)) for c in range(D)] for r in range(D)]
    tl=time.time()-t0
    # exact coordinates of reduced vectors
    Vf=[]; nj=[]
    for j in range(D):
        n_j=int(Tl[j][0]); c=[int(Tl[j][i+1]) for i in range(m)]
        nj.append(n_j)
        coords=[mp.mpf(n_j)/X]+[n_j-c[i]*beta[i] for i in range(m)]
        Vf.append([float(z) for z in coords])
    maxc=max(abs(z) for row in Vf for z in row)
    target=[0.5]+[-0.5]*m
    NB=len(order)
    two64=mp.mpf(2)**64
    thr=[]
    for i,b in enumerate(order):
        th=int(mp.floor(two64*(1-1/beta[i])))
        thr.append(min(th,2**64-1))
    res=[]
    for j in range(D):
        rowr=[]
        for i,b in enumerate(order):
            q=mp.mpf(nj[j])/beta[i]
            f=q-mp.floor(q)
            v=int(mp.floor(f*two64))
            rowr.append(v % (1<<64))
        res.append(rowr)
    lines=[str(D)]
    for row in Vf: lines.append(' '.join(repr(z) for z in row))
    lines.append(' '.join(repr(z) for z in target))
    lines.append(f"{NB} {m} {a.kmin} {a.Q} {a.maxbox} {a.maxnode}")
    lines.append(' '.join(str(z) for z in thr))
    for row in res: lines.append(' '.join(str(z) for z in row))
    inp='\n'.join(lines)+'\n'
    import os
    if os.environ.get('DUMPIN'): open(os.environ['DUMPIN'],'w').write(inp)
    t1=time.time()
    pr=subprocess.run([a.enum],input=inp,capture_output=True,text=True)
    te=time.time()-t1
    cands=[]; histline=''
    for ln in pr.stdout.splitlines():
        if ln.startswith('C '):
            parts=ln.split(); h=int(parts[1]); xs=[int(z) for z in parts[2:]]
            n=sum(xx*nn for xx,nn in zip(xs,nj))
            cands.append((n,h))
        elif ln.startswith('H '): histline=ln
    # exact verification over b <= bmax
    out=[]
    for n,h in sorted(set(cands)):
        wit=[(hit(n,b),b) for b in bs]
        wit=[(aa,b) for aa,b in wit if aa]
        forced_ok=all(hit(n,b) for b in S)
        out.append({'n':str(n),'hits_float':h,'hits_exact_bmax':len(wit),'forced_ok':forced_ok,'witnesses':[[str(aa),b] for aa,b in wit]})
    meta={'S':S,'m':m,'X':str(X),'kmin':a.kmin,'bmax':a.bmax,'lll_s':round(tl,2),'enum_s':round(te,2),'maxcoord':maxc,'hist':histline,'ncand':len(out)}
    json.dump({'meta':meta,'cands':out},open(a.out,'w'))
    print(json.dumps(meta))
    best={}
    for c in out:
        k=c['hits_exact_bmax']
        n=int(c['n'])
        if k not in best or n<best[k]: best[k]=n
    for k in sorted(best): print(' k=%d min n=%d (%.3e)'%(k,best[k],best[k]))
    if pr.stderr: print('STDERR',pr.stderr[:3000])
main()
