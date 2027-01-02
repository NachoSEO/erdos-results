# Erdős Problem #143: replay of the Lean proofs of parts (i) and (ii), and our bridge for part (iii), proving Formal Conjectures' three part statements (i)–(iii)

**NOT OUR PROOF: replay + our bridge for part (iii).** This repository rebuilds other people's Lean
proofs and checks them against the Formal Conjectures (FC) statements of Erdős #143. The one piece of
Lean that is new is a short reduction (109 lines, Mathlib only). It derives FC's part (iii) from a Lean
proof, written by someone else, of the ε = 1 case of Koukoulopoulos, Lamzouri and Lichtman's Theorem 1
(the o(log x) bound). We claim no part of
the mathematics and no priority.

- **The mathematics.** Part (i) and part (iii) follow from Theorem 1 of **Dimitris Koukoulopoulos, Youness Lamzouri and Jared Duker Lichtman**,
  "Erdős's integer dilation approximation problem and GCD graphs",
  [arXiv:2502.09539](https://arxiv.org/abs/2502.09539) (February 2025). It rests on the GCD-graph method
  of Koukoulopoulos and Maynard and on Behrend's 1935 bound for primitive sets. Part (ii) is disproved by **Mattia Apicella**'s rational
  counterexample, "A rational counterexample to the reciprocal-logarithmic assertion in Erdős problem 143", Zenodo
  [10.5281/zenodo.23676536](https://doi.org/10.5281/zenodo.23676536) (v1.1, 26 October 2026).
- **Part (i) in Lean.** We replay two independent Lean proofs:
  - **Daniel Vogel** (DanDaDaDanDan), [DanDaDaDanDan/lean](https://github.com/DanDaDaDanDan/lean/tree/ed285fe0957c0cef90bf8cadfa9912f592c65860/Erdos143), folder `Erdos143`, committed 27 November 2026.
  - **Ali Uyar** (aliuyar1234), in Left to Solve ([lefttosolve2/open-math-agents PR #44232](https://github.com/lefttosolve2/open-math-agents/pull/44232), merged 28 November 2026). It uses the Behrend-type estimate of **TheWaler** (Left to Solve PR #6319) and was revised by **markbentzjr** (batch PR #198677).
- **Part (ii) in Lean.** The first Lean proof is Apicella's own
  ([mapice/erdos-143-candidate-disproof](https://github.com/mapice/erdos-143-candidate-disproof), 2 October 2026), which FC links.
  We replay the Left to Solve port of it by **Michael Bilenko** (mbilenko03, PR #4915), later shortened by **Pavel Pleskov** (ppleskov, PR #12326).
  We did not build Apicella's repository, which has no licence file.
- **Part (iii) in Lean.** Vogel's `Erdos143.erdos_143_log_sum` is the ε = 1 case of KLL Theorem 1 (the o(log x) bound), as Vogel states it, not Theorem 1 word for word:
  `(∑' α ∈ A ∩ [1, x], 1/α) / log x → 0` as the real `x → ∞`. FC's `erdos_143.parts.iii` is a
  different Lean statement: a `finsum` over `A ∩ [0, n)`, along the natural numbers, as `=o[atTop] log n`.
  We found no Lean proof of FC's exact statement. Our `lean/Reduction143.lean` and `lean/Bridge143.lean` prove it from Vogel's theorem.
- **The statements** are FC's (The Formal Conjectures Authors, Apache-2.0).

## The question and the answers

Let A ⊂ (1, ∞) be countably infinite, with |kx − y| ≥ 1 for all distinct x, y ∈ A and all integers
k ≥ 1. Erdős asked: (i) must liminf |A ∩ [1, x]| / x be 0? (ii) must ∑_{x∈A} 1/(x log x) converge?
(iii) must ∑_{x∈A, x<n} 1/x be o(log n)? The answers are yes, no and yes.

At [FC main 384a0d0](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/143.lean)
all three parts are `research solved`, and (ii) is stated negated (FC PR #10545). FC's further
variant `erdos_143.variants.behrend_bound` is `research open` and is **not** claimed here. With `open Filter Finset`:

```lean
def WellSeparatedSet (A : Set ℝ) : Prop :=
  (A ⊆ (Set.Ioi (1 : ℝ))) ∧ Set.Infinite A ∧ Set.Countable A ∧
  (∀ x ∈ A, ∀ y ∈ A, x ≠ y → (∀ k ≥ (1 : ℕ), 1 ≤ |k * x - y|))

theorem erdos_143.parts.i : ∀ (A : Set ℝ), WellSeparatedSet A →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0 := by

theorem erdos_143.parts.ii :
    ¬ ∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x) := by

theorem erdos_143.parts.iii : ∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n) := by
```

## What is ours

- **`lean/Reduction143.lean`.** It imports Mathlib only and proves FC's form of (iii) from Vogel's o(log x) theorem (KLL Theorem 1, ε = 1), using only the case k = 1 of the separation condition. The floor map is injective on A, so the sets A ∩ [1, x] are finite and the `tsum` is a finite sum. Since A ∩ [0, n) ⊆ A ∩ [1, n], we get 0 ≤ ∑ᶠ ≤ ∑'. Then we restrict to x = n ∈ ℕ, squeeze, and convert to `=o` (log n ≠ 0 for n ≥ 2). The same file compiles unchanged on both Mathlib pins.
- **`lean/Bridge143.lean`, in Vogel's environment.** FC main's `erdos_143.parts.iii`, copied byte for byte, is proved from `Erdos143.erdos_143_log_sum` through the reduction. FC main's `erdos_143.parts.i` is closed by `exact Erdos143.erdos_143.parts.i`.
- **`lean/Bridge143LtS.lean`, in Left to Solve's environment (FC 9097e2f).** FC main's parts (i) and (ii), byte for byte, are closed by `exact OMA.solution` and `exact OMA.disproof`. Two `rfl` lemmas show that FC 9097e2f's `type_of%` statements, which the Left to Solve files prove, are FC main's (i) and (ii).
- **`lean/FcPin143.lean`, on FC's own pins (Lean v4.36.0, Mathlib fc4f59e).** It contains three things:
  - our copies of FC main's definition and three statements equal FC's own declarations, by `rfl`;
  - the negation of FC 9097e2f's (ii) equals FC main's (ii), by `rfl`;
  - `parts_iii_of_kll_theorem1`: KLL Theorem 1 (ε = 1, as Vogel states it, word for word), taken as a hypothesis, implies FC's own `erdos_143.parts.iii`.

  So no single build proves FC main's own declarations. The proofs run on Mathlib 0df444a, and on FC main's pins (iii) follows only with Vogel's theorem taken as a hypothesis.
- **Checks.** The negative and placeholder controls (`lean/controls/`), the source audit and its self-test, the sandbox and its self-test, the statement checks, the FC helper-library scan, the kernel replays and the scripts that run all of this.

## Pinned inputs

| Input | Pin |
|---|---|
| Left to Solve, parts (i) and (ii) | [`lefttosolve2/open-math-agents` @ `0d981b55e84d9529c277e16bfe41f38dd23acdd4`](https://github.com/lefttosolve2/open-math-agents/tree/0d981b55e84d9529c277e16bfe41f38dd23acdd4/proofs): `proofs/Erdos143.erdos_143.parts.i.lean` (blob `7b2beee`, 9,722 lines) and `proofs/Erdos143.erdos_143.parts.ii.lean` (blob `2033b92`, 3,802 lines). Their catalogue (`data/catalog.json`) pins FC at `9097e2f`. The same two blobs are at Left to Solve's main branch on 30 December 2026. Apache-2.0 (see its NOTICE). SHA-256: [`logs/source-sha256-lts.txt`](logs/source-sha256-lts.txt) |
| Vogel, KLL Theorem 1 (ε = 1) and part (i) | [`DanDaDaDanDan/lean` @ `ed285fe0957c0cef90bf8cadfa9912f592c65860`](https://github.com/DanDaDaDanDan/lean/tree/ed285fe0957c0cef90bf8cadfa9912f592c65860): `Erdos143.lean` and `Erdos143/` (git tree `53ee7c5`, 10 modules, 17,538 lines). Lean v4.33.1, Mathlib `0df444a`. Apache-2.0 licence text. SHA-256: [`logs/source-sha256-dd.txt`](logs/source-sha256-dd.txt) |
| FC, Left to Solve's pin | [`google-deepmind/formal-conjectures` @ `9097e2f90e66d2f6244209cb1c07f7120d17ec53`](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53): Lean v4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. This is the same Mathlib as Vogel's |
| FC main | [`google-deepmind/formal-conjectures` @ `384a0d0e79b08027ae992a3feda8fa75c794806a`](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/143.lean): Lean v4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. SHA-256 of `143.lean`: `f6f02c7a732998736e96a64960129f54f49bca23d3614709330aa6455406af24` |
| Toolchains | `leanprover/lean4:v4.33.1` and `v4.36.0`, official elan releases. Mathlib from its official cache. Every package pin is checked against the manifest: [`logs/*-packages.txt`](logs/) |

None of the third-party Lean is copied here. [`scripts/replay.sh`](scripts/replay.sh) fetches each
source at its pinned commit and checks the git object ids and every file's SHA-256 before anything runs.

## Results (30–31 December 2026 CET, Apple M4, macOS)

The logs record two runs, and in the logs paths are shortened to `$ROOT`, the work folder.

- **30 December CET, the whole pipeline from an empty folder** ([`logs/replay-console.txt`](logs/replay-console.txt), 49 minutes on a shared machine). Every check passed except one: our FC-pin check failed ([`logs/check_lean-fcpin-30dec.log`](logs/check_lean-fcpin-30dec.log)). The cause was two unused-variable linter warnings for binder names in `lean/FcPin143.lean`, which the check treats as failures. Its axioms, controls and `leanchecker` passed even then.
- **31 December CET (stamped 2026-12-30T23:12Z in the log), a recheck on the same build** ([`scripts/recheck.sh`](scripts/recheck.sh), [`logs/recheck-console.txt`](logs/recheck-console.txt)). We renamed the two binders `_h` and `_hA` (binder names do not change a proposition) and moved to the hardened `sandbox/run.sh` (terminal detach, see Isolation). Then we reran the sandbox self-test, the statement checks, the FC-pin Lean checks and the source hash checks, and all of them passed.

  The checks in Vogel's environment and in Left to Solve's are from 30 December. Their Lean files and scripts have not changed since; only `sandbox/run.sh` and the profiles have.

1. **Audit** ([`logs/audit.txt`](logs/audit.txt)). The audit strips comments and strings, then searches for 19 kinds of pattern. Neither the 2 Left to Solve files (13,524 lines) nor Vogel's 10 modules (17,538 lines) contain any of the following:
   - `run_cmd`, `#eval` or any other `#` command, `initialize`, `IO`, `extern`, `implemented_by`, `unsafe` or `partial`;
   - a macro, elab, syntax, notation or meta declaration, or `import Lean`;
   - `axiom`, `opaque`, `sorry`, `admit`, `native_decide` or `skipKernelTC`.

   What remains is 14 `set_option maxHeartbeats` lines (1 in Left to Solve, 13 in Vogel) and one `private noncomputable instance` of `Decidable` in Left to Solve (i). Imports are limited to Mathlib, FC's 143 module (Left to Solve) and the project's own modules (Vogel). Vogel's `lakefile.toml` is declarative. The audit's self-test plants one line per pattern: all 19 are flagged and the audit fails, while a clean folder passes.
2. **FC helper libraries** ([`logs/fc-util-scan.txt`](logs/fc-util-scan.txt)). FC's 143 module imports FormalConjecturesUtil and ForMathlib: 286 files at 9097e2f and 314 at 384a0d0. These declare no arithmetic, order, membership or coercion instance on `Set`, `ℝ` or `ℕ`, no global notation for any symbol in the statements, nothing scoped in `Filter`, `Finset` or `Topology`, and nothing that redefines a name the statements use.
3. **Builds**, in the sandbox with IP connections denied ([`logs/*-build.log`](logs/)). Each part succeeded with no `sorry` warning:
   - FC 9097e2f's 143 module: 8,987 jobs;
   - Left to Solve (i) and (ii), compiled byte for byte as modules `LtsOne` and `LtsTwo` with `lake env lean`, as Left to Solve's own CI does: (ii) prints 15 linter and deprecation warnings, (i) prints none;
   - Vogel's `lake build Erdos143`: 3,035 jobs;
   - FC main's 143 module: 18,873 jobs.

   Wall times, with 2 Lean threads at nice 10: 180 s, 118 s and 54 s, 255 s, and 206 s.
4. **Axioms** ([`logs/check_lean-*.log`](logs/), full outputs in `logs/lean-*.out.txt`). All 11 `#print axioms` reports are exactly `[propext, Classical.choice, Quot.sound]`, with no `sorryAx`:
   - Vogel's environment: `Erdos143.erdos_143_log_sum`, `Erdos143.erdos_143.parts.i`, `Replay143Reduction.reduction`, `Replay143.erdos_143.parts.iii` and `Replay143.erdos_143.parts.i`;
   - Left to Solve's: `OMA.solution`, `OMA.disproof`, `Replay143.erdos_143.parts.i` and `Replay143.erdos_143.parts.ii`;
   - FC's pins: `Replay143Reduction.reduction` and `Replay143.parts_iii_of_kll_theorem1`.
5. **Negative controls.** Each is a bridge statement with one change, closed by the same proof. Lean must reject it, and Lean rejects all 15 (the script checks that each differs from the bridge only by its one change):
   - **(iii), Vogel's environment.** M1: `log n` becomes `log log n`, which fails for the primes. M2: `1/x` becomes `1`. M3: the hypothesis is weakened to `A ⊆ (1, ∞)`, which fails for {2, 3, 4, …}. M4, on part (i): `= 0` becomes `= 1`.
   - **(i) and (ii), Left to Solve's environment.**
     - M1: `= 1`. M2: `limsup`, which fails for Besicovitch's primitive sets of positive upper density. M3: `A ⊆ (1, ∞)` only.
     - M4: the `¬` of (ii) removed. M5: the weight squared, `1/(x log x)²`, which is summable on every such set.
     - M6: A also required to be a set of integers, which makes it primitive, so the series converges by Erdős (1935).
   - **FC's pins.** M1: the target becomes FC's open `behrend_bound`. M2: the target becomes `¬ parts.iii`. M3–M5: three of the five `rfl` equalities (`parts_i/ii/iii_eq`), each with one change (`log log n`, `= 1`, or the `¬` removed).

   In each environment, the placeholder control P0 (the unchanged statements, proved by `sorry`) compiles, and every one of its axiom reports lists `sorryAx`.
6. **Kernel replay with `leanchecker`, one module per call.** The kernel accepted every declaration:
   - Vogel's environment: Vogel's 10 modules, `Reduction143` and `Bridge143`;
   - Left to Solve's: `LtsOne`, `LtsTwo`, FC's 143 module and `Bridge143LtS`;
   - FC's pins: FC's 143 module, `Reduction143` and `FcPin143`, with `ulimit -s 65520`.

   `leanchecker` matches module names by prefix, so the call for Vogel's root module `Erdos143` replays all 10 of his modules again. That call passed too.
7. **Statement checks** ([`logs/statement.txt`](logs/statement.txt)). In `Bridge143.lean` and `Bridge143LtS.lean`, our copies of the definition and of the statements are byte-identical to FC main. In `FcPin143.lean` only the definition is byte-identical; there the statements are compared with FC's own declarations through `rfl` equalities. Between FC main and Left to Solve's FC pin:
   - `WellSeparatedSet` and part (i) are identical;
   - main's (ii) is the negation of 9097e2f's `(A) (h : WellSeparatedSet A) : Summable …`;
   - 9097e2f has no part (iii); FC added it in PR #6777.

   Vogel's `WellSeparatedSet` and `erdos_143.parts.i` are byte-identical to FC main. The hypothesis of the reduction is word for word the conclusion of `erdos_143_log_sum`.
8. **Sources unchanged.** After all sandboxed steps (checked on both dates), every fetched file still has its pre-build SHA-256, and `LtsOne.lean` and `LtsTwo.lean` are byte-identical to the pinned Left to Solve files.

## The Mathlib caveat (`Set`)

The third-party proofs are checked on Mathlib `0df444a` (Lean v4.33.1). FC main builds on `fc4f59e` (Lean
v4.36.0). Between the two, Mathlib PR #41506 (13 October 2026) turned `Set α` from the function type
`α → Prop` into a one-field structure. On FC's own pins we checked the statements:
- our copies equal FC's own declarations (`rfl`);
- the Left to Solve form of (ii) equals FC main's (`rfl`);
- our reduction compiles unchanged and proves FC's own `erdos_143.parts.iii` from KLL Theorem 1 (ε = 1, as Vogel states it), taken as a hypothesis.

We did not rebuild the 31,000 lines of third-party proof on FC's pins. So the proofs of (i), (ii) and of Vogel's
o(log x) theorem are kernel-checked against Mathlib `0df444a` only. In both versions, `{x | p x}` is
`Set.ofPred`, membership reduces to `p a` by `rfl`, and `Set.ext` holds, so the statements mean the same.

## Isolation

Everything that ran Lean or Lake ran under macOS `sandbox-exec`, with the profiles in
[`sandbox/`](sandbox/), through [`sandbox/run.sh`](sandbox/run.sh). The sandbox self-test ([`logs/sandbox-selftest.txt`](logs/sandbox-selftest.txt)) checks the blocks below with positive controls:
- `env -i` with a minimal `PATH`, and `HOME`, `TMPDIR` and caches inside the work folder;
- no git credential helper or askpass;
- `LEAN_NUM_THREADS=2` and `nice -n 10`;
- no terminal. The command runs in a new session with no controlling terminal (`setsid`, in a small `python3 -I` wrapper started inside the sandbox). Its stdin is `/dev/null`, its stdout and stderr go to log files only, inherited file descriptors are closed, and the profiles deny `/dev/tty*`, pseudo-terminals and the console. This applies from the 31 December recheck on; the 30 December run applied every other block in this list;
- writes only in `<work>/sb`. The logs, pinned hash lists and FC statement files are written outside it, so code run in the sandbox cannot edit the evidence;
- no reads in the home folder except the work folder and the elan toolchains;
- keychain, Apple events, app launching, launchd jobs, pasteboard and LaunchServices denied;
- IP connections denied in every build and check (`(deny network*)`). Local unix sockets were allowed (`(allow network* (local unix))`), so DNS lookups through the system resolver remained possible, and the self-test checks HTTPS only. Only `lake exe cache get` could open IP connections, and it could still write only in `<work>/sb`.

The profiles also allow reads anywhere outside the home folder, `/private/tmp` included.

Git ran outside the sandbox with hooks and fsmonitor off and no global or system config. It made shallow, sparse, single-commit fetches only. Fetched files were only hashed or read as data, by `python3 -I`. Package commits are read from `.git/HEAD` files inside the sandbox, with IP connections denied, accepted only as 40-hex ids, and compared one package at a time with a copy of the hash-checked `lake-manifest.json` taken before any sandboxed code ran.

The limits of this isolation:
- The profiles are `(allow default)` with targeted denials, not a whitelist; a disposable VM would isolate more strongly.
- The audit covers the Left to Solve and Vogel sources only. Upstream code also runs inside the sandbox: Lake evaluates the lakefiles of Mathlib's dependencies, `lake exe cache get` runs Mathlib's cache tool, and building FC's 143 module runs FC's own helper libraries and linters (FormalConjecturesUtil). All of these are at the pinned revisions.

## Known limits of the scripts (automated security review, 31 Dec 2026)

An automated review of the published scripts found these gaps. They matter only if code inside the sandbox were hostile, which the source audit is meant to rule out (no macros, elaborators, IO or `#eval` in the third-party files), but they are real:
- After sandboxed steps, `replay.sh` and `recheck.sh` copy files out of the work folder (`out-*/*.out`, the LtsOne/LtsTwo sources) outside the sandbox without refusing symlinks, so sandboxed code could make that copy read or write elsewhere.
- `strip_lean_comments.py` does not model char literals such as `'"'`, raw strings or interpolated strings, so the audit could be misled by them (the audited files contain no string literals).
- `audit_sources.sh` matches `macro`/`elab`/`axiom`/`opaque` only at line start and does not parse `lakefile.toml`.
- `sandbox/run.sh` does not kill background processes that outlive the sandboxed command.

## Reproduce

```bash
elan toolchain install leanprover/lean4:v4.33.1
elan toolchain install leanprover/lean4:v4.36.0
scripts/replay.sh ./build.noindex     # an empty folder inside your home folder; about 25 GB, 49 min here
```

The script fetches and hash-checks the sources, then runs the audits, the statement checks, the
sandbox self-test, the cache fetches, the four builds and `scripts/check_lean.sh` in each of the
three environments. It ends with `REPLAY: ALL CHECKS PASS` only if every check passed. On Linux, run
the same `lake` commands without the sandbox wrapper (or in a container), and then run
`bash scripts/check_lean.sh <dd|lts|fcpin> <repo>/lean <out> <LtS .olean folder>` from each project folder.

## Not checked

- We did not read KLL's paper or Apicella's article, and we did not compare the Lean with them step by step. Our evidence is the Lean kernel: the builds, the axiom reports and `leanchecker`.
- We did not run `leanchecker --fresh` ourselves; the referee ran it on `Bridge143` and `Bridge143LtS` (see Independent review). We did not use a second kernel.
- We did not build Apicella's own Lean repository, Vogel's other folders, or the other Left to Solve attempts on #143 (`*.R1.H1.lean`).
- See the `Set` caveat above for FC's pins.

## Context

#143 is already solved on paper. The community database (teorth/erdosproblems) lists it as solved, and FC
marks all three parts `research solved`. Nothing here is new mathematics. The new piece is the checked
Lean link from Vogel's o(log x) theorem to FC's exact part (iii), which completes Lean coverage of FC's
three part statements (the open variant `behrend_bound` is not covered).

## Independent review

A blind Claude referee checked this package, working in a stricter sandbox of its own:
- it fetched and hash-checked the sources itself, and rebuilt FC 9097e2f, Vogel's project and FC main;
- it got only `propext`, `Classical.choice` and `Quot.sound` everywhere;
- it wrote 12 tampered statements of its own, and Lean rejected all of them while its positive controls passed, including a non-vacuity check;
- it ran `leanchecker` on every module, one per call, and `leanchecker --fresh` on `Bridge143` and `Bridge143LtS` (exit 0, about 29 minutes each).

It found one isolation wording error: an earlier text said the network was denied, but DNS lookups through the system resolver remained possible. This is now corrected (see Isolation), with the referee's other text fixes. The referee is also Claude.

## Authorship and AI disclosure

Nacho directed the work and approved the isolation rules, but did not check the Lean himself.
Claude (Anthropic, Claude Opus 5.5, in Claude Code) did the work: the audit, the builds, the reduction, the bridges, the controls, the
scripts and this text. A blind Claude referee checked it (see Independent review).

Credit:
- Koukoulopoulos, Lamzouri and Lichtman, for Theorem 1 and parts (i) and (iii);
- Mattia Apicella, for the counterexample to (ii) and its first Lean proof;
- Ali Uyar, TheWaler and markbentzjr, for the Left to Solve Lean proof of (i);
- Michael Bilenko and Pavel Pleskov (ppleskov), for the Left to Solve Lean proof of (ii);
- Daniel Vogel, for the Lean proof of KLL Theorem 1 (ε = 1, the o(log x) bound) and of (i);
- The Formal Conjectures Authors, for the statements.

## License

MIT, for the files written here only (see [`LICENSE`](LICENSE)). The third-party proofs are not
redistributed: Left to Solve and Vogel's repository are Apache-2.0, and `scripts/replay.sh` fetches
them at their pinned commits. The FC definition and statements quoted in `lean/` come from
google-deepmind/formal-conjectures and are Apache-2.0 (The Formal Conjectures Authors); the four main files say so in their headers, and the controls under `lean/controls/` are those statements with one change each.

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (u5a9zx) marked it **VERIFIED**, with the credit for the mathematics and the third-party Lean as given here, and the reduction noted as ours. It rebuilt both environments, compiled FC 9097e2f's 143 module and both Left to Solve files from source, got only the three standard axioms from its own bridges to FC main's three part statements, read the reduction in full without finding a gap, and rejected three changed statements. Its stated limits: no build on FC main's own Mathlib, and leanchecker `--fresh` was not run. Review: https://erdosproblemaday.com/submission/u5a9zx
