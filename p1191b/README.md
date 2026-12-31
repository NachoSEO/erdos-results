# Erdős #1191: new upper bounds for the quadratic Golomb profile ρ_n, 61 ≤ n ≤ 100

This is a finite partial result. Neither question of Erdős Problem #1191 is answered, and nothing here is a
prize claim. It follows up our earlier row cguyku on erdosproblemaday.com (VERIFIED 31 December 2026).

## Statement worked on

Erdős #1191 (Formal Conjectures `ErdosProblems/1191.lean`, both parts `research open`) asks about infinite
Sidon sets A ⊂ ℕ: must liminf |A ∩ [1,x]| (log x)^{1/2} / x^{1/2} be 0, and is there an infinite Sidon set
with liminf |A ∩ [1,x]| (log x)^c / x^{1/2} > 0 for some c > 0?

The working report on erdosproblemaday.com (/report/1191) reduces the problem to finite profiles of Golomb
rulers. The quadratic one is

    ρ_n = min over Golomb rulers 0 = b_0 < b_1 < … < b_n of  max_{1 ≤ k ≤ n} b_k / k²,

where a Golomb ruler has all positive differences b_j − b_i distinct. ρ_n is non-decreasing in n, because a
prefix of a Golomb ruler is a Golomb ruler. Any explicit ruler with N + 1 marks gives an upper bound on ρ_n
for every n ≤ N.

## Prior state (searched 31 December 2026)

- Exact values are known up to ρ_34: the site's report (n ≤ 21), DerFredy (httr89, esybn7), Juan Beltran
  (hsaqfx) and Bob Stolzberg (z2kwn4).
- n = 38–60: jartox11, row 85sdqn (VERIFIED 30 December 2026), rulers in github.com/jartox11/erdos-mining
  @ 8210afe, `problems/1191/results/best.txt`. For example ρ_60 ≤ 2961/1600 ≈ 1.850625. These bounds are
  not improved here and they stand.
- n = 61–70: 545/256 ≈ 2.128906, from our own row cguyku (VERIFIED 31 December 2026). The site's review of
  cguyku says this is the smallest bound it knows for these n. Before it, David Balsa's
  github.com/davidbp87-droid/erdos-1191-rho61-70 @ f06dc76 gave 2.160172 to 2.175620.
- n ≥ 71: we found no stated bound. The best bound implied by a public ruler that we found is the prefix
  maximum of the greedy Mian–Chowla ruler 0, 1, 3, 7, 12, 20, … (OEIS A005282 minus 1). It is the common
  start, for at least 200 marks, of the public log-envelope rulers (D. Balsa, rows rfgytn, 1k0r57 and 4meh2k,
  e.g. github.com/davidbp87-droid/erdos-1191-envelope-721 @ d0234cc; N. F. Martini, row np7p8n,
  github.com/rolottr/erdos-1191-sidon-profile @ 500c4f3). It gives 2.370930 at n = 71, 2.516101 at n = 80
  and 2.780864 at n = 90.

`data/prior_bounds.csv` lists the numbers with their sources. Where we looked: the erdosproblemaday.com page
for #1191, all 13 submission pages on it and the working report; GitHub repository and code search for
"erdos 1191", "rho", "Golomb profile" and "quadratic Golomb", and the data files of the repositories named
above. We did not read erdosproblems.com or mathoverflow.net. "New" below means "smaller than every bound we
found there", not a proof of priority.

## Result

31 explicit Golomb rulers (`data/witnesses.txt`, from 62 to 101 marks) give the following
bounds, for every n from 61 to 100. Each one is strictly below the best earlier bound we found, after the
monotonicity reduction (prior_eff(n) = min over m ≥ n of the prior bound at m).

| n | new bound | decimal | previous best | previous source | attained at k (witness) |
|---|---|---|---|---|---|
| 61 | 6979/3721 | 1.875571 | 2.128906 | Mascort, cguyku | 61 (62 marks) |
| 62 | 7103/3721 | 1.908895 | 2.128906 | Mascort, cguyku | 61 (63 marks) |
| 63 | 7171/3721 | 1.927170 | 2.128906 | Mascort, cguyku | 61 (64 marks) |
| 64 | 8065/4096 | 1.968994 | 2.128906 | Mascort, cguyku | 64 (65 marks) |
| 65 | 7822/3969 | 1.970773 | 2.128906 | Mascort, cguyku | 63 (66 marks) |
| 66 | 7597/3844 | 1.976327 | 2.128906 | Mascort, cguyku | 62 (67 marks) |
| 67 | 6753/3364 | 2.007432 | 2.128906 | Mascort, cguyku | 58 (68 marks) |
| 68 | 8543/4225 | 2.022012 | 2.128906 | Mascort, cguyku | 65 (69 marks) |
| 69 | 5713/2809 | 2.033820 | 2.128906 | Mascort, cguyku | 53 (70 marks) |
| 70 | 9202/4489 | 2.049900 | 2.128906 | Mascort, cguyku | 67 (71 marks) |
| 71 | 3295/1587 | 2.076244 | 2.370930 | implied by the Mian-Chowla prefix | 69 (72 marks) |
| 72 | 10580/5041 | 2.098790 | 2.370930 | implied by the Mian-Chowla prefix | 71 (73 marks) |
| 73 | 8715/4096 | 2.127686 | 2.426346 | implied by the Mian-Chowla prefix | 64 (74 marks) |
| 74 | 3369/1568 | 2.148597 | 2.445763 | implied by the Mian-Chowla prefix | 56 (76 marks) |
| 75 | 3369/1568 | 2.148597 | 2.497067 | implied by the Mian-Chowla prefix | 56 (76 marks) |
| 76 | 12481/5776 | 2.160838 | 2.516101 | implied by the Mian-Chowla prefix | 76 (77 marks) |
| 77 | 9172/4225 | 2.170888 | 2.516101 | implied by the Mian-Chowla prefix | 65 (78 marks) |
| 78 | 13042/5929 | 2.199696 | 2.516101 | implied by the Mian-Chowla prefix | 77 (79 marks) |
| 79 | 12141/5476 | 2.217129 | 2.516101 | implied by the Mian-Chowla prefix | 74 (80 marks) |
| 80 | 7137/3200 | 2.230313 | 2.516101 | implied by the Mian-Chowla prefix | 80 (81 marks) |
| 81 | 11924/5329 | 2.237568 | 2.532846 | implied by the Mian-Chowla prefix | 73 (82 marks) |
| 82 | 689/304 | 2.266447 | 2.580904 | implied by the Mian-Chowla prefix | 76 (83 marks) |
| 83 | 12635/5476 | 2.307341 | 2.602845 | implied by the Mian-Chowla prefix | 74 (84 marks) |
| 84 | 5077/2187 | 2.321445 | 2.670635 | implied by the Mian-Chowla prefix | 81 (85 marks) |
| 85 | 17156/7225 | 2.374533 | 2.670635 | implied by the Mian-Chowla prefix | 85 (86 marks) |
| 86–87 | 16394/6889 | 2.379736 | 2.670635 | implied by the Mian-Chowla prefix | 83 (90 marks) |
| 88 | 9231/3872 | 2.384039 | 2.675749 | implied by the Mian-Chowla prefix | 88 (90 marks) |
| 89 | 9231/3872 | 2.384039 | 2.770736 | implied by the Mian-Chowla prefix | 88 (90 marks) |
| 90 | 14375/5929 | 2.424524 | 2.780864 | implied by the Mian-Chowla prefix | 77 (91 marks) |
| 91 | 14386/5929 | 2.426379 | 2.812462 | implied by the Mian-Chowla prefix | 77 (92 marks) |
| 92–94 | 13873/5625 | 2.466311 | 2.812462 | implied by the Mian-Chowla prefix | 75 (95 marks) |
| 95 | 923/368 | 2.508152 | 2.812462 | implied by the Mian-Chowla prefix | 92 (97 marks) |
| 96 | 11611/4608 | 2.519748 | 2.812462 | implied by the Mian-Chowla prefix | 96 (97 marks) |
| 97 | 23867/9409 | 2.536614 | 2.812462 | implied by the Mian-Chowla prefix | 97 (98 marks) |
| 98–99 | 6011/2352 | 2.555697 | 2.812462 | implied by the Mian-Chowla prefix | 84 (101 marks) |
| 100 | 6011/2352 | 2.555697 | 2.856500 | implied by the Mian-Chowla prefix | 84 (101 marks) |

The full per-n table, computed by the verifier, is in `data/claimed_bounds.csv`. These are upper bounds
only. No new lower bound is claimed, and the true values may well be smaller. For n ≤ 60 our rulers do not
beat jartox11's, and nothing is claimed there.

## Credit

jartox11 found the rulers that give the current bounds for n = 38–60 (row 85sdqn). Some witnesses grew out of jartox11's published rulers, which our search used as guides: the 62-mark witness (bounds at n = 61) starts with the first 59 marks of jartox11's ruler for n = 60. The rest of each of those rulers was found by our search.

## Method

- `src/rhox.c` is a depth-first search for a Golomb ruler under a cap b_k ≤ ⌊A k² / B⌋. After each ruler it
  finds, the cap becomes "strictly below this ruler's own max_k b_k/k²", so a single run walks the cap down.
  It prunes with the optimal Golomb ruler lengths G(m) for m ≤ 28 marks (OEIS A003022), extended by
  G(a + b − 1) ≥ G(a) + G(b): b_j − b_i ≥ G(j − i + 1), and b_k ≤ min over j ≥ k of (cap_j − G(j − k + 1)).
  Candidates are tried smallest first, perturbed by random noise, with restarts after a fixed number of nodes.
  A guide ruler can be tried first at each depth, and a prefix of it can be frozen.
- `src/ladder.py` runs rhox in parallel over a range of n. Each job starts strictly below the best bound the
  current pool of rulers gives at its n. Most jobs (60–80%, tuned during the run) are unguided. The rest are guided by the
  pool's best ruler for n − 1, n or n + 1, or by one of jartox11's published rulers for n = 50–60. Every
  ruler rhox prints is checked again by ladder.py before it enters the pool.
- `src/select.py` reads the pool and keeps a small set of rulers that attains the best bound at every n.
- Compute: about 11 CPU-hours on one Apple M4 Mac (5 to 8 processes, `nice -n 10`), on 31 December 2026.

The search only finds rulers. A failed search at a smaller cap excludes nothing. The claim rests only on the
printed rulers, and `verify.py` checks them without any of the search code.

## How to check

    python3 verify.py              # checks the witnesses and the table; prints ALL CHECKS PASS
    python3 verify.py --self-test  # seven negative controls must be rejected; prints SELF-TEST PASS
    ./reproduce.sh                 # both of the above, then builds rhox and runs a short demonstration search

`verify.py` uses the Python standard library only, with exact integer and Fraction arithmetic. For each
witness it checks that b_0 = 0, that the marks strictly increase, that all n(n+1)/2 differences are distinct
and, as a second test written separately, that all sums b_i + b_j (i ≤ j) are distinct. It computes every
prefix maximum exactly, takes the minimum over the witnesses for each n, and checks that this equals the
claimed table and is strictly below the prior bound. The negative controls are a ruler with a repeated
difference, a claimed bound below what the witnesses give, a claimed bound above it, marks out of order,
b_0 ≠ 0, a prior bound equal to a claim, and a claim with no witness long enough. All are rejected.

`SHA256SUMS` lists the hashes of the files (`shasum -a 256 -c SHA256SUMS`).

## Limits

- Finite upper bounds for n = 61–100. They are not exact values and are surely not optimal: more search
  would beat them, as jartox11's rulers beat our earlier ones at n ≤ 60.
- The bounds come from explicit rulers and hold unconditionally. They do not depend on the search being
  complete or correct.
- The searches were randomised, time-sliced and run in parallel over a shared pool, so they are not
  bit-reproducible. `reproduce.sh` shows the method on a short deterministic run; it does not regenerate the
  witnesses.
- For n ≥ 71 the previous bound is the one implied by public rulers built for a different profile; nobody had
  stated a bound there, as far as we found.
- Neither question of #1191 is touched.

## Authorship and AI disclosure

Nacho Mascort directed this work. It was produced with Claude Opus 5.5 (Anthropic) in Claude Code, which
wrote the code, ran the searches and wrote the text. No human has checked the computations by hand. The claim
is a set of explicit rulers that anyone can recheck with `verify.py` or a few lines of their own code.

## License

MIT, see `LICENSE`. `data/prior_bounds.csv` quotes numbers with their sources. No file from another
repository is included.
