// Enumerate k distinct integers b_1<...<b_k whose pairwise sums all lie in [1,2N].
// Output each distinct sum-set once: 16-byte mask (bit s-1 <-> sum s) followed by one realising k-tuple (int8 each).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int k,N,M; int b[16];
u128 *tab; int8_t *tup; size_t cap, cnt=0;
static inline size_t h(u128 x){ uint64_t a=(uint64_t)x, c=(uint64_t)(x>>64); uint64_t z=a*0x9E3779B97F4A7C15ULL ^ (c+0x632BE59BD9B4E019ULL)*0xBF58476D1CE4E5B9ULL; z^=z>>31; return z&(cap-1);}
void add(u128 m){ size_t i=h(m); while(tab[i]){ if(tab[i]==m) return; i=(i+1)&(cap-1);} tab[i]=m; for(int j=0;j<k;j++) tup[i*k+j]=(int8_t)b[j]; cnt++; if(cnt*2>cap){fprintf(stderr,"table full\n");exit(1);} }
void rec(int i, u128 mask){
  if(i==k){ add(mask); return; }
  int lo=b[i-1]+1;
  if(lo < 1-b[0]) lo = 1-b[0];
  for(int x=lo; x + b[i-1] <= M; x++){
    if(i<k-1 && x+(x+1)>M) break;
    u128 m2=mask;
    for(int j=0;j<i;j++){ int s=b[j]+x; m2|=((u128)1)<<(s-1); }
    b[i]=x; rec(i+1,m2);
  }
}
int main(int argc,char**argv){ k=atoi(argv[1]); N=atoi(argv[2]); M=2*N; if(M>126||k>15){return 1;}
  cap=1ULL<<atoi(argv[3]); tab=calloc(cap,sizeof(u128)); tup=calloc(cap*k,1);
  for(int x=1-M; 2*x+1<=M; x++){ b[0]=x; rec(1,0); }
  fprintf(stderr,"k=%d N=%d distinct masks=%zu\n",k,N,cnt);
  FILE*f=fopen(argv[4],"wb"); for(size_t i=0;i<cap;i++) if(tab[i]){ fwrite(&tab[i],sizeof(u128),1,f); fwrite(&tup[i*k],1,k,f);} fclose(f); return 0; }
