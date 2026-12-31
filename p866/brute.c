/* Independent exact check of a_k(N) (largest subset of [1,2N] containing the pairwise sums of no k distinct
 * integers) with no SAT solver.  a_k(N) = 2N - tau, where tau is the least size of a set T of [1,2N] meeting the
 * pairwise-sum set of every configuration (k distinct integers whose pairwise sums all lie in [1,2N]).
 * tau is found by iterative deepening: a hitting set of size t exists iff, for the configuration with the fewest
 * sums among those not yet hit, one of its sums can be added and the rest completed with t-1 more elements.
 * Usage: ./brute k N        prints  k N configs tau a_k(N) g_k(N) and one optimal avoiding set. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int k, N, M;
static u128 *cfg; static size_t ncfg = 0, capc = 1 << 20;
static int b[20];
static int popc(u128 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }
static void push(u128 m) { if (ncfg == capc) { capc *= 2; cfg = realloc(cfg, capc * sizeof(u128)); } cfg[ncfg++] = m; }
/* plain recursion over b_1 < ... < b_k; every sum checked directly against [1,M] */
static void gen(int i) {
  if (i == k) {
    u128 m = 0;
    for (int p = 0; p < k; p++) for (int q = p + 1; q < k; q++) { int s = b[p] + b[q]; if (s < 1 || s > M) return; m |= (u128)1 << (s - 1); }
    push(m); return;
  }
  for (int x = (i ? b[i - 1] + 1 : -M); x <= M; x++) {
    int ok = 1;
    for (int p = 0; p < i; p++) { int s = b[p] + x; if (s < 1 || s > M) { ok = 0; break; } }
    if (!ok) { if (i && b[i - 1] + x > M) break; continue; }
    b[i] = x; gen(i + 1);
  }
}
static u128 found;
static int dfs(u128 *list, size_t n, int t, u128 chosen) {
  if (n == 0) { found = chosen; return 1; }
  if (t == 0) return 0;
  size_t best = 0; int bp = 999;
  for (size_t i = 0; i < n; i++) { int c = popc(list[i]); if (c < bp) { bp = c; best = i; } }
  u128 m = list[best];
  u128 *sub = malloc(n * sizeof(u128));
  for (int s = 0; s < M; s++) if (m >> s & 1) {
    u128 bit = (u128)1 << s; size_t r = 0;
    for (size_t i = 0; i < n; i++) if (!(list[i] & bit)) sub[r++] = list[i];
    if (dfs(sub, r, t - 1, chosen | bit)) { free(sub); return 1; }
  }
  free(sub); return 0;
}
int main(int argc, char **argv) {
  k = atoi(argv[1]); N = atoi(argv[2]); M = 2 * N; cfg = malloc(capc * sizeof(u128));
  gen(0);
  int t = 0;
  while (!dfs(cfg, ncfg, t, 0)) t++;
  int a = M - t;
  printf("k=%d N=%d configurations=%zu tau=%d a=%d g=%d avoiding_set=", k, N, ncfg, t, a, a - N + 1);
  for (int s = 0; s < M; s++) if (!(found >> s & 1)) printf("%d%s", s + 1, s + 1 < M ? "," : "");
  printf("\n"); return 0;
}
