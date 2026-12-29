/* lll.c: floating-point LLL (delta = 0.99) on a real basis, returning the integer transform U
   with reduced = U * input. Used stage by stage on bases whose exact coordinates are recomputed
   in high precision by the Python driver, so each call only sees a moderately conditioned basis.
   stdin: D, then D rows of D doubles. stdout: D rows of D integers (U). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#define MAXD 128
static int D;
static double B[MAXD][MAXD], Bst[MAXD][MAXD], mu[MAXD][MAXD], Bn[MAXD];
static __int128 U[MAXD][MAXD];
static void gs_row(int i){
  for(int k=0;k<D;k++) Bst[i][k]=B[i][k];
  for(int j=0;j<i;j++){
    double dot=0; for(int k=0;k<D;k++) dot+=B[i][k]*Bst[j][k];
    mu[i][j]=dot/Bn[j];
    for(int k=0;k<D;k++) Bst[i][k]-=mu[i][j]*Bst[j][k];
  }
  double s=0; for(int k=0;k<D;k++) s+=Bst[i][k]*Bst[i][k]; Bn[i]=s;
}
static void size_reduce(int i){
  for(int j=i-1;j>=0;j--){
    double q=nearbyint(mu[i][j]);
    if(q!=0){
      for(int k=0;k<D;k++) B[i][k]-=q*B[j][k];
      __int128 qi=(__int128)q;
      for(int k=0;k<D;k++){ U[i][k]-=qi*U[j][k];
        if(U[i][k]>((__int128)1<<100)||U[i][k]<-((__int128)1<<100)){fprintf(stderr,"overflow\n");exit(2);} }
      for(int l=0;l<=j;l++) mu[i][l]-= (l==j)? q : q*mu[j][l];
    }
  }
}
static void print128(__int128 v){
  char buf[64]; int p=63; buf[p]=0; int neg=v<0; unsigned __int128 u=neg?-(unsigned __int128)v:(unsigned __int128)v;
  if(u==0) buf[--p]='0'; while(u){ buf[--p]='0'+(int)(u%10); u/=10; }
  if(neg) buf[--p]='-'; fputs(buf+p,stdout);
}
int main(void){
  if(scanf("%d",&D)!=1) return 1;
  for(int i=0;i<D;i++) for(int k=0;k<D;k++) scanf("%lf",&B[i][k]);
  for(int i=0;i<D;i++) for(int k=0;k<D;k++) U[i][k]=(i==k);
  gs_row(0);
  int i=1; long iters=0;
  while(i<D){
    iters++;
    gs_row(i);
    size_reduce(i);
    gs_row(i);
    if(Bn[i] < (0.99 - mu[i][i-1]*mu[i][i-1])*Bn[i-1]){
      for(int k=0;k<D;k++){ double t=B[i][k]; B[i][k]=B[i-1][k]; B[i-1][k]=t; __int128 tu=U[i][k]; U[i][k]=U[i-1][k]; U[i-1][k]=tu; }
      i = (i>1)? i-1 : 1;
      gs_row(i-1);
    } else i++;
    if(iters>50000000){fprintf(stderr,"too many iterations\n");return 3;}
  }
  for(int a=0;a<D;a++){ for(int k=0;k<D;k++){ if(k) putchar(' '); print128(U[a][k]); } putchar('\n'); }
  fprintf(stderr,"lll iters %ld\n",iters);
  return 0;
}
