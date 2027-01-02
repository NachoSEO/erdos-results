# Erdős Problem #60: independent replay of Mira Leung's Lean disproof

**NOT OUR PROOF.** This repository is a replay: an independent rebuild of someone else's Lean proof,
checked against the Formal Conjectures statement. The mathematics is by **Will Howe, Grant Huffman,
Jensen Kohlmeyer and Liam Kruer** ("Four-cycles one edge above the extremal threshold",
[hexagon:2611.00751v1](https://hexagonmath.org/2611.00751v1), CC BY 4.0). The Lean formalization is by
**Mira Leung** ([miraleung/formal-conjectures-proofs](https://github.com/miraleung/formal-conjectures-proofs/tree/1c0bc1e398939d7f6bb512efbb0c844a60a33041/erdos-60),
folder `erdos-60`, registered as [PALOMAR-2026-12-09-000059](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000059&version=1)).
It adapts the stability theorem of He, Ma and Yang (arXiv:1912.00986). We claim no part of the proof and
no priority.

**Priority (as reported by others; we take no position).** He, Ma and Yang's 2019 preprint
([arXiv:1912.00986v1](https://arxiv.org/abs/1912.00986v1), Section 10) contains the vertex-splitting
construction, conditional on a value of ex(q²+q+2; C4). Ning and Zhai
([arXiv:2112.15279v1](https://arxiv.org/abs/2112.15279v1)) report that He, Ma and Yang announced the
negative answer for n = q²+q+2, q = 4^k, in a 2021 talk. HHKK's own
[PRIOR_WORK.md](https://github.com/Ghuffy1/erdos60-jsp-submission/blob/c9a937d45e88ae3672c4ee932973a51c1990b032/PRIOR_WORK.md)
says that first-discovery priority is unresolved.

## The question and the answer

Erdős #60 (Erdős and Simonovits) asks whether every graph on n vertices with more than ex(n; C4) edges
contains at least c·√n copies of C4, for some constant c > 0. **The answer is no.** Along
n = q² + q + 2 with q = 4^k, Howe, Huffman, Kohlmeyer and Kruer prove that the minimum number of
four-cycles at ex(n; C4) + 1 edges is o(√n).

Formal Conjectures (FC) changed `Erdos60.erdos_60` to the negated statement and marked it
`research solved`, with a `formal_proof` link to Leung's Palomar entry, in [PR #9348](https://github.com/google-deepmind/formal-conjectures/pull/9348) (commit 01df0ba,
merged 30 December 2026). The statement at [FC main 384a0d0](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/60.lean) is:

```lean
theorem erdos_60 :
    ¬ (∃ c : ℝ, c > 0 ∧
      ∀ᶠ n : ℕ in atTop,
        ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj],
          (extremalNumber n (cycleGraph 4) < G.edgeFinset.card) →
          (c * Real.sqrt (n : ℝ) ≤ ({ H' : G.Subgraph | Nonempty (H'.coe ≃g cycleGraph 4) }.ncard : ℝ))) := by
```

Inside the outer `¬ ( … )` is the earlier FC statement (`research open`), word for word.

## What is ours

- An independent rebuild of Leung's development at its pinned commit, on macOS, with the build
  isolated (IP connections denied, no writes outside the build folder, no access to credentials; DNS lookups through the system resolver remained possible, see below).
- A static audit of the sources before building.
- Our own bridge, [`lean/ReplayBridge60.lean`](lean/ReplayBridge60.lean). It copies the FC statement
  byte for byte into a fresh namespace and closes it with Leung's theorem.
- Negative controls: three changed statements that Lean must reject, and a `sorry` placeholder that the
  axiom check must flag.
- Kernel replay with `leanchecker`.
- A comparison of the Mathlib definitions the statement uses, between Leung's Mathlib and FC's Mathlib.

## Pinned inputs

| Input | Pin |
|---|---|
| Leung's development | [`miraleung/formal-conjectures-proofs` @ `1c0bc1e398939d7f6bb512efbb0c844a60a33041`](https://github.com/miraleung/formal-conjectures-proofs/tree/1c0bc1e398939d7f6bb512efbb0c844a60a33041/erdos-60) (7 Dec 2026), registered as [PALOMAR-2026-12-09-000059](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000059&version=1), folder `erdos-60`, git tree `0930872ce390397d5ebade48c0a206db2b8ecfb5`. The Palomar preservation fork `PalomarArchive/miraleung--formal-conjectures-proofs--afa4385c0b4e` has the same commit and the same tree. Apache-2.0. Per-file SHA-256: [`logs/source-sha256.txt`](logs/source-sha256.txt). |
| Lean | `leanprover/lean4:v4.35.0-rc2` (commit 11acb17), official elan release |
| Mathlib | `065356127b1dc0016f66b7283ce0ce2c4055aa55` (tag v4.35.0-rc2), official cache (8,915 files). Other packages: [`logs/packages.txt`](logs/packages.txt) |
| FC statement | [`google-deepmind/formal-conjectures` @ `384a0d0e79b08027ae992a3feda8fa75c794806a`, `FormalConjectures/ErdosProblems/60.lean`](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/60.lean) (flipped in [PR #9348](https://github.com/google-deepmind/formal-conjectures/pull/9348)), SHA-256 `e49589f78e704b3663f7a1f592972f4076d6588507296a8f79855b4efa096e65` |

Leung's code is not copied here. [`scripts/replay.sh`](scripts/replay.sh) fetches it at the pinned commit
and checks the tree hash.

## Results (30 December 2026, Apple M4, macOS)

1. **Audit** ([`logs/audit.txt`](logs/audit.txt)). The 18 Lean files (38,861 lines) contain no
   `run_cmd`, `#eval` or other `#` commands, `initialize`, `IO`, `extern`, `implemented_by`, `unsafe`,
   `partial`, macro, elab, syntax or notation declarations, `import Lean`, `axiom`, `opaque`,
   `native_decide` or `skipKernelTC`. The only `sorry` is the statement file `Challenge.lean`, which is
   not imported by the proof. There is one `set_option maxHeartbeats 800000` and one
   `attribute [instance]`. `lakefile.toml` is declarative: one `require` (Mathlib v4.35.0-rc2) and
   three `lean_lib` targets, with no scripts or custom build steps. Leung's `scripts/` folder (Python,
   Ruby, shell) was not run.
2. **Build** ([`logs/build.log`](logs/build.log); the whole pipeline: [`logs/replay-console.txt`](logs/replay-console.txt)). `lake build Erdos60 Solution Challenge`: 8,951 jobs.
   The 17 proof modules were compiled from source; Mathlib came from its official cache. It took 3–4
   minutes (163 s and 240 s in two runs), at about 3 CPU cores on average. The only warning is the `sorry` in `Challenge.lean`. `lake --wfail build Erdos60 Solution`
   also passes.
3. **Bridge and axioms** ([`logs/check_lean.log`](logs/check_lean.log); full Lean outputs in `logs/lean-*.txt`). `Replay60.erdos_60`, with the
   FC statement, is proved by `exact Erdos60.erdos_60`. `#print axioms` for `Erdos60.erdos_60`,
   `Replay60.erdos_60` and `Replay60.c_ge_zero_variant_is_false` gives
   `[propext, Classical.choice, Quot.sound]` each time. No `sorryAx`.
4. **Negative controls.** Each control is the bridge statement with one change, closed by the same
   `exact Erdos60.erdos_60`. All three are rejected with `Type mismatch`:
   - M1: `c > 0` becomes `c ≥ 0`. This statement is false (take c = 0), and the bridge proves that it is
     false.
   - M2: the outer `¬` is removed, giving the original question.
   - M3: copies of `cycleGraph 3` are counted instead of `cycleGraph 4`.

   P0, the unchanged statement with `sorry`, compiles with a warning, and `#print axioms` lists
   `sorryAx`. So the axiom check does flag placeholders.
5. **Kernel replay.** `leanchecker -v Erdos60 Solution ReplayBridge60` replays the declarations of all
   17 author modules and of the bridge through the kernel, with no errors.
6. **Statement match** ([`logs/statement.txt`](logs/statement.txt)). The bridge statement is
   byte-identical to FC main. Leung's `Solution.lean` and `Challenge.lean` state it identically up to
   line breaks. FC marks it `research solved` and links PALOMAR-2026-12-09-000059.
7. **Definitions across Mathlib versions** ([`logs/mathlib-defs.txt`](logs/mathlib-defs.txt)). FC main
   builds against Mathlib `fc4f59e` (v4.36.0), and the replay uses `0653561`. The 13 declarations the
   statement depends on have identical source text in both versions: `extremalNumber`, `cycleGraph`,
   `Copy`, `IsContained`, `Free`, `Subgraph`, `Subgraph.coe`, `edgeFinset`, `Iso`, `Set.encard`,
   `Set.ncard`, `NNReal.sqrt` and `Real.sqrt`. FC's own `Hypergraph.extremalNumber` lives in another
   namespace, which `60.lean` does not open.

## Isolation

Everything that ran Lean or Lake ran under `sandbox-exec` with the profiles in [`sandbox/`](sandbox/),
through [`sandbox/run.sh`](sandbox/run.sh):

- `env -i`, with a minimal `PATH` (the Lean toolchain, `/usr/bin`, `/bin`) and `HOME` set to the build
  folder;
- `GIT_CONFIG_NOSYSTEM=1` and no askpass, so no git credential helper is reachable;
- `LEAN_NUM_THREADS=2` and `nice 10`;
- file writes allowed only in the build folder;
- no reads of file contents in the home folder except the build folder and the elan toolchains, which
  keeps out ssh keys, the GitHub CLI token and git credentials;
- keychain services denied.

The fetch step (`lake exe cache get`, which clones the pinned packages and downloads the Mathlib cache)
had network access. The build and every check ran with outbound network connections denied
(`(deny network*)`); local unix sockets were allowed (`(allow network* (local unix))`), so DNS lookups through the system resolver remained possible; the sandbox self-test checks HTTPS only.

The audit covers Leung's sources only. Lake also evaluates the `lakefile.lean` files of Mathlib and
ProofWidgets, and `lake exe cache get` compiles and runs Mathlib's cache tool. That is code from those
official upstream projects at the pinned revisions, run inside the same sandbox.

## Reproduce

```bash
elan toolchain install leanprover/lean4:v4.35.0-rc2
scripts/replay.sh ./build.noindex     # 9 min 15 s here, 8 GB; the logs land in build.noindex/logs
```

On Linux, run the same steps without the sandbox wrapper (or in a container):

```bash
cd erdos-60   # at the pinned commit
lake exe cache get && lake build Erdos60 Solution Challenge
bash <repo>/scripts/check_lean.sh <repo>/lean ./out
```

## Not checked

- We did not read the paper's proof or compare Leung's Lean development with the paper step by step.
  The hexagon record labels the paper as primarily AI-generated (OpenAI systems), and Leung's
  `formalization.yaml` records Gemini-assisted proof drafting and a self-assessed review. Our evidence
  is the Lean kernel: the build, the axiom reports and the `leanchecker` replay.
- We did not run `leanchecker --fresh`, which would replay all of Mathlib from an empty environment.
- We did not run Leung's comparator script, which needs Linux bubblewrap.

## Context

- The paper's authors have their own Lean disproof (`Ghuffy1/erdos60-jsp-submission`, Nov 2026), and
  Javier De Jesus has published a modified copy of Leung's proof without the He–Ma–Yang files
  (`javierdejesusda/erdos60-four-cycles`, 28 Dec 2026). This replay uses neither.
- Our earlier submissions on #60 on erdosproblemaday.com were partial results: nww4cf (VERIFIED
  PARTIAL: h(20) = h(21) = h(23) = 3, where h(n) is the fewest 4-cycles in a graph with ex(n; C4) + 1
  edges) and pt9p5k. The exact values h(n) = 2 for 14 ≤ n ≤ 18 come from the site's own July working
  report. These small values fit the disproof, which is asymptotic.

## Independent review

A separate, blind Claude referee re-checked this folder. It confirmed five things:
- the bridge statement is byte-identical to FC at 384a0d0;
- the elaborated statement `Expr` equals FC's, with no auto-bound names;
- its own rebuild produced `.olean` files bit-identical to ours;
- the axioms are only `propext`, `Classical.choice` and `Quot.sound`, and `leanchecker` exits with code 0;
- the 13 Mathlib definitions are identical at both pins (`Set` itself was not compared; see the caveat below).

It also tried 5 more tampered statements, and Lean rejected every one. The referee ran these checks
before the licence header lines were added to the Lean files. Those lines are comments only, and our
checks were run again after the change.

## Authorship and AI disclosure

Nacho Mascort directed the work and approved the isolation rules. He did not re-run or read the Lean
himself. Claude (Anthropic, Claude Opus 5.5, in Claude Code) did the audit, the build, the bridge and
the controls, and wrote the scripts and this text. A separate, blind Claude referee re-checked them.
Credit for the theorem goes to Howe, Huffman, Kohlmeyer and Kruer, and for the Lean proof to Mira Leung.

## License

MIT for the files written here (see [`LICENSE`](LICENSE)). Leung's development is Apache-2.0 and is not
redistributed. The FC statement quoted in the files under `lean/` comes from google-deepmind/formal-conjectures
at commit 384a0d0 and is Apache-2.0 (The Formal Conjectures Authors); each of those files says so in its header.

### Hardening of the replay script (30 Dec 2026, after an automated security review)
- `scripts/replay.sh` now refuses a non-empty work folder and uses `set -o pipefail`; the hash, audit, statement and Mathlib-definition checks all stop the run on failure.
- The sandbox may write only inside `<work>/sb`. The logs and the fetched FC statement live outside it, in `<work>/logs` and `<work>/fc60.lean`, so code run inside the sandbox cannot edit the evidence.
- Git runs with hooks and fsmonitor disabled and no global or system config. Package commits are read from `.git/HEAD` files inside the offline sandbox (so a symlink cannot expose home files), accepted only as 40-hex ids, and required to match, package for package, a copy of the hash-checked `lake-manifest.json` taken before any sandboxed code ran. This checks each package's checked-out commit, not its working-tree contents; the kernel replay (`leanchecker`) and the Mathlib definition comparison against GitHub are the checks that the statement means what it says.
- The sandbox profiles also deny Apple events, opening apps (`lsopen`), launchd job creation, and the pasteboard and LaunchServices services. The profiles are still `(allow default)` with targeted denials, not a full `(deny default)` allowlist; for stronger isolation use a disposable VM or a separate user account.
- The Lean checks were re-run under the hardened profile: axioms standard, M1–M3 rejected, P0 shows sorryAx, `ALL LEAN CHECKS PASS`.

### Caveat on `Set`
the 13-definition comparison did not include `Set` itself, which the statement uses through `{H' | ...}.ncard`. Mathlib PR #41506 (13 Oct 2026), between the two pins, turned `Set α` from the function type `α → Prop` (0653561) into a one-field structure with constructor `Set.ofPred` (fc4f59e). In both, `{x | p x}` elaborates to `Set.ofPred fun x ↦ p x`, membership reduces to `p a` by `rfl`, and `Set.ext` holds, so the statement means the same thing in both; but the Lean terms differ, and Leung's proof is kernel-checked against Mathlib 0653561 only, not against FC's Mathlib. FC links the proof anyway.

## Correction (31 Dec 2026)

An independent review of a later package that uses the same sandbox profile found that DNS queries could leave the build sandbox through the system resolver, because `sandbox/build-offline.sb` allows local unix sockets. Earlier wording here said "no network"; it now says what was denied (IP connections) and what was not (DNS through the system resolver). The builds, logs and results are unchanged.

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (tpph5g) marked it **VERIFIED, as a replay**, with the credit to Howe, Huffman, Kohlmeyer and Kruer and to Leung. It rebuilt Leung's proof at 1c0bc1e from source, got only the three standard axioms from its own bridge to FC main's exact statement, and rejected two changed statements. Its stated limits: leanchecker `--fresh` was not run, and the proof is checked on Mathlib 0653561 only, not on FC's fc4f59e (the gap described in the caveat above). Review: https://erdosproblemaday.com/submission/tpph5g
