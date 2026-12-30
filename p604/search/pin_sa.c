/* Simulated annealing for locally k-distance subsets of the triangular lattice.
   Point (q,r) in axial coordinates; squared distance of a difference (a,b) is a*a+a*b+b*b.
   Candidate pool: the M lattice points closest to a chosen centre (lattice point, triangle
   centroid, or edge midpoint). State: an n-subset S of the pool. Cost: sum over x in S of
   max(0, d(x)-k), where d(x) is the number of distinct nonzero distances from x to S.
   Usage: pin_sa k n M centre(0|1|2) seed iters [T0]
   Prints a witness (list of q r) when cost 0 is reached. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return rs; }
static inline double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }

typedef struct { int q,r; long key; } P;
static int cmpP(const void*a,const void*b){ long x=((P*)a)->key, y=((P*)b)->key; return (x>y)-(x<y); }
static int cmpl(const void*a,const void*b){ long x=*(long*)a, y=*(long*)b; return (x>y)-(x<y); }

int main(int argc,char**argv){
  if(argc<7){fprintf(stderr,"usage\n");return 1;}
  int k=atoi(argv[1]), n=atoi(argv[2]), M=atoi(argv[3]), ct=atoi(argv[4]);
  rs=strtoull(argv[5],0,10)*2654435761ULL+12345; long iters=atol(argv[6]);
  double T0 = argc>7? atof(argv[7]) : 0.6;
  /* centre in units of 1/6 */
  int cq6 = ct==0?0:(ct==1?2:3), cr6 = ct==0?0:(ct==1?2:0);
  int Rg = (int)(sqrt((double)M)*1.2)+4;
  P *all = malloc(sizeof(P)*(2*Rg+1)*(2*Rg+1)); int na=0;
  for(int q=-Rg;q<=Rg;q++) for(int r=-Rg;r<=Rg;r++){
    long a=6*q-cq6, b=6*r-cr6; all[na].q=q; all[na].r=r;
    /* tie-break deterministically by angle-free integer mix */
    all[na].key = (a*a+a*b+b*b)*1000003L + ((q*7919L+r*104729L)%1000003+1000003)%1000003; na++; }
  qsort(all,na,sizeof(P),cmpP);
  if(M>na){fprintf(stderr,"M too big\n");return 1;}
  /* distance classes */
  long *nv = malloc(sizeof(long)*M*M); int nn=0;
  for(int i=0;i<M;i++) for(int j=i+1;j<M;j++){ long a=all[i].q-all[j].q, b=all[i].r-all[j].r; nv[nn++]=a*a+a*b+b*b; }
  qsort(nv,nn,sizeof(long),cmpl); int D=0; for(int i=0;i<nn;i++) if(i==0||nv[i]!=nv[i-1]) nv[D++]=nv[i];
  int *cls = malloc(sizeof(int)*M*M);
  for(int i=0;i<M;i++) for(int j=0;j<M;j++){ if(i==j){cls[i*M+j]=-1;continue;}
    long a=all[i].q-all[j].q, b=all[i].r-all[j].r, v=a*a+a*b+b*b; int lo=0,hi=D-1;
    while(lo<hi){int mid=(lo+hi)/2; if(nv[mid]<v) lo=mid+1; else hi=mid;} cls[i*M+j]=lo; }
  int *cnt = calloc((size_t)M*D,sizeof(int)); int *dc=calloc(M,sizeof(int));
  char *in=calloc(M,1); int *sel=malloc(sizeof(int)*n), *uns=malloc(sizeof(int)*M), *pos=malloc(sizeof(int)*M);
  for(int i=0;i<M;i++){ in[i]= i<n; }
  int ns=0,nu=0; for(int i=0;i<M;i++){ if(in[i]){sel[ns]=i;pos[i]=ns++;} else {uns[nu]=i;pos[i]=nu++;} }
  for(int s=0;s<ns;s++){ int y=sel[s]; for(int x=0;x<M;x++) if(x!=y){ int c=cls[x*M+y]; if(cnt[(size_t)x*D+c]++==0) dc[x]++; } }
  #define EXC(d) ((d)>k?(d)-k:0)
  long cost=0; for(int s=0;s<ns;s++) cost+=EXC(dc[sel[s]]);
  long best=cost; double T=T0;
  for(long it=0; it<iters && cost>0; it++){
    T = T0*(1.0 - (double)it/iters) + 0.02;
    int si=rnd()%ns, ui=rnd()%nu; int s=sel[si], u=uns[ui];
    long c0=cost;
    /* remove s */
    for(int x=0;x<M;x++) if(x!=s){ int c=cls[x*M+s]; if(--cnt[(size_t)x*D+c]==0){ dc[x]--; if(in[x]) cost += EXC(dc[x])-EXC(dc[x]+1);} }
    cost -= EXC(dc[s]); in[s]=0;
    for(int x=0;x<M;x++) if(x!=u){ int c=cls[x*M+u]; if(cnt[(size_t)x*D+c]++==0){ dc[x]++; if(in[x]) cost += EXC(dc[x])-EXC(dc[x]-1);} }
    in[u]=1; cost += EXC(dc[u]);
    long dl=cost-c0;
    if(dl<=0 || urand()<exp(-dl/T)){ sel[si]=u; uns[ui]=s; pos[u]=si; pos[s]=ui; if(cost<best){best=cost;} }
    else { /* revert */
      for(int x=0;x<M;x++) if(x!=u){ int c=cls[x*M+u]; if(--cnt[(size_t)x*D+c]==0) dc[x]--; }
      in[u]=0;
      for(int x=0;x<M;x++) if(x!=s){ int c=cls[x*M+s]; if(cnt[(size_t)x*D+c]++==0) dc[x]++; }
      in[s]=1; cost=c0; }
  }
  if(cost==0){
    int mx=0; for(int s=0;s<ns;s++) if(dc[sel[s]]>mx) mx=dc[sel[s]];
    printf("FOUND k=%d n=%d M=%d centre=%d maxpin=%d\n",k,n,M,ct,mx);
    for(int s=0;s<ns;s++) printf("%d %d\n",all[sel[s]].q,all[sel[s]].r);
    return 0;
  }
  printf("FAIL k=%d n=%d M=%d centre=%d best=%ld\n",k,n,M,ct,best); return 2;
}
