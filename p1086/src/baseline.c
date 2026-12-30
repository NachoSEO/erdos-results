/*
 * baseline.c - lower bounds for g(n) that follow from simple public constructions,
 * used only as a comparison for the annealing results.
 *
 * For each n in [NMIN, NMAX] it reports, over all positive doubled areas D:
 *   grid  : the best full rectangular grid a x b with a*b = n;
 *   hex   : the best "lattice hexagon" {(x,y) in Z^2 : 0<=x<=a, 0<=y<=b, c<=y-x<=d}
 *           with exactly n points (a, b <= HMAX); these are the affine images of
 *           convex regions of the triangular lattice bounded by its three directions;
 *   greedy: start from a given witness (file, one line "x,y x,y ..."), repeatedly add the
 *           integer point (within distance 3 of the bounding box) that maximises the
 *           best single-area count; report each size reached.
 *
 * Usage: baseline NMIN NMAX HMAX [witness_file]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXP 256
#define MAXD 4096

static int hist[MAXD];

/* best count over all positive doubled areas; *bestD receives the smallest D attaining it */
static int best_count(int m, const int *x, const int *y, int *bestD) {
    memset(hist, 0, sizeof hist);
    for (int i = 0; i < m; i++)
        for (int j = i + 1; j < m; j++)
            for (int k = j + 1; k < m; k++) {
                int d = (x[j] - x[i]) * (y[k] - y[i]) - (x[k] - x[i]) * (y[j] - y[i]);
                if (d < 0) d = -d;
                if (d > 0 && d < MAXD) hist[d]++;
                else if (d >= MAXD) { fprintf(stderr, "area too large\n"); exit(3); }
            }
    int b = 0, bd = 0;
    for (int d = 1; d < MAXD; d++) if (hist[d] > b) { b = hist[d]; bd = d; }
    if (bestD) *bestD = bd;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: baseline NMIN NMAX HMAX [witness]\n"); return 2; }
    int nmin = atoi(argv[1]), nmax = atoi(argv[2]), hmax = atoi(argv[3]);
    int x[MAXP], y[MAXP];
    int gridbest[MAXP] = {0}, gridD[MAXP] = {0}, gridA[MAXP] = {0};
    int hexbest[MAXP] = {0}, hexD[MAXP] = {0}, hexpar[MAXP][4];
    for (int n = nmin; n <= nmax; n++) {
        for (int a = 1; a <= n; a++) {
            if (n % a) continue;
            int b = n / a, m = 0, bd;
            if (a > b) continue;
            for (int i = 0; i < a; i++) for (int j = 0; j < b; j++) { x[m] = i; y[m] = j; m++; }
            int c = best_count(m, x, y, &bd);
            if (c > gridbest[n]) { gridbest[n] = c; gridD[n] = bd; gridA[n] = a; }
        }
    }
    for (int a = 0; a <= hmax; a++)
        for (int b = a; b <= hmax; b++)
            for (int c = -a; c <= b; c++)
                for (int d = c; d <= b; d++) {
                    int m = 0;
                    for (int i = 0; i <= a; i++)
                        for (int j = 0; j <= b; j++)
                            if (j - i >= c && j - i <= d) { if (m < MAXP) { x[m] = i; y[m] = j; } m++; }
                    if (m < nmin || m > nmax) continue;
                    int bd, cnt = best_count(m, x, y, &bd);
                    if (cnt > hexbest[m]) {
                        hexbest[m] = cnt; hexD[m] = bd;
                        hexpar[m][0] = a; hexpar[m][1] = b; hexpar[m][2] = c; hexpar[m][3] = d;
                    }
                }
    for (int n = nmin; n <= nmax; n++) {
        printf("n=%d grid=%d", n, gridbest[n]);
        if (gridbest[n]) printf("(%dx%d,D=%d)", gridA[n], n / gridA[n], gridD[n]);
        printf(" hex=%d", hexbest[n]);
        if (hexbest[n]) printf("(a=%d,b=%d,c=%d,d=%d,D=%d)", hexpar[n][0], hexpar[n][1], hexpar[n][2], hexpar[n][3], hexD[n]);
        printf("\n");
    }
    if (argc > 4) {
        FILE *f = fopen(argv[4], "r");
        char line[1 << 14];
        if (!f || !fgets(line, sizeof line, f)) { fprintf(stderr, "bad witness\n"); return 2; }
        fclose(f);
        int m = 0, len; const char *s = line;
        while (m < MAXP && sscanf(s, " %d,%d%n", &x[m], &y[m], &len) == 2) { m++; s += len; }
        int bd, c0 = best_count(m, x, y, &bd);
        printf("greedy start m=%d count=%d D=%d\n", m, c0, bd);
        while (m < nmax) {
            int minx = 1 << 20, maxx = -(1 << 20), miny = 1 << 20, maxy = -(1 << 20);
            for (int i = 0; i < m; i++) {
                if (x[i] < minx) minx = x[i];
                if (x[i] > maxx) maxx = x[i];
                if (y[i] < miny) miny = y[i];
                if (y[i] > maxy) maxy = y[i];
            }
            int bestc = -1, bx = 0, by = 0, bD = 0;
            for (int cx = minx - 3; cx <= maxx + 3; cx++)
                for (int cy = miny - 3; cy <= maxy + 3; cy++) {
                    int used = 0;
                    for (int i = 0; i < m; i++) if (x[i] == cx && y[i] == cy) { used = 1; break; }
                    if (used) continue;
                    x[m] = cx; y[m] = cy;
                    int dd, c = best_count(m + 1, x, y, &dd);
                    if (c > bestc) { bestc = c; bx = cx; by = cy; bD = dd; }
                }
            x[m] = bx; y[m] = by; m++;
            printf("greedy n=%d count=%d D=%d\n", m, bestc, bD);
            fflush(stdout);
        }
    }
    return 0;
}
