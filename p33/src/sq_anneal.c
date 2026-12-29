// Finder only (the claims rest on the explicit sets in data/witnesses.json, checked by verify.py).
// Simulated annealing for Erdős #33 square-completion sets: look for D ⊆ [0,N], |D| = k, with
// D + {m^2 : m >= 0} ⊇ [0,N]; whenever [0,N] is covered, raise N and continue.
// Cost = number of uncovered integers in [0,N]. Moves replace one offset, 70% of the time by
// h - m^2 for a random hole h. Temperature falls linearly from 0.65 to 0.05 over 4e6 moves.
// Usage: sq_anneal k N0 seed maxsec [initial offsets...]
// Output: "k <k> N <N> D <offsets...>" for the best reach found, or "k <k> none".
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>
static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double urand(void){ return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
#define MAXN 20000
static int cov[MAXN + 1], D[512], k, N;
static int holes;
static void add(int d, int s){ for (int m = 0; d + m * m <= N; m++){ int n = d + m * m;
  if (s > 0){ if (cov[n]++ == 0) holes--; } else { if (--cov[n] == 0) holes++; } } }
static int delta_replace(int old, int nw){ // change in the number of holes if offset old -> nw
  int dh = 0;
  for (int m = 0; old + m * m <= N; m++){ int n = old + m * m; if (cov[n] == 1) dh++; }
  for (int m = 0; old + m * m <= N; m++) cov[old + m * m]--;
  for (int m = 0; nw + m * m <= N; m++){ int n = nw + m * m; if (cov[n] == 0) dh--; }
  for (int m = 0; old + m * m <= N; m++) cov[old + m * m]++;
  return dh;
}
static void rebuild(void){ memset(cov, 0, sizeof(int) * (N + 1)); holes = N + 1; for (int i = 0; i < k; i++) add(D[i], 1); }
int main(int argc, char **argv){
  if (argc < 5){ fprintf(stderr, "usage: %s k N0 seed maxsec [init...]\n", argv[0]); return 1; }
  k = atoi(argv[1]); N = atoi(argv[2]); rs = 88172645463325252ULL ^ (uint64_t)atoll(argv[3]) * 0x9E3779B97F4A7C15ULL;
  double maxsec = atof(argv[4]);
  int ni = argc - 5;
  for (int i = 0; i < k; i++) D[i] = i < ni ? atoi(argv[5 + i]) : (int)(rnd() % (N + 1));
  clock_t t0 = clock(); int bestN = -1; int bestD[512];
  while (1){
    for (int i = 0; i < k; i++) if (D[i] > N) D[i] = rnd() % (N + 1);
    rebuild();
    double T = 1.0; long it = 0; int found = 0;
    long maxit = 4000000;
    while (it < maxit){
      it++;
      if (holes == 0){ found = 1; break; }
      int i = rnd() % k; int nw;
      if (urand() < 0.7){
        int h; do { h = rnd() % (N + 1); } while (cov[h]);
        int mm = (int)sqrt((double)h); int m = rnd() % (mm + 1); nw = h - m * m;
      } else nw = rnd() % (N + 1);
      if (nw == D[i]) continue;
      int dh = delta_replace(D[i], nw);
      if (dh <= 0 || urand() < exp(-dh / T)){ add(D[i], -1); D[i] = nw; add(nw, 1); }
      T = 0.6 * (1.0 - (double)it / maxit) + 0.05;
      if ((it & 4095) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > maxsec) break;
    }
    if (found){ bestN = N; memcpy(bestD, D, sizeof(int) * k);
      int n = N + 1; while (1){ int ok = 0; for (int j = 0; j < k && !ok; j++){ int r = n - bestD[j]; if (r >= 0){ int m = (int)sqrt((double)r); while (m * m > r) m--; while ((m + 1) * (m + 1) <= r) m++; if (m * m == r) ok = 1; } } if (!ok) break; bestN = n; n++; }
      N = bestN + 1;
    } else {
      for (int r = 0; r < 3; r++) D[rnd() % k] = rnd() % (N + 1);
    }
    if ((double)(clock() - t0) / CLOCKS_PER_SEC > maxsec) break;
  }
  if (bestN >= 0){
    for (int a = 0; a < k; a++) for (int b = a + 1; b < k; b++) if (bestD[b] < bestD[a]){ int t = bestD[a]; bestD[a] = bestD[b]; bestD[b] = t; }
    printf("k %d N %d D", k, bestN); for (int i = 0; i < k; i++) printf(" %d", bestD[i]); printf("\n");
  } else printf("k %d none\n", k);
  return 0;
}
