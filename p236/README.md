# Erdős Problem #236: integers with 31, 32 and 33 representations n = p + 2^k

Erdős #236 (Formal Conjectures `FormalConjectures/ErdosProblems/236.lean`, `erdos_236`, tagged
`research open` on 29 December 2026): let f(n) be the number of k ≥ 0 such that n − 2^k is prime.
Show that f(n) = o(log n).

**This repository does not prove or disprove that.** It gives finite data: explicit integers with
more representations than any integer published so far, each with a complete primality certificate.

## Result

| f(n) | n | digits | log₂ n | f(n)/log₂ n |
|---|---|---|---|---|
| 31 | 183302214833486194468781220574772424765 | 39 | 127.11 | 0.244 |
| 32 | 815401294839664461260594262477438627872266835775 | 48 | 159.16 | 0.201 |
| 33 | 815337599764279117118969907258308985812738935605 | 48 | 159.16 | 0.207 |

The exponents k with n − 2^k prime (for every other k with 2^k < n, n − 2^k is composite or 1):

- f = 31: k = 3, 7, 13, 15, 19, 21, 23, 33, 37, 40, 41, 47, 54, 61, 65, 71, 73, 76, 82, 83, 88, 96, 97,
  99, 103, 106, 114, 118, 119, 124, 125 (of 128 exponents 0..127).
- f = 32: k = 1, 6, 12, 13, 16, 20, 26, 28, 42, 43, 48, 52, 58, 70, 73, 78, 80, 81, 86, 105, 107, 109,
  117, 119, 124, 125, 131, 132, 135, 136, 140, 153 (of 160 exponents 0..159).
- f = 33: k = 2, 4, 7, 13, 21, 28, 29, 32, 38, 43, 44, 56, 60, 62, 65, 73, 76, 77, 85, 91, 92, 95, 97,
  106, 113, 124, 129, 132, 137, 138, 141, 145, 152 (of 160 exponents 0..159).

Factorisations:
- 183302214833486194468781220574772424765 = 3·5·7·11·13·17·19·23·29·31·37·41·43·47·53·59·61·67·71·73·103·113·773341
- 815401294839664461260594262477438627872266835775 = 3·5²·7·11·13·17·19·23²·29·31·37·41·43·47·53·59·61·67·71·73·79·83·89·97·101·60898171
- 815337599764279117118969907258308985812738935605 = 3·5·7·11·13·17·19·23·29·31·37·41·43·47·53·59·61·67·71·73·79·83·89·97·101·17977·389539

Consequences (finite):
- 33 is the largest value of f known to us; the largest previously published value is 30
  (f(178666110007698885) = 30, see below). These are the first published n with f(n) = 31, 32, 33.
- In the notation of OEIS A109926 (least n with exactly m representations):
  a(31) ≤ 183302214833486194468781220574772424765, a(32) ≤ 815401294839664461260594262477438627872266835775,
  a(33) ≤ 815337599764279117118969907258308985812738935605. Upper bounds only; the true values are
  surely far smaller.

What this does **not** say: nothing about the asymptotic question. The ratios f(n)/log₂ n here
(0.20 to 0.24) are much lower than for the record values at small n (e.g. 30/57.3 ≈ 0.52 for the
published 30). Heuristically (independence of the n − 2^k, with the local factors forced below) any
fixed value of f is reached at large enough n, so large-n witnesses are evidence of nothing beyond
themselves.

## Prior state

- OEIS A109926 lists a(0..20), a(20) = 2,282,745,465; comment by D. Johnson (2009): a(n) > 10^10 for n ≥ 21.
- erdosproblemaday.com/problem/236:
  `n6wee9` (David Balsa, census to 10^10, max 20), `jmg4aa` (backlands420, to 10^11, a(21), a(22)),
  `3692s8` / `bjmgbf` (backlands420, Juan Beltran, to 10^12, max 25, a(23..25)),
  `qus7j9` (N. F. Martini, Pratt-certified f(397765703540370165) = 26),
  `civ92i` (Iban Ameztoy, Lean-certified f = 26, 27, 28, 29 at 35278857876405, 538882362440565,
  2155537317637275, 1255080376649385).
- github.com/backlands420/erdos-236-f-up-to-4e12: exhaustive to 4·10^12, max 25, so a(26) > 4·10^12.
- github.com/lefttosolve2/open-math-agents, `reductions/oeis-a109926.R1.lean`: Lucas-certified witnesses
  for every m ≤ 30, the largest being f(178666110007698885) = 30. Iban Ameztoy's review (civ92i) notes
  that this file "already reaches 30".

We found no integer with f(n) ≥ 31 in any of these, in OEIS (A109925, A109926 and related entries), or
in a GitHub code search (29 December 2026). A search that finds nothing is not a proof that nothing exists.

## Method

Search family (`src/search236_big.c`, GMP). Take n = M·t with M the product of the odd primes up to B
and t odd, 2^(L−1) < n < 2^L. Then every n − 2^k (k ≥ 1) is odd and coprime to all primes ≤ B, which
raises the chance that it is prime by the factor ∏_{p≤B} p/(p−1) (≈ 7.9 for B = 73, ≈ 8.4 for B = 101)
over a random integer of the same size. For each t the L − 1 numbers n − 2^k (1 ≤ k ≤ L − 1) are sieved
by the primes B < p ≤ 2000 (for each such p, n mod p is updated incrementally as t → t + 2 and a
precomputed table gives the set of k with 2^k ≡ n mod p); the survivors are tested with a base-2 strong
probable-prime test, and t is abandoned as soon as T primes are out of reach, or (a heuristic shortcut)
when the first A survivors contain fewer than A₀ primes. Hits are recomputed over all k with GMP's
`mpz_probab_prime_p(·, 40)` before they are printed.

| run | L | B | T | (A, A₀) | first t | hit | position | log |
|---|---|---|---|---|---|---|---|---|
| E128 | 128 | 73 | 31 | (24, 4) | 9,000,100,001 | f = 31 at t = 9,000,915,899 | 407,950th odd t, about 1 CPU-minute | `logs/E128*` |
| F160a | 160 | 101 | 32 | (30, 7) | 7,000,000,001 | f = 33 at t = 7,002,742,603; f = 32 at t = 7,003,289,665 | 1,371,302nd and 1,644,833rd odd t, about 5 CPU-minutes | `logs/F160a*` |
| F160b | 160 | 101 | 32 | (30, 7) | 9,000,000,001 | none (stopped after more than 10^6 values of t) | | `logs/F160b*` |

The runs were stopped by hand after the hits (E160 and D1 in `logs/` are short runs stopped early with
no hit). A rough binomial model (each of the L − 1 numbers prime independently with probability
∏_{p≤B} p/(p−1)/ln n) predicts about one f ≥ 31 per 4·10^6 values of t at L = 128 and one f ≥ 32 per
3·10^6 at L = 160, consistent with what happened. The search is heuristic and proves nothing about
minimality.

Certificates (`make_certs.py`, sympy for factoring). For every k with 2^k < n:
- if m = n − 2^k is prime: a Pratt certificate, i.e. for m and recursively for every prime factor q of
  q − 1 down to primes below 1000, a base a with a^(q−1) ≡ 1 and a^((q−1)/r) ≢ 1 (mod q) for every
  prime r | q − 1, plus the complete factorisation of q − 1 (Lucas' theorem);
- if m is composite: a divisor below 10^5 if there is one, otherwise a Fermat witness a with
  a^(m−1) ≢ 1 (mod m).
All of it is in `data/witnesses.json`. The Pratt trees of the three witnesses contain 344, 482 and 498
primes; their 97, 128 and 127 composites carry 70, 78 and 72 small divisors and 27, 50 and 55 Fermat
witnesses.

Also tried, with negative results only (not claims), using `src/search236.c` (64-bit, deterministic
Miller–Rabin; `clang -O3 -o s236 src/search236.c`, usage `./s236 Q nlo nhi T`). It scans every n = Q·t
in [nlo, nhi] with t odd and n mod p outside the powers of 2 mod p for p = 7, 17, 23, 31, and reports
every n with f(n) ≥ T:

| run | Q | range | T | hits (f ≥ T) |
|---|---|---|---|---|
| B | 3·5·11·13·19 | 4·10^12 … 3.53·10^13 | 26 | one: f(35278857876405) = 26 (Iban Ameztoy's) |
| A | 3·5·11·13·19·29 | 4·10^12 … 2.2·10^15 | 26 | 20: fifteen with f = 26, four with f = 27 (the first is Iban's 538882362440565), one with f = 28 (Iban's 2155537317637275) |
| C | 3·5·11·13·19·29·53 | 2.2·10^15 … 1.79·10^17 | 29 | one: f(178666110007698885) = 30 (open-math-agents) |

So inside these subfamilies the first witnesses for 26 (B), 27, 28 (A) and 30 (C) are the published
ones; nothing smaller appeared. Outside them nothing was searched below 2^63. (A, B and C ran before the
progress line was added to the program; D1, a 64-bit run near 2^62, and E160 were stopped early without
hits.) Logs in `logs/`.

## How to check

    python3 -I verify.py              # under a second, standard library only
    python3 -I verify.py --self-test  # positive and negative controls

`verify.py` does two independent things for every witness:
1. **Proof check**: it checks every Pratt certificate (products of factorisations, the Lucas conditions,
   recursion down to trial division below 1000), every divisor and every Fermat witness, that the rows
   cover exactly the k with 2^k < n, and that the certified count and exponent list equal the claim.
2. **Recomputation**: it recomputes the set of k from scratch with a 13-base Miller–Rabin test and with
   its own Baillie–PSW test (strong Lucas, Selfridge parameters); both must agree with each other and
   with the certificates. (Above 3.3·10^24 these are probable-prime tests; the proof is part 1.)

It also checks each witness against the table of previously published smallest witnesses (f ≤ 30)
and reports f = 31, 32, 33 as above all of them.

The self-test checks known values (f(2282745465) = 20, f(479434718685) = 25, f(35278857876405) = 26,
f(178666110007698885) = 30 and small cases), that the two primality tests agree on 2…20000 and on
Carmichael numbers and a strong pseudoprime, and that each of these tamperings of the f = 31 entry is
rejected: f off by one, n shifted by 2, exponent list altered, a smaller prior witness in the table,
Pratt base set to 1, a Pratt factorisation with a factor dropped, a divisor set to 1, a Fermat witness
set to 1, a composite row relabelled prime, a row removed.

A one-line check with sympy, independent of this repository:

    python3 -c "from sympy import isprime; n=815337599764279117118969907258308985812738935605; print(sum(isprime(n-2**k) for k in range(n.bit_length()) if 2**k<n))"

prints 33 (and 31, 32 for the other two n).

Rerun the searches (needs GMP): `clang -O3 -o sbig src/search236_big.c -lgmp` (with Homebrew on macOS add `-I/opt/homebrew/include -L/opt/homebrew/lib`), then

    ./sbig 128 73 2000 31 9000100001 20000000 24 4    # E128: f = 31 at the 407,950th odd t
    ./sbig 160 101 2000 32 7000000001 20000000 30 7   # F160a: f = 33, then f = 32

(arguments: bits L, forced-prime bound B, sieve bound P, threshold T, first t, number of odd t, and the
heuristic abort: after A tests stop unless A₀ primes were found). Rebuild the certificates with
`python3 make_certs.py 183302214833486194468781220574772424765 815401294839664461260594262477438627872266835775 815337599764279117118969907258308985812738935605`
(sympy; a few minutes, mostly factoring q − 1 for the 160-bit primes).

## Scope

- Finite data: three explicit n with f(n) = 31, 32, 33, fully certified. Not first occurrences; no
  minimality claimed.
- No claim about f(n) = o(log n), about the growth of the maximal order of f, or about A109926 beyond
  the upper bounds for a(31), a(32), a(33).
- The search programs are not part of the trust base: the result rests only on `verify.py`'s exact
  integer arithmetic.

## Files

- `data/witnesses.json`: the three witnesses, their exponent lists, per-k rows (prime / divisor /
  Fermat witness) and Pratt certificate books.
- `verify.py`: verifier (standard library only).
- `make_certs.py`: builds `data/witnesses.json` (needs sympy).
- `src/search236_big.c`: large-n search (GMP). `src/search236.c`: 64-bit subfamily scans.
- `logs/`: run logs and hit lists of all searches.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the approach,
wrote the code, ran the searches and the checks, and wrote this text. No human has checked the
computations; the verifier is meant to make that easy.

License: MIT (see `LICENSE`).
