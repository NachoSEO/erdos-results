# NOT OUR PROOF: an independent replay of Mira Leung's Lean proof of Erdős Problem #1199

**NOT OUR PROOF.** This repository is a replay: an independent rebuild of someone else's Lean proof,
checked against the Formal Conjectures statement. The mathematics is by **Wen Huang, Zhengxing Lian,
Song Shao, Rongzhong Xiao, Leiye Xu and Shuhao Zhang** ("An affirmative answer to Owings's sumset
question", [arXiv:2607.17333](https://arxiv.org/abs/2607.17333) (v3, 29 July 2026; the site's report audited
v2 of 23 July). It uses
Hindman's 1979 theorem on two-cell partitions with long blocks. The Lean formalization is by
**Mira Leung**
([miraleung/formal-conjectures-proofs](https://github.com/miraleung/formal-conjectures-proofs/tree/fe89b6601e7a779f9a0a9832644ef2b1dbdcad17/erdos-1199),
folder `erdos-1199`, registered as
[PALOMAR-2026-12-09-000064](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000064&version=1)).
Her metadata says it was written with Gemini's help. The question is J. C. Owings's (Problem E2494, Amer. Math. Monthly 81, 1974). We claim
no part of the proof and no priority.

Note on names: Leung's README, her `formalization.yaml` and the Palomar record give the last three
authors as "Huihui Xiao, Hui Xu, Xiankun Zhang". The arXiv record gives Rongzhong Xiao, Leiye Xu
and Shuhao Zhang, FC's initials agree (its reference reads "Xiao, R., Xu, L., and Zhang, S."), and we
use the arXiv names.

## The question and the answer

Erdős #1199 (Owings's question): in every 2-colouring of ℕ, is there an infinite set A such that all
elements of A + A have the same colour? Here A + A = {a + b : a, b ∈ A} includes the doubles 2a.
**The answer is yes.** Formal Conjectures (FC) marked `Erdos1199.erdos_1199` `research solved`, with a
`formal_proof` link to Leung's Palomar entry, in PR #9781 (commit 753a3e3, merged 25 December 2026).
The statement at FC main 384a0d0 has had this form since 14 October 2026, when FC PR #6762 removed
an `answer(sorry) ↔` wrapper:

```lean
open Pointwise

theorem erdos_1199 :
    ∀ (color : ℕ → Fin 2), ∃ (A : Set ℕ),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n = color m := by
```

Lean's ℕ contains 0, and the problem colours the positive integers. These are the same question.
Our bridge proves the positive form from the FC form (`Replay1199.erdos_1199_pos`): A can be taken
inside {1, 2, …}, so every element of A + A is at least 2 and the colours of 0 and 1 play no role.
FC's file also has `erdos_1199.variants.three` (Hindman's three-colour counterexample), which is a
separate statement with its own proof link, and a `test` lemma. Neither is part of this replay.

## What is ours

- An independent rebuild of Leung's development at its pinned commit, on macOS, with the build
  sandboxed: IP connections denied (DNS lookups through the system resolver remained possible), writes only inside the build folder, and no reads of the home folder
  outside it.
- A static audit of the sources before building, with a self-test showing that the audit flags
  each pattern it looks for.
- A self-test of the sandbox profiles, with positive controls.
- Our own bridge, [`lean/ReplayBridge1199.lean`](lean/ReplayBridge1199.lean). It copies the FC
  statement byte for byte into a fresh namespace and closes it with Leung's theorem. It adds two
  corollaries that restate the result in the problem's own terms: the positive-integer form, and
  the partition form "B + B ⊆ C or B + B ⊆ ℕ \ C", the shape of the paper's Theorem 1.1. The
  partition corollary is over Lean's ℕ, which includes 0, while the paper's ℕ is {1, 2, …}; the
  positive-integer corollary is the one that excludes 0.
- Negative controls: three changed statements that Lean must reject (two of them proved false in the
  bridge), and a `sorry` placeholder that the axiom check must flag.
- Kernel replay with `leanchecker`.
- A second rebuild of the same, unchanged sources on FC's own pins (Lean v4.36.0, Mathlib `fc4f59e`),
  with the same bridge, controls and kernel replay, so the proof is checked on both pins.
- A comparison of the definitions the statement uses, between Leung's Mathlib and Lean and FC's
  Mathlib and Lean, and a scan of FC's helper libraries.

## Pinned inputs

| Input | Pin |
|---|---|
| Leung's development | `miraleung/formal-conjectures-proofs` @ `fe89b6601e7a779f9a0a9832644ef2b1dbdcad17` (8 Dec 2026), folder `erdos-1199`, git tree `3048b5431d93ead1eff6c35c90175bbdc27f90c9`. The folder is unchanged at the repository's current head. The Palomar preservation fork `PalomarArchive/miraleung--formal-conjectures-proofs--afa4385c0b4e` has the same commit, with tag `palomar/PALOMAR-2026-12-09-000064-v1/fe89b66…`, and the same tree. `Challenge.lean` and `Solution.lean` match the SHA-256 hashes in the Palomar record. License Apache-2.0: the repository `LICENSE` matches the record's hash. Per-file SHA-256: [`logs/source-sha256.txt`](logs/source-sha256.txt). |
| Lean | `leanprover/lean4:v4.35.0-rc2` (Leung's `lean-toolchain`), official elan release |
| Mathlib | `065356127b1dc0016f66b7283ce0ce2c4055aa55` (tag v4.35.0-rc2), official cache (8,915 files). Other packages: [`logs/packages.txt`](logs/packages.txt). The same pins as in the Palomar record. |
| FC statement | `google-deepmind/formal-conjectures` @ `384a0d0e79b08027ae992a3feda8fa75c794806a`, `FormalConjectures/ErdosProblems/1199.lean`, SHA-256 `8af1b85f00217832f1bd540c0b12300876b11492dcf048ca359ee2d21ea9ac95` |
| FC's pins (step 7) | Lean `leanprover/lean4:v4.36.0` and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag v4.36.0), read from FC's `lean-toolchain` and `lake-manifest.json` at 384a0d0 ([`logs/fcpin-pins.txt`](logs/fcpin-pins.txt)). Other packages from Mathlib's own `lake-manifest.json` at that commit (SHA-256 `11887e45…af9b5`): [`logs/fcpin-packages.txt`](logs/fcpin-packages.txt). Official elan release and official Mathlib cache (9,117 files). |

Leung's code is not copied here. [`scripts/replay.sh`](scripts/replay.sh) fetches it at the pinned commit
and checks the tree hash and every file hash.

## Results (30 December 2026, Apple M4, macOS)

1. **Audit** ([`logs/audit.txt`](logs/audit.txt)). The four Lean files (1,324 lines; the proof is
   `Erdos1199/Proof.lean`, 1,252 lines) contain no `run_cmd`, `#eval` or other `#` commands,
   `initialize`, `IO`, `extern`, `implemented_by`, `unsafe`, `partial`, macro, elab, syntax or
   notation declarations, `import Lean`, `meta` declarations, `axiom`, `opaque`, `native_decide`,
   `skipKernelTC`, `set_option` or `attribute` commands. The only `sorry` is in the statement file
   `Challenge.lean`, which the proof does not import. The only import outside the project is
   `Mathlib`. `lakefile.toml` is declarative: one `require` (Mathlib v4.35.0-rc2), three `lean_lib`
   targets and three elaboration options (`pp.unicode.fun`, `relaxedAutoImplicit = false`,
   `maxSynthPendingDepth = 3`), with no scripts, executables or custom targets. Leung's `scripts/`
   folder (Python, Ruby, shell) was not run. The audit fails closed. Its self-test
   ([`logs/audit-selftest.txt`](logs/audit-selftest.txt)) plants one line per pattern: all 18 are
   flagged and the audit fails. A clean folder, whose only `sorry` is in `Challenge.lean`, passes.
2. **Build** ([`logs/build.log`](logs/build.log); the whole pipeline:
   [`logs/replay-console.txt`](logs/replay-console.txt)). `lake build Erdos1199 Solution Challenge`:
   8,937 jobs. The four project modules (`Challenge`, `Erdos1199.Proof`, `Erdos1199`, `Solution`) were
   compiled from source; Mathlib came from its official cache. Wall time 15 s (`Erdos1199.Proof` itself took 7.6 s). The only warning is the `sorry` in `Challenge.lean`.
   `lake --wfail build Erdos1199 Solution` also passes.
3. **Bridge and axioms** ([`logs/check_lean.log`](logs/check_lean.log); full Lean outputs in
   `logs/lean-*.txt`). `Replay1199.erdos_1199`, with the FC statement, is proved by
   `exact Erdos1199.erdos_1199`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for
   all seven reports: `Erdos1199.erdos_1199`, `Erdos1199Proof.erdos_1199_proof`,
   `Replay1199.erdos_1199`, `Replay1199.erdos_1199_pos`, `Replay1199.erdos_1199_partition`,
   `Replay1199.ne_variant_is_false` and `Replay1199.swapped_variant_is_false`. No `sorryAx`. The
   bridge compiles without warnings.
4. **Negative controls.** Each control is the bridge statement with one change, closed by the same
   `exact Erdos1199.erdos_1199`. All three are rejected with `Type mismatch`:
   - M1: `Fin 2` becomes `Fin 3`. This statement is false: Hindman (1979) gave a 3-colouring with no
     infinite monochromatic A + A. That is FC's `erdos_1199.variants.three`, which we do not prove
     here.
   - M2: `color n = color m` becomes `color n ≠ color m`. This is false (take n = m), and the bridge
     proves it false.
   - M3: the quantifiers are swapped, so one set A must work for every colouring. This is false
     (colour a + a differently from everything else), and the bridge proves it false.

   P0, the unchanged statement with `sorry`, compiles with a warning, and `#print axioms` lists
   `sorryAx`. So the axiom check does flag placeholders.
5. **Kernel replay.** `leanchecker -v Erdos1199 Erdos1199.Proof Solution ReplayBridge1199` (Lean
   v4.35.0-rc2) replays the declarations of the three author modules and of the bridge through the
   kernel, with no errors.
6. **Statement match** ([`logs/statement.txt`](logs/statement.txt)). The bridge statement is
   byte-identical to FC main, and so are Leung's `Solution.lean` and `Challenge.lean` statements.
   FC marks it `research solved` with the PALOMAR-2026-12-09-000064 link, and the FC file and the
   bridge both `open Pointwise`. Only `Solution.lean` is imported. Its namesake in `Challenge.lean`
   ends in `sorry`, and the axiom report shows no `sorryAx`.
7. **Definitions across versions** ([`logs/mathlib-defs.txt`](logs/mathlib-defs.txt)). FC main
   builds with Lean v4.36.0 and Mathlib `fc4f59e`; Leung's project uses Lean v4.35.0-rc2 and Mathlib
   `0653561`, from 16 September 2026. Thirteen of the fifteen declarations the statement rests on
   have identical source text in both: the `Membership` instance on `Set`, `Set.Elem` and its `CoeSort`,
   `Set.image2`, pointwise `Set.mul`/`Set.add` and its `Pointwise` scoping, `Finite`, `Set.Finite`,
   `Set.Infinite`, `Equiv`, `Fin`, `Nat.add` and `instAddNat`. **The other two differ:** Mathlib
   PR #41506 (commit ba9c63d, 13 October 2026), between the two pins, turned `Set α` from the
   function type `α → Prop` into a one-field structure (constructor `Set.ofPred`, field `Set.Mem`).
   In both versions `{x | p x}` is `Set.ofPred fun x ↦ p x` and `a ∈ s` unfolds to `Set.Mem`, so
   `a ∈ {x | p x}` reduces to `p a` by `rfl`, and two sets with the same members are equal
   (`Set.ext`). Sets of naturals and their membership, sums and infinitude therefore mean the same
   in both versions, and so does the statement. The Lean terms differ, though, so we checked the
   proof on both pins: on Leung's (results 2 to 5) and on FC's (result 9).
8. **FC helper libraries** ([`logs/fc-util-scan.txt`](logs/fc-util-scan.txt)). FC's `1199.lean`
   imports `FormalConjecturesUtil`, which imports `FormalConjecturesForMathlib`; our bridge imports
   Mathlib only. A scan of those 314 files at 384a0d0 finds no instance, attribute, notation or
   redefinition that touches `Set` addition, membership, `ℕ`, `Fin`, `Set.Finite` or `Set.Infinite`.
9. **Rebuild on FC's pins** (step 7 of `replay.sh`; [`logs/fcpin-project.txt`](logs/fcpin-project.txt),
   [`logs/fcpin-build.log`](logs/fcpin-build.log),
   [`logs/fcpin-check_lean.log`](logs/fcpin-check_lean.log), Lean outputs in `logs/fcpin-lean-*.txt`).
   [`scripts/make_fcpin_project.sh`](scripts/make_fcpin_project.sh) makes a second project from
   Leung's: his four Lean files byte for byte (hash-checked before and after the copy), his
   `lakefile.toml` with one line changed (Mathlib `v4.35.0-rc2` → `v4.36.0`), `lean-toolchain`
   `v4.36.0`, and a `lake-manifest.json` whose Mathlib entry is `fc4f59e` and whose other packages are
   copied from Mathlib's own manifest at that commit. The manifest keeps Leung's top-level fields,
   including its name `Green25Upper`. The same sandbox and the same fail-closed checks apply:
   - `lake exe cache get` fetched 9,117 cache files, and the package pins read from each
     `.git/HEAD` match Mathlib's manifest;
   - `lake build Erdos1199 Solution Challenge`: 18,260 jobs, the four project modules compiled from
     source (`Erdos1199.Proof` in 7.5 s), and the only warning is the `sorry` in
     `Challenge.lean`; `lake --wfail build Erdos1199 Solution` passes;
   - the bridge gives the same seven axiom reports, all `[propext, Classical.choice, Quot.sound]`,
     with no `sorryAx`; M1, M2 and M3 are rejected with `Type mismatch`; P0 shows `sorryAx`;
   - `leanchecker` v4.36.0 replays `Erdos1199.Proof`, `Solution` and `ReplayBridge1199`, one module
     per call, each with exit 0 and its single `replaying` line, with the stack limit raised to
     65520 KB (`ulimit -s 65520`). `Erdos1199.lean` is import-only: the script checks that it is
     exactly `module` and `public import Erdos1199.Proof`, so it declares nothing of its own.
   - **A leanchecker crash, disclosed.** leanchecker treats each argument as a module-name prefix and
     replays every matching module in its own parallel task (`src/LeanChecker.lean` at v4.36.0). With
     two or more modules in one call, this version fails intermittently, before any kernel replay.
     Mostly it segfaults (exit 139). That includes `leanchecker Erdos1199`, whose prefix also matches
     `Erdos1199.Proof`: in one of our trial runs it crashed 20 times out of 20. All 25 crash reports
     that macOS kept for leanchecker on 30 December put the crash at the same place: a bad memory
     access in `Lean.findOLean` while the modules are being imported
     ([`logs/fcpin-leanchecker-crashes-trials.txt`](logs/fcpin-leanchecker-crashes-trials.txt), from
     the referee's runs and our trial runs). macOS keeps at most 25 per program, so it wrote none
     during the logged run ([`logs/fcpin-leanchecker-crashes.txt`](logs/fcpin-leanchecker-crashes.txt)).
     The stack limit makes no difference. In the logged run, the two calls made for the record
     failed ([`logs/fcpin-lean-leanchecker-records.out.txt`](logs/fcpin-lean-leanchecker-records.out.txt)).
     `leanchecker -v Erdos1199` exited 139. The four-module call exited 1 with `failed to read file`
     on a Mathlib `.olean` that is present and readable (`Mathlib/Data/Set/SMulAntidiagonal.olean`),
     and blamed `ReplayBridge1199`, which passes on its own call. On Leung's pins, leanchecker
     v4.35.0-rc2 replayed all four in one call without a crash. We read this as a fault of the tool,
     not of the proof, but we report it.

## Isolation

Everything that ran Lean or Lake, on both pins, ran under `sandbox-exec` with the profiles in
[`sandbox/`](sandbox/), through [`sandbox/run.sh`](sandbox/run.sh):

- `env -i`, with a minimal `PATH` (the Lean toolchain, `/usr/bin`, `/bin`) and `HOME` set to the
  sandbox folder;
- `GIT_CONFIG_NOSYSTEM=1` and no askpass, so no git credential helper is reachable;
- `LEAN_NUM_THREADS=2` and `nice 10`;
- file writes allowed only in `<work>/sb`. The logs, the fetched FC statement and the scans are
  written outside it by [`scripts/replay.sh`](scripts/replay.sh), so nothing run inside the sandbox
  can change the evidence;
- no reads of file contents in the home folder except `<work>/sb` and the elan toolchains, which
  keeps out ssh keys, the GitHub CLI token and git credentials;
- keychain services, Apple events, app launching (`lsopen`), launchd job creation, the pasteboard and
  `launchservicesd` denied.

[`scripts/sandbox_selftest.sh`](scripts/sandbox_selftest.sh) checks these rules in a throwaway folder
before the fetch ([`logs/sandbox-selftest.txt`](logs/sandbox-selftest.txt)). Under both profiles it can
read and write inside its sandbox folder, which are the positive controls. It cannot read or write a
file in the home folder outside it, write in `/tmp`, open an app or read the pasteboard. An HTTPS
connection to github.com fails under the build profile and succeeds under the fetch profile. A
"blocked" result only means that the command failed. For app launching and the pasteboard there is
no positive control, because one would launch an app or read the user's clipboard.

`replay.sh` stops at the first failed check, refuses a work folder that is not empty, and runs git
with `core.hooksPath=/dev/null`, `core.fsmonitor=false`, no system or global config and no prompts.
After the sandboxed fetch it no longer runs git inside the sandbox-writable folder: the package pins
in `logs/packages.txt` and `logs/fcpin-packages.txt` are read from each `.git/HEAD`. Before making the
FC-pin copy it re-checks the hashes of Leung's files, since the first build could have written there.

The git clones (Leung's repository, and FC's helper libraries for the scan) and the raw-file
downloads (FC's `1199.lean`, `lean-toolchain` and `lake-manifest.json`, Mathlib's `lake-manifest.json`
and the definition sources) ran outside the sandbox, from `replay.sh`. They executed no fetched code:
git ran with hooks off and no global config, and the downloaded files were only hashed, compared or
read as data by `python3 -I`.

The two fetch steps (`lake exe cache get`, which clones the pinned packages and downloads Mathlib's
cache) had network access, inside the sandbox. The build and every check ran with outbound network connections denied
(`(deny network*)`); local unix sockets were allowed (`(allow network* (local unix))`), so DNS lookups through the system resolver remained possible; the sandbox self-test checks HTTPS only.

**Limits.** The profiles start from `(allow default)` and deny specific things: writes, reads of the
home folder, network, keychain and the services above. Anything not named there is allowed, for
example reading files outside the home folder, or the mach services that are not listed.
`sandbox-exec` is also deprecated by Apple. A disposable virtual machine or container with no
credentials would give stronger isolation. The audit covers Leung's sources only. Lake also evaluates the
`lakefile.lean` files of Mathlib's dependencies, and `lake exe cache get` compiles and runs Mathlib's
cache tool. That is code from those official upstream projects at the pinned revisions, run inside
the same sandbox.

## Reproduce

```bash
elan toolchain install leanprover/lean4:v4.35.0-rc2
elan toolchain install leanprover/lean4:v4.36.0
scripts/replay.sh ./build.noindex     # 6 min 20 s here, about 16 GB; the logs land in build.noindex/logs
                                      # the folder must be empty and inside your home folder
```

On Linux, run the same steps without the sandbox wrapper (or in a container):

```bash
cd erdos-1199   # at the pinned commit
lake exe cache get && lake build Erdos1199 Solution Challenge
bash <repo>/scripts/check_lean.sh <repo>/lean ./out
# FC's pins: make the copy, then the same lake commands inside it
bash <repo>/scripts/make_fcpin_project.sh . <Mathlib fc4f59e lake-manifest.json> \
  fc4f59e577feb1a4956671bc04ac18aaaf8cd842 ../fcpin ../fcpin-expected-packages.txt
cd ../fcpin && lake exe cache get && lake build Erdos1199 Solution Challenge
bash <repo>/scripts/check_lean.sh <repo>/lean ./out per-module
```

## Not checked

- We did not read the paper's proof or compare Leung's Lean development with the paper step by step.
  Leung's `formalization.yaml` records Gemini-assisted drafting and a self-assessed review. Our
  evidence is the Lean kernel: the build, the axiom reports and the `leanchecker` replay. The
  proof does not take Hindman's theorem as a hypothesis: Leung's file proves the thick-colour case
  and the infinite Ramsey theorem it needs from scratch.
- We did not run `leanchecker --fresh`, which would replay all of Mathlib from an empty environment.
- We did not run Leung's comparator script, which needs Linux bubblewrap. Palomar's record reports
  its own run with two external kernels, con-ron and nanoda, and lists SHA-256 digests of the Lean
  tools it used (`lean`, `lake`, `leanchecker`, `leanexport`).

## Context

- The site's own working report on #1199 (27 July 2026) found the arXiv proof, audited its
  reduction modulo the named Stone–Čech facts and Hindman's corollary, and labelled the problem FOUND.
  It contains no Lean.
- Other Lean proofs exist and this replay uses none of them: HongJin HE's `hongjin-he/erdos-lean`
  (September 2026, positive-integer form), also submitted in his open pull request #1201 on
  `TheJustinSunPrize/awards` ("JSP-001004: Erdős #1199 solved (affirmative answer) + Lean proof",
  opened 18 September 2026), a port of it in Left to Solve
  (`lefttosolve2/open-math-agents`), and the Boundless Research Team's Zenodo record 25737186
  (29 December 2026). FC's `erdos_1199.variants.three` links Howie Hwong's proof of Hindman's
  three-colour counterexample.
- Plasma AI's public library (`plasma-ai/erdos`) records its own kernel replay and statement review
  of Leung's proof (22 December 2026). We did not use it.

## Independent review

A separate Claude instance, acting as a blind referee, re-checked this replay from the files, not from
our conclusions. It confirmed the statement match, the pins and the audit, rebuilt the project in its
own sandbox, got the same seven standard axiom reports, and wrote seven tampered statements of its own
(A finite, ℤ in place of ℕ, A * A in place of A + A, the colour fixed to 0, A only nonempty, A in
place of A + A, and A + A + {1}), all rejected when closed by Leung's theorem. leanchecker passed, and it found our corollaries correct. It also rebuilt Leung's
unchanged sources on FC's pins, which is where the leanchecker crash in result 9 was first seen. Its verdict was "holds with fixes". The fixes are in this version: the FC-pin
rebuild as step 7 of our own pipeline, and corrections to this text.

## Authorship and AI disclosure

Nacho Mascort directed the work and approved the isolation rules. He did not check the Lean or the
logs himself, and did not read the paper or the Lean proof. Claude (Anthropic, Claude Opus 5.5, in
Claude Code) did the audit, wrote the bridge, the controls and the scripts, ran the builds and wrote
this text. A separate blind Claude referee re-checked them, including the rebuild on FC's pins (see
above). Credit for the theorem goes to Huang, Lian, Shao, Xiao, Xu and Zhang, for the question to
Owings, and for the Lean proof to Mira Leung.

## License

MIT for the files written here (see [`LICENSE`](LICENSE)). Leung's development is Apache-2.0 and is not
redistributed. The FC statement quoted in `lean/` is Apache-2.0 (The Formal Conjectures Authors).

## Correction (31 Dec 2026)

An independent review of a later package that uses the same sandbox profile found that DNS queries could leave the build sandbox through the system resolver, because `sandbox/build-offline.sb` allows local unix sockets. Earlier wording here said "no network"; it now says what was denied (IP connections) and what was not (DNS through the system resolver). The builds, logs and results are unchanged.

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (5ucqey) marked it **VERIFIED, as a replay**: the proof and the mathematics are not ours. It rebuilt Leung's proof at fe89b66 on her pins, got only the three standard axioms from its own bridge to FC main's exact statement, and rejected two changed statements. Its stated limits: no rebuild on FC's own pins (our FC-pin rebuild is noted as ours), and leanchecker `--fresh` was not run. Review: https://erdosproblemaday.com/submission/5ucqey
