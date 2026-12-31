/-
Copyright 2025 The Formal Conjectures Authors.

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
import Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex

/-!
# `SimpleGraph.chromaticCardinal`, copied from Formal Conjectures

The definition below (docstring, signature and body) is copied verbatim from
google-deepmind/formal-conjectures, file
`FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`, at commit
384a0d0e79b08027ae992a3feda8fa75c794806a (lines 129-133 there). It is the definition that
`FormalConjectures/ErdosProblems/1175.lean` uses. The Apache-2.0 header above is FC's.

Only the Lean module-system keywords around it (`module`, `public import`, `@[expose] public
section`) are dropped, because this project does not use the module system; they control
visibility only, not the meaning of the definition.
-/

namespace SimpleGraph

/-- The chromatic cardinal is the minimal number of colors need to color it. In contrast to
`chromaticNumber`, which assigns `⊤ : ℕ∞` to all non-finitely colorable graphs, this definition
returns a `Cardinal` and can therefore distinguish between different infinite chromatic numbers. -/
noncomputable def chromaticCardinal.{u} {V : Type u} (G : SimpleGraph V) : Cardinal :=
  sInf {κ : Cardinal | ∃ (C : Type u) (_ : Cardinal.mk C = κ), Nonempty (G.Coloring C)}

end SimpleGraph
