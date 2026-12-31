# Lean 4 formalization of Theorem S (Erdős #1175, submission uepndq)

**Status: FULL.** Theorem S (README §3.1 of `../repo/README.md`) is proved in Lean 4 + Mathlib with no
`sorry`, no `axiom` and no `native_decide`. Its axiom report is exactly
`[propext, Classical.choice, Quot.sound]`.

Theorem S⁺, the Lemma and the Corollary (§3.3–3.4) are proved too, but **from two cited theorems
(Todorcevic, Shelah) taken as explicit hypotheses**. These theorems are not in Mathlib and are not
proved here. They appear as the arguments `hA : CitedTheoremA` and `hB : CitedTheoremB`; no `axiom`
is declared. The Lemma `cf (κ^{<κ}) ≥ κ` needs no hypothesis.

Nothing here settles #1175. Everything is local: nothing has been published, pushed or submitted.

## What is proved

| Lean name | Paper | Hypotheses beyond Mathlib |
|---|---|---|
| `ShiftGraph1175.theorem_S : TheoremS` | Theorem S (§3.1) | none |
| `theorem_S_ord` | Theorem S for `Sh_2(μ)` on the ordinals below the initial ordinal of `μ` | none |
| `claim1` | Claim 1: the Erdős–Hajnal–Rado colouring takes `κ` values on `[X]²` for every `X` of size `ν⁺` | none |
| `claim2` | Claim 2: patterns plus pigeonhole on the regular `ν⁺` give `χ(H) ≥ κ` | none |
| `cliqueFree_three`, `colouringOf` | `H` is triangle-free and `c` properly colours it, so `χ(H) ≤ κ` | none |
| `exists_admissible_nu` | non-vacuity: `ν = ℵ_{τ+κ}` meets `κ^{<κ} ≤ ν` and `cf ν = κ` for every regular `κ` | none |
| `exists_threshold`, `theorem_S_aleph_one` | threshold form (a `μ₀` for each regular uncountable `κ`); the case `κ = ℵ₁` | none |
| `le_cof_powerlt` | Lemma (§3.3): `cf (κ^{<κ}) ≥ κ` for regular `κ` (via König) | none |
| `claim1_plus` | Claim 1⁺: a colouring from `ρ⁺ ↛ [ρ⁺]²_σ`, `σ ≥ κ` | none (it takes `ρ⁺ ↛ [ρ⁺]²_σ` as an argument) |
| `theorem_S_plus : CitedTheoremA → CitedTheoremB → TheoremSPlus` | Theorem S⁺ (§3.3) | the cited theorems A and B |
| `corollary : CitedTheoremA → CitedTheoremB → Corollary` | Corollary (§3.4), "every `μ > 2^κ`" | the cited theorems A and B |
| `theorem_S_plus_of_not_regular`, `exists_threshold_of_citedA` | **not in the README, see "An observation" below** | the cited theorem A |

The proof of Theorem S follows the paper. One change of presentation: the paper first restricts to
`μ = ν⁺`. The Lean proof keeps the whole well-order `α` and works inside `lowPart α ν`, the
elements with at most `ν` predecessors. That set has more than `ν` elements whenever `#α > ν`
(`lt_mk_lowPart`), so it plays the role of `ν⁺`. The colouring `c(a,b) = π(e_b(a))` uses
`N = ν.ord.ToType`, a cofinal `S ⊆ N` of size `cf ν = κ`, and `π γ ∈ S` with `π γ ≥ γ`. Claim 1's
"fibres" argument becomes "a subset of `N` of size `< cf ν` is bounded". In Claim 2 the pattern of
`y` records, for each `d`-colour `k`, the common `c`-colour of the arcs into `y` with `d`-colour `k`,
or `none`. That is a function `C → Option S`, and there are at most `κ^{#C} ≤ κ^{<κ} ≤ ν` of them.

## The exact statement

The definitions are in `ShiftGraph1175/Defs.lean` (ours) and `ShiftGraph1175/FC/` (copied from FC).

```lean
-- FC's definition, copied verbatim (FC 384a0d0,
-- FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean lines 129-133)
noncomputable def chromaticCardinal.{u} {V : Type u} (G : SimpleGraph V) : Cardinal :=
  sInf {κ : Cardinal | ∃ (C : Type u) (_ : Cardinal.mk C = κ), Nonempty (G.Coloring C)}

-- ours: Sh_2(α), with vertices the pairs (a, b), a < b, and edges {(a,b),(b,c)}
def shiftGraph (α : Type*) [LinearOrder α] : SimpleGraph {p : α × α // p.1 < p.2} where
  Adj p q := p.1.2 = q.1.1 ∨ q.1.2 = p.1.1
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun p h => h.elim p.2.ne' p.2.ne'⟩

-- ours: Theorem S
def TheoremS : Prop :=
  ∀ (κ : Cardinal.{u}), ℵ₀ < κ → κ.IsRegular →
  ∀ (ν : Cardinal.{u}), κ ^< κ ≤ ν → ν.ord.cof = κ →
  ∀ (μ : Cardinal.{u}), Order.succ ν ≤ μ →
  ∀ (α : Type u) [LinearOrder α] [WellFoundedLT α], #α = μ →
    ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

theorem theorem_S : TheoremS.{u}
```

How it lines up with FC's `erdos_1175` (copied verbatim, as the `Prop` `Erdos1175.erdos_1175_statement`,
in `ShiftGraph1175/FC/Erdos1175.lean`): the conclusion has the same form, `∃ (H : G.Subgraph),
H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ`, with `G = shiftGraph α` and the same
`chromaticCardinal`. Everything lives in one universe `u`, as in FC: `κ, ν, μ : Cardinal.{u}` and
`α : Type u`.

Formalization choices:
- `κ^{<κ}` is Mathlib's `κ ^< κ` (`Cardinal.powerlt`, `⨆ θ < κ, κ ^ θ`), which is the README's
  `sup {κ^θ : θ < κ}`.
- `ν⁺` is `Order.succ ν`.
- `cf ν` is `ν.ord.cof`. Mathlib defines cofinality on ordinals (and orders) only, and writes the
  cofinality of a cardinal `ν` as `ν.ord.cof`; there is no separate `Cardinal.cof`.
- "Regular and uncountable" is `ℵ₀ < κ ∧ κ.IsRegular`.
- `Sh_2(μ)` is `shiftGraph α` for any well-order `α` (`LinearOrder` + `WellFoundedLT`) with
  `#α = μ`. `theorem_S_ord` is the special case `α = μ.ord.ToType`, the ordinals below the initial
  ordinal of `μ`.
- The subgraph `H` built in the proof is spanning (`H.verts = univ`) and not induced, as in the paper.
- Two hypotheses of `TheoremS` are stronger than the proof needs. `κ.IsRegular` is not used: it
  follows from `cf ν = κ`, since a cofinality is regular. `ℵ₀ < κ` is used only as `ℵ₀ ≤ κ`. Both
  are kept so that the statement matches §3.1.
- FC's file uses Lean's module system (`module`, `public import`, `@[expose] public section`). The
  copies drop those keywords, which control visibility only; the definition and the statement are
  byte-identical (checked by `scripts/check_statements.py`).

Not formalized:
- §3.0 (the line-digraph formula). So the Corollary is stated as "for every `μ > 2^κ`", not as "for
  every shift graph of chromatic number `> κ`". `exists_threshold` bounds the size of the index set,
  not the chromatic number.
- Theorem S′ (§3.2).
- `Pr₁` itself (see below).

## The cited theorems (hypotheses, not axioms)

```lean
-- λ ↛ [λ]²_θ: a colouring of the pairs of λ.ord.ToType with θ colours that takes every colour
-- on the pairs of every subset of size λ
def NegSquareBracket (lam θ : Cardinal.{u}) : Prop :=
  ∃ (T : Type u) (_ : #T = θ) (f : {p : lam.ord.ToType × lam.ord.ToType // p.1 < p.2} → T),
    ∀ A : Set lam.ord.ToType, #A = lam → f '' pairsIn A = Set.univ

-- Todorcevic 1987, §5 (5.1)-(5.2) + Solovay splitting: ρ⁺ ↛ [ρ⁺]²_{ρ⁺} for regular ρ
def CitedTheoremA : Prop :=
  ∀ ρ : Cardinal.{u}, ρ.IsRegular → NegSquareBracket (succ ρ) (succ ρ)

-- Shelah, Cardinal Arithmetic II, Concl. 4.1(a), Pr₁(ρ⁺,ρ⁺,cf ρ,cf ρ) for singular ρ;
-- only its consequence ρ⁺ ↛ [ρ⁺]²_{cf ρ} (singletons as the t_α, [Ei10]) is assumed
def CitedTheoremB : Prop :=
  ∀ ρ : Cardinal.{u}, ℵ₀ ≤ ρ → ρ.ord.cof < ρ → NegSquareBracket (succ ρ) ρ.ord.cof
```

`TheoremSPlus` and `Corollary` are stated in `ShiftGraph1175/TheoremSPlus.lean`, in the same shape
as `TheoremS`. A mistake in how A or B is rendered here would affect only `theorem_S_plus`,
`corollary` and the observation below, not `theorem_S`. These renderings have not been reviewed.

## An observation (not in the README, not refereed)

The Lean proof of Theorem S⁺ never uses the regularity of `κ` (`theorem_S_plus_general` has no
`κ.IsRegular` hypothesis). Regularity enters only in Theorem S, through `cf ν = κ`, and in the
Lemma. Take `ρ = (κ^{<κ})⁺`, which is regular. Then Cited Theorem A alone gives
`theorem_S_plus_of_not_regular` for **every** uncountable `κ`, singular ones included: every
`Sh_2(α)` with `#α ≥ (κ^{<κ})⁺⁺` has a triangle-free subgraph of chromatic cardinal exactly `κ`.
`exists_threshold_of_citedA` is the threshold form. README §5 lists singular `κ` as not covered.
This covers it for shift graphs, but only modulo Todorcevic's theorem. It has not been reviewed,
and the submission text has not been changed.

## Toolchain and pins

| Input | Pin |
|---|---|
| Lean | `leanprover/lean4:v4.35.0-rc2` (commit `11acb17ec6b07a8f9e9173e6845197929540936b`), official elan toolchain in `~/.elan/toolchains` |
| Mathlib | tag `v4.35.0-rc2` = commit `065356127b1dc0016f66b7283ce0ce2c4055aa55` (16 Sep 2026) |
| Mathlib's dependencies | as in `lake-manifest.json`: batteries `ed9b316`, aesop `75d936c`, Qq `786b7ac`, proofwidgets `4c70ac0`, plausible `e509482`, LeanSearchClient `95e037b`, importGraph `10930f8`, Cli `2842b98` |
| Formal Conjectures (statement and definition copied) | `google-deepmind/formal-conjectures` @ `384a0d0e79b08027ae992a3feda8fa75c794806a` (main, 30 Dec 2026), local clone `~/Workspace/erdos/refs/formal-conjectures` |

The Mathlib checkout was not fetched. It is an APFS copy-on-write clone (`cp -c`) of the already
built checkout from the approved Erdős #60 replay
(`~/Workspace/erdos/replay/hardening2.noindex/r060/sb/src/erdos-60/.lake/packages`, 8,555 `.olean`
files, every package clean at its manifest commit). That checkout was only read. Lake rebuilt none
of Mathlib: each build compiles only our 6 modules.

FC main itself is on Lean v4.36.0 and Mathlib `fc4f59e`. The copied definition and statement are
elaborated here on the older pin. Between the two pins Mathlib turned `Set` into a structure
(mathlib4 #41506). The copied text uses only `{κ | …}`, `sInf` and `Nonempty`, so it means the
same on both. We did not rebuild on FC's own pins: no built checkout of them is on disk.

## Isolation

Every Lean and Lake command ran under `sandbox/run.sh` with `sandbox/build-offline.sb`. These are
the hardened profiles of the approved #143 replay, copied unchanged.
- `env -i`: minimal `PATH`, `HOME=lean.noindex`, `TMPDIR` and caches inside it, no git credential helpers.
- `nice -n 10` and `LEAN_NUM_THREADS=2`. One Lake process at a time.
- No terminal: stdin is `/dev/null` and the output goes to log files.
- Writes only inside `lean.noindex`.
- No reads in the home folder except `lean.noindex` and the elan toolchains.
- `(deny network*)` except local unix sockets.

`logs/sandbox-selftest.txt` checks this with positive controls. It shows the environment, then
that HTTPS to github.com is refused, reading `lean/` and `~/.gitconfig` is denied, writing `lean/logs`
is denied, and writing inside the build folder works. No step had network access, because nothing
was fetched.

Outside the sandbox only the following ran:
- `rsync`, copying sources into the build folder;
- `cp -c`, the package clone;
- `python3 -I`, for the statement check and the audit, reading files only;
- `git rev-parse` and `git show` on the local FC clone, with no global or system config, and hooks
  and fsmonitor off.

The logs in `lean/logs/` are written through the inherited stdout, outside the sandbox's writable
folder.

## How to rebuild

```bash
cd ~/Workspace/erdos/pipeline/p1175/lean
# only if lean.noindex/proj/.lake/packages is missing:
scripts/setup.sh ~/Workspace/erdos/replay/hardening2.noindex/r060/sb/src/erdos-60/.lake/packages
scripts/build.sh            # lake build in the sandbox; log in lean.noindex/logs/build.log
scripts/check.sh            # all checks; logs in lean/logs/
```

`scripts/check.sh` runs these checks, and ends with `CHECK: ALL PASS` only if all of them pass:
1. `scripts/check_statements.py` (`logs/statements.txt`). It reads FC at `384a0d0` from the git
   object store and checks that `chromaticCardinal` (docstring, signature, body), the body of
   `erdos_1175` and both Apache-2.0 headers are byte-identical to our copies.
2. `scripts/audit_sources.py` (`logs/audit.txt`). It strips comments and strings, then checks that
   no `sorry`, `admit`, `axiom`, `native_decide`, `opaque`, `implemented_by`, `extern`, `unsafe`,
   `partial`, `run_cmd`, `#eval`, `IO`, `macro`/`elab`/`syntax`/`notation`, `meta`, `import Lean`,
   `skipKernelTC`, `ofReduceBool`, `set_option` or `instance` appears, and that the only imports are
   Mathlib and our own modules.
3. `checks/check_lean.sh`, run in the sandbox (`logs/check-lean.txt`):
   - a fresh build of our modules (our `.lake/build` is deleted first), with no error, warning or
     `sorry`;
   - the 16 axiom reports of `checks/Axioms.lean`;
   - the controls: P1, Theorem S written out in full and closed by `theorem_S`, is accepted. M1
     (`= succ κ`), M2 (`CliqueFree 2`) and M3 (`ℵ₀ ≤ κ`, regularity dropped) are rejected with
     `Type mismatch`. P0, the statements proved by `sorry`, reports `sorryAx`;
   - `leanchecker` (kernel replay) on each of our modules.

Without the macOS sandbox (for example on Linux), run `lake build` and `lake env lean
checks/Axioms.lean` in a copy of this folder that has the same `lake-manifest.json`. `lake exe cache
get` fetches Mathlib's `.olean` files for `0653561`; that step needs network, so run it separately.

## Axioms output (31 Dec 2026, `logs/check-lean.txt`)

```
'ShiftGraph1175.theorem_S' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.theorem_S_ord' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.claim1' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.claim2' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.cliqueFree_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.exists_admissible_nu' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.exists_threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.theorem_S_aleph_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.le_cof_powerlt' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.claim1_plus' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.of_negSquareBracket' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.theorem_S_plus_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.theorem_S_plus' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.corollary' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.theorem_S_plus_of_not_regular' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShiftGraph1175.exists_threshold_of_citedA' depends on axioms: [propext, Classical.choice, Quot.sound]
```

For `theorem_S_plus`, `corollary` and the observation, the cited theorems do not show up in this
list, because they are hypotheses: the types are `CitedTheoremA → CitedTheoremB → TheoremSPlus`, and
so on.

## Files

- `ShiftGraph1175/FC/ChromaticCardinal.lean`, `ShiftGraph1175/FC/Erdos1175.lean`: the FC copies
  (Apache-2.0, The Formal Conjectures Authors, with FC's headers).
- `ShiftGraph1175/Defs.lean`: `shiftGraph`, `TheoremS`.
- `ShiftGraph1175/TheoremS.lean`: the proof of Theorem S (359 lines).
- `ShiftGraph1175/TheoremSPlus.lean`: S⁺, the Lemma, the Corollary and the observation.
- `checks/`: `Axioms.lean`, the controls and `check_lean.sh`.
- `scripts/`: `setup.sh`, `build.sh`, `check.sh`, `check_statements.py` and `audit_sources.py`.
- `sandbox/`: `run.sh` and the profiles, copied from the #143 replay.
- `logs/`: the check logs.

## Licence and authorship

MIT (see `LICENSE`) for the files written here. The two files under `ShiftGraph1175/FC/` are copied
from google-deepmind/formal-conjectures and are Apache-2.0 (The Formal Conjectures Authors).

Nacho Mascort directed the work and set the isolation rules. Claude (Anthropic, Claude Opus 5.5, in
Claude Code) wrote the Lean, the scripts and this text. No human has checked the Lean.
The evidence is the Lean kernel: the build, `leanchecker` and the axiom reports.

## Known limits of the scripts

An automated security review of the helper scripts (31 Dec 2026) found the following. None of them affects the result: Lean's kernel checks the proofs, and `leanchecker` replays our modules. They matter only if you build untrusted code with these scripts.

- `scripts/build.sh` writes the build log into a folder that the sandboxed build can write, and `build.sh` and `check.sh` run `rsync --delete` into `proj/` from outside the sandbox. A malicious build could plant a symlink there and redirect those writes. The scripts do not reject a symlinked `proj/` or log path.
- `scripts/audit_sources.py` is a simple lexer. It does not handle Lean character literals or raw strings (`r"…"`, `r#"…"#`) exactly, and its list of forbidden commands is a denylist (for example, `run_meta` and `builtin_initialize` are not on it). Read it as a quick screen, not a guarantee.
- `scripts/setup.sh` checks only that the reused Mathlib checkout's `.git/HEAD` names the pinned commit. It does not verify the working tree or the prebuilt `.olean` files against a trusted manifest, and `leanchecker` replays our modules, not Mathlib's. A fully independent check would fetch Mathlib at the pinned commit from the official cache, or replay the imported Mathlib modules as well.
