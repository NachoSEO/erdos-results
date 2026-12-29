/* enum942.c: Fincke-Pohst enumeration of lattice points in a box, for Erdos #942 witness search.
   Input (stdin, text):
     D
     D rows of D doubles: reduced basis vectors (coordinates)
     D doubles: target t (box centre); box is t + (-1/2, 1/2)^D
     NB  m  kmin  Q
     NB doubles thr (as uint64 decimal) -- hit iff residue > thr[b]
     D rows of NB uint64: residue of n_j / beta_b mod 1, scaled by 2^64
   The first m entries of the residue table are the forced b's (guaranteed by the box).
   Output: lines "C hits x_0 ... x_{D-1}" for candidates with >= kmin hits among the NB b's,
   and a final histogram line "H count..." over box points. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#define MAXD 128
static int D, NB, M, KMIN, Q; static long long MAXBOX=0, MAXNODE=0; static int STOP=0;
static double V[MAXD][MAXD], T[MAXD], Bs[MAXD], MU[MAXD][MAXD], U[MAXD];
static uint64_t *RES; static uint64_t *THR;
static long x[MAXD];
static uint64_t RP[MAXD+1][64]; static long long nnode=0, lvl[MAXD]; static double LG[MAXD]; static int QL;
static double BST[MAXD][MAXD], H[MAXD][MAXD], Y[MAXD+1][MAXD]; /* Y[i] = projection of (point - t) on span(b*_i..) */
static long long nleaf=0, nbox=0, hist[MAXD*4+200];
static double R2;
static void leaf(void){
  nleaf++;
  double *p=Y[0];
  for(int i=0;i<D;i++){ double d=p[i]; if(d<=-0.5||d>=0.5) return; }
  nbox++; if(MAXBOX && nbox>=MAXBOX) STOP=1;
  int hits=M; int lim = QL;
  for(int b=M;b<lim;b++){
    if(RP[0][b-M]>THR[b]) hits++;
  }
  if(hits+3>=KMIN){
    for(int b=lim;b<NB;b++){
      uint64_t r=0; for(int j=0;j<D;j++) r += (uint64_t)x[j]*RES[(size_t)j*NB+b];
      if(r>THR[b]) hits++;
    }
  }
  hist[hits]++;
  if(hits>=KMIN){
    printf("C %d",hits); for(int j=0;j<D;j++) printf(" %ld",x[j]); printf("\n"); fflush(stdout);
  }
}
static void rec(int i, double l){
  double c=U[i];
  for(int j=i+1;j<D;j++) c -= MU[j][i]*(x[j]-U[j]);
  double rem=R2-l; if(rem<0) return;
  double w=sqrt(rem/Bs[i]);
  double lo=c-w, hi=c+w;
  if(c-LG[i]>lo) lo=c-LG[i]; if(c+LG[i]<hi) hi=c+LG[i];
  double *Yp=Y[i+1];
  for(int k=0;k<D;k++){
    double bk=BST[i][k], h=H[i][k]+1e-9, y=Yp[k];
    if(fabs(bk)<1e-300){ if(fabs(y)>h) return; continue; }
    double a1=c+(-h-y)/bk, a2=c+(h-y)/bk;
    if(a1>a2){double tq=a1;a1=a2;a2=tq;}
    if(a1>lo) lo=a1; if(a2<hi) hi=a2;
    if(lo>hi) return;
  }
  long xlo=(long)ceil(lo), xhi=(long)floor(hi);
  if(xlo>xhi) return;
  long c0=(long)nearbyint(c); if(c0<xlo) c0=xlo; if(c0>xhi) c0=xhi;
  long cnt=xhi-xlo+1;
  for(long t=0; t<cnt*2+2 && !STOP; t++){
    long xi = (t&1)? c0-(t+1)/2 : c0+t/2;
    if(xi<xlo||xi>xhi){ if(c0-(t+1)/2<xlo && c0+t/2>xhi) break; continue; }
    x[i]=xi;
    double d=xi-c;
    double *Yn=Y[i];
    for(int k=0;k<D;k++) Yn[k]=Yp[k]+d*BST[i][k];
    nnode++; lvl[i]++; if(MAXNODE && nnode>=MAXNODE) STOP=1;
    { uint64_t xu=(uint64_t)xi; const uint64_t *Rr=RES+(size_t)i*NB+M; uint64_t *a=RP[i], *b=RP[i+1];
      for(int q=0;q<QL-M;q++) a[q]=b[q]+xu*Rr[q]; }
    if(i==0) leaf(); else rec(i-1,l+d*d*Bs[i]);
  }
}
int main(void){
  if(scanf("%d",&D)!=1) return 1;
  for(int i=0;i<D;i++) for(int k=0;k<D;k++) scanf("%lf",&V[i][k]);
  for(int k=0;k<D;k++) scanf("%lf",&T[k]);
  scanf("%d %d %d %d %lld %lld",&NB,&M,&KMIN,&Q,&MAXBOX,&MAXNODE);
  THR=malloc(sizeof(uint64_t)*NB); RES=malloc(sizeof(uint64_t)*(size_t)NB*D);
  for(int b=0;b<NB;b++) scanf("%llu",(unsigned long long*)&THR[b]);
  for(int j=0;j<D;j++) for(int b=0;b<NB;b++) scanf("%llu",(unsigned long long*)&RES[(size_t)j*NB+b]);
  /* Gram-Schmidt */
  double Bst[MAXD][MAXD];
  for(int i=0;i<D;i++){
    for(int k=0;k<D;k++) Bst[i][k]=V[i][k];
    for(int j=0;j<i;j++){
      double dot=0; for(int k=0;k<D;k++) dot+=V[i][k]*Bst[j][k];
      MU[i][j]=dot/Bs[j];
      for(int k=0;k<D;k++) Bst[i][k]-=MU[i][j]*Bst[j][k];
    }
    double n2=0; for(int k=0;k<D;k++) n2+=Bst[i][k]*Bst[i][k]; Bs[i]=n2;
  }
  /* u = coordinates of T in basis V: solve sum_j u_j V[j] = T via GS: */
  {
    double tt[MAXD]; for(int k=0;k<D;k++) tt[k]=T[k];
    double tau[MAXD];
    for(int i=0;i<D;i++){ double dot=0; for(int k=0;k<D;k++) dot+=T[k]*Bst[i][k]; tau[i]=dot/Bs[i]; }
    /* T = sum_i tau_i b*_i ; b*_i = V_i - sum_{j<i} mu_ij b*_j. Back-substitute u from top */
    for(int i=D-1;i>=0;i--){
      double s=tau[i];
      for(int j=i+1;j<D;j++) s-=MU[j][i]*U[j];
      U[i]=s;
    }
    (void)tt;
  }
  for(int i=0;i<D;i++) for(int k=0;k<D;k++) BST[i][k]=Bst[i][k];
  /* H[i][k] = 1/2 * || proj_{W_i}(e_k) ||_1, W_i = span(b*_i..b*_{D-1}) */
  for(int i=0;i<D;i++) for(int k=0;k<D;k++){
    double s=0;
    for(int q=0;q<D;q++){ double v=0; for(int j=i;j<D;j++) v+=Bst[j][k]/Bs[j]*Bst[j][q]; s+=fabs(v); }
    H[i][k]=0.5*s;
  }
  for(int i=0;i<D;i++){ double s1=0; for(int k=0;k<D;k++) s1+=fabs(Bst[i][k]); LG[i]=s1/(2*Bs[i])+1e-9; }
  fprintf(stderr,"GS:"); for(int i=0;i<D;i++) fprintf(stderr," %.3g",sqrt(Bs[i])); fprintf(stderr,"\n");
  R2 = D/4.0 * 1.0000001;
  memset(Y[D],0,sizeof(Y[D]));
  QL = Q<NB?Q:NB; if(QL-M>64) QL=M+64; memset(RP[D],0,sizeof(RP[D]));
  rec(D-1,0.0);
  printf("H nodes %lld leaves %lld box %lld :",nnode,nleaf,nbox);
  for(int h=0;h<=NB && h<MAXD*4+200;h++) if(hist[h]) printf(" %d:%lld",h,hist[h]);
  printf("\n");
  fprintf(stderr,"levels:"); for(int i=D-1;i>=0;i--) fprintf(stderr," %lld",lvl[i]); fprintf(stderr,"\n");
  return 0;
}
