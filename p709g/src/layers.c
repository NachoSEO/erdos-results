/* Exact layer sizes of the centred quadratic-residue configuration of Theorem 1.
   d in [0,Q), beta_d = ((d^2 + lam d) mod Q) - lam d, layer j = {beta_d + j d}.
   Usage: layers Q t lam   -> prints |Y_j|, the sum, and the Theorem 1 bound is checked
   separately by gr709.py.  Exit code 0 iff sum < Q (deficient). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: layers Q t lam\n"); return 2; }
  long long Q = atoll(argv[1]); int t = atoi(argv[2]); int lam = atoi(argv[3]);
  long long total = 0;
  for (int j = 0; j < t; j++) {
    long long lo = (j < lam) ? (long long)(j - lam) * (Q - 1) : 0;
    long long hi = Q - 1 + ((j > lam) ? (long long)(j - lam) * (Q - 1) : 0);
    long long span = hi - lo + 1, cnt = 0;
    uint8_t *bm = calloc(span / 8 + 1, 1);
    if (!bm) { fprintf(stderr, "out of memory\n"); return 2; }
    for (long long d = 0; d < Q; d++) {
      __int128 v = (__int128)d * d + (__int128)lam * d;
      long long r = (long long)(v % Q);
      long long y = r + (long long)(j - lam) * d - lo;
      if (y < 0 || y >= span) { fprintf(stderr, "range error\n"); return 2; }
      if (!(bm[y >> 3] & (1 << (y & 7)))) { bm[y >> 3] |= (uint8_t)(1 << (y & 7)); cnt++; }
    }
    free(bm);
    total += cnt;
  }
  printf("Q=%lld t=%d lam=%d exact_sum=%lld %s\n", Q, t, lam, total, total < Q ? "DEFICIENT" : "NOT-DEFICIENT");
  return total < Q ? 0 : 1;
}
