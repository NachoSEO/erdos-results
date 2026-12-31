/-
Copyright 2026 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
import Sierpinski1175.FC.ChromaticCardinal
import Mathlib.Combinatorics.SimpleGraph.Clique

/-!
# The statement of Erdős Problem 1175, copied from Formal Conjectures

The proposition `erdos_1175_statement` below is the type of FC's theorem `Erdos1175.erdos_1175`,
copied verbatim from google-deepmind/formal-conjectures, file
`FormalConjectures/ErdosProblems/1175.lean`, at commit 384a0d0e79b08027ae992a3feda8fa75c794806a
(the file on `main` on 31 Dec 2026). There it is a `theorem ... := by sorry`, tagged
`research open`; here it is recorded as a `def ... : Prop`, so that no `sorry` is involved. It is
not proved here (it is an open problem). It is recorded only so that the shape of our results
(`Sierpinski1175.Defs`) can be compared with it: the same `chromaticCardinal`, the same
`G.Subgraph`, the same `H.coe.CliqueFree 3`. The Apache-2.0 header above is FC's.
-/

open Cardinal SimpleGraph

namespace Erdos1175

/-- FC's `erdos_1175` (main statement), as a proposition. -/
def erdos_1175_statement : Prop :=
    ∀ (κ : Cardinal), ℵ₀ < κ →
      ∃ (μ : Cardinal),
        ∀ (V : Type*) (G : SimpleGraph V), G.chromaticCardinal = μ →
          ∃ (H : G.Subgraph), H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

end Erdos1175
