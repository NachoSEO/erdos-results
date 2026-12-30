"""Fast W(y) (smallest failing prime first, like cov.W) for all y up to Y; checks M subset W(y)."""
import sys, json
Y=int(sys.argv[1])
spf=list(range(Y+1))
for i in range(2,int(Y**.5)+1):
    if spf[i]==i:
        for j in range(i*i,Y+1,i):
            if spf[j]==j: spf[j]=i
def fac(n):
    f={}
    while n>1:
        p=spf[n]; e=0
        while n%p==0: n//=p; e+=1
        f[p]=e
    return f
F=[None,None]+[fac(n) for n in range(2,Y+1)]
primes=[p for p in range(2,Y+1) if spf[p]==p]
def W(y):
    alive=bytearray(y+1); 
    for i in range(2,y+1): alive[i]=1
    # cnt[p][e]
    cnt={}
    for n in range(2,y+1):
        for p,e in F[n].items():
            d=cnt.setdefault(p,{}); d[e]=d.get(e,0)+1
    while True:
        done=True
        for p in sorted(cnt):
            d=cnt[p]
            if not d: continue
            t=max(d); 
            if d[t]<p:
                pe=p**t
                for n in range(pe,y+1,pe):
                    if alive[n]:
                        alive[n]=0
                        for q,e in F[n].items():
                            cnt[q][e]-=1
                            if cnt[q][e]==0: del cnt[q][e]
                done=False; break
        if done: break
    return [n for n in range(2,y+1) if alive[n]]
M=[2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 24, 28, 30, 35, 36, 40, 42, 45, 48, 56, 60, 63, 70]
rows=[]; bad=[]
for y in range(2,Y+1):
    w=W(y)
    if y in set(w):
        rows.append((y,len(w)))
        if y>=80 and not set(M)<=set(w): bad.append(y)
json.dump(rows,open(f'wrows_{Y}.json','w'))
print('rows',len(rows),'bad',bad[:20],len(bad))
print(rows[:45])
