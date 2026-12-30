/*
 * anneal.c - simulated annealing search for n-point subsets of an integer box
 * with many triangles of one fixed doubled area D (|det(q-p, r-p)| = D).
 *
 * Usage: anneal n D B steps seed restarts [init_file]
 *   n        number of points
 *   D        target doubled area (positive integer)
 *   B        box side: points lie in {0..B-1}^2
 *   steps    annealing steps per restart
 *   seed     RNG seed
 *   restarts number of restarts (each from init_file if given, else random)
 *   init_file optional: one line "x,y x,y ..." with n points (shifted into box)
 *
 * Output: lines "BEST n D count x,y x,y ..." for the best set found overall,
 * after a full O(n^3) recount that must agree with the incremental count.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

#define MAXN 128
#define MAXB 64

static int n, D, B;
static int px[MAXN], py[MAXN];
static unsigned char occ[MAXB][MAXB];
static uint64_t rng_state;

static uint64_t rng(void) {
    rng_state ^= rng_state << 13;
    rng_state ^= rng_state >> 7;
    rng_state ^= rng_state << 17;
    return rng_state;
}
static double urand(void) { return (rng() >> 11) * (1.0 / 9007199254740992.0); }

/* number of pairs {j,k} (both != skip) with |det(Pj - c, Pk - c)| == D */
static int count_at(int cx, int cy, int skip) {
    int dx[MAXN], dy[MAXN], m = 0, cnt = 0;
    for (int j = 0; j < n; j++) {
        if (j == skip) continue;
        dx[m] = px[j] - cx; dy[m] = py[j] - cy; m++;
    }
    for (int j = 0; j < m; j++) {
        int xj = dx[j], yj = dy[j];
        for (int k = j + 1; k < m; k++) {
            int d = xj * dy[k] - dx[k] * yj;
            cnt += (d == D) | (d == -D);
        }
    }
    return cnt;
}

static long full_count(void) {
    long c = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            for (int k = j + 1; k < n; k++) {
                long d = (long)(px[j] - px[i]) * (py[k] - py[i]) - (long)(px[k] - px[i]) * (py[j] - py[i]);
                if (d == D || d == -D) c++;
            }
    return c;
}

static void random_init(void) {
    memset(occ, 0, sizeof occ);
    int side = (int)ceil(sqrt((double)n)) + 2;
    if (side > B) side = B;
    int off = (B - side) / 2;
    for (int i = 0; i < n; i++) {
        int x, y;
        do { x = off + (int)(rng() % side); y = off + (int)(rng() % side); } while (occ[x][y]);
        occ[x][y] = 1; px[i] = x; py[i] = y;
    }
}

static int init_from(const char *line) {
    int xs[MAXN], ys[MAXN], m = 0;
    const char *s = line;
    while (*s && m < MAXN) {
        int x, y, len;
        if (sscanf(s, " %d,%d%n", &x, &y, &len) != 2) break;
        xs[m] = x; ys[m] = y; m++; s += len;
    }
    if (m != n) return 0;
    int minx = 1 << 30, miny = 1 << 30, maxx = -(1 << 30), maxy = -(1 << 30);
    for (int i = 0; i < m; i++) {
        if (xs[i] < minx) minx = xs[i];
        if (ys[i] < miny) miny = ys[i];
        if (xs[i] > maxx) maxx = xs[i];
        if (ys[i] > maxy) maxy = ys[i];
    }
    int ox = (B - (maxx - minx + 1)) / 2 - minx, oy = (B - (maxy - miny + 1)) / 2 - miny;
    memset(occ, 0, sizeof occ);
    for (int i = 0; i < m; i++) {
        px[i] = xs[i] + ox; py[i] = ys[i] + oy;
        if (px[i] < 0 || py[i] < 0 || px[i] >= B || py[i] >= B || occ[px[i]][py[i]]) return 0;
        occ[px[i]][py[i]] = 1;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "usage: anneal n D B steps seed restarts [init_file]\n");
        return 2;
    }
    n = atoi(argv[1]); D = atoi(argv[2]); B = atoi(argv[3]);
    long steps = atol(argv[4]);
    rng_state = (uint64_t)atoll(argv[5]) * 0x9E3779B97F4A7C15ULL + 1;
    int restarts = atoi(argv[6]);
    char initline[1 << 14] = {0};
    if (argc > 7) {
        FILE *f = fopen(argv[7], "r");
        if (!f || !fgets(initline, sizeof initline, f)) { fprintf(stderr, "bad init file\n"); return 2; }
        fclose(f);
    }
    if (n < 3 || n > MAXN || B > MAXB || B * B < n || D <= 0) { fprintf(stderr, "bad args\n"); return 2; }

    int bestx[MAXN], besty[MAXN];
    long best = -1;
    for (int r = 0; r < restarts; r++) {
        if (initline[0]) { if (!init_from(initline)) { fprintf(stderr, "init does not fit\n"); return 2; } }
        else random_init();
        long cur = full_count();
        long rbest = cur;
        int rbx[MAXN], rby[MAXN];
        memcpy(rbx, px, sizeof(int) * n); memcpy(rby, py, sizeof(int) * n);
        double T0 = initline[0] ? 0.6 : 3.0, T1 = 0.05;
        for (long s = 0; s < steps; s++) {
            double T = T0 * pow(T1 / T0, (double)s / steps);
            int i = (int)(rng() % n);
            int nx, ny;
            if (rng() & 1) {
                int a = (int)(rng() % n);
                nx = px[a] + (int)(rng() % 5) - 2; ny = py[a] + (int)(rng() % 5) - 2;
            } else {
                nx = px[i] + (int)(rng() % 7) - 3; ny = py[i] + (int)(rng() % 7) - 3;
            }
            if (nx < 0 || ny < 0 || nx >= B || ny >= B || occ[nx][ny]) continue;
            int lose = count_at(px[i], py[i], i);
            int gain = count_at(nx, ny, i);
            int delta = gain - lose;
            if (delta >= 0 || urand() < exp(delta / T)) {
                occ[px[i]][py[i]] = 0; occ[nx][ny] = 1;
                px[i] = nx; py[i] = ny; cur += delta;
                if (cur > rbest) {
                    rbest = cur;
                    memcpy(rbx, px, sizeof(int) * n); memcpy(rby, py, sizeof(int) * n);
                }
            }
        }
        memcpy(px, rbx, sizeof(int) * n); memcpy(py, rby, sizeof(int) * n);
        long chk = full_count();
        if (chk != rbest) { fprintf(stderr, "MISMATCH incremental %ld full %ld\n", rbest, chk); return 3; }
        printf("RESTART %d n=%d D=%d count=%ld\n", r, n, D, rbest);
        fflush(stdout);
        if (rbest > best) {
            best = rbest;
            memcpy(bestx, rbx, sizeof(int) * n); memcpy(besty, rby, sizeof(int) * n);
        }
    }
    printf("BEST %d %d %ld", n, D, best);
    for (int i = 0; i < n; i++) printf(" %d,%d", bestx[i], besty[i]);
    printf("\n");
    return 0;
}
