#!/usr/bin/env python3
"""Compare the source text of the declarations that the Formal Conjectures statement of erdos_1199
relies on, between Leung's pins (used for the replay) and FC main's pins: Mathlib, and the Lean core
library for `Fin` and addition on `Nat`.

Reads files from raw.githubusercontent.com (no code is executed). Usage:
    python3 -I compare_mathlib_defs.py
"""
import re
import sys
import urllib.request

REPLAY_MATHLIB = "065356127b1dc0016f66b7283ce0ce2c4055aa55"  # Leung's lake-manifest (v4.35.0-rc2)
FC_MATHLIB = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"      # FC 384a0d0 lake-manifest (v4.36.0)
REPLAY_LEAN = "v4.35.0-rc2"                                   # Leung's lean-toolchain
FC_LEAN = "v4.36.0"                                           # FC 384a0d0 lean-toolchain

MATHLIB = "https://raw.githubusercontent.com/leanprover-community/mathlib4/{rev}/{path}"
LEAN4 = "https://raw.githubusercontent.com/leanprover/lean4/{rev}/{path}"

# (source, file, regex for the declaration's first line)
DECLS = [
    ("mathlib", "Mathlib/Data/Set/Defs.lean", r"(def|structure) Set \(α : Type u\)"),
    ("mathlib", "Mathlib/Data/Set/Defs.lean", r"(protected def Mem \(s : Set α\) \(a : α\)|protected Mem : α → Prop)"),
    ("mathlib", "Mathlib/Data/Set/Defs.lean", r"instance : Membership α \(Set α\)"),
    ("mathlib", "Mathlib/Data/Set/CoeSort.lean", r"@\[coe, reducible\] def Elem "),
    ("mathlib", "Mathlib/Data/Set/CoeSort.lean", r"instance : CoeSort \(Set α\) \(Type u\)"),
    ("mathlib", "Mathlib/Data/Set/Operations.lean", r"def image2 "),
    ("mathlib", "Mathlib/Algebra/Group/Pointwise/Set/Basic.lean", r"protected def mul : Mul \(Set α\)"),
    ("mathlib", "Mathlib/Algebra/Group/Pointwise/Set/Basic.lean", r"scoped\[Pointwise\] attribute \[instance\] Set\.mul Set\.add"),
    ("mathlib", "Mathlib/Basic/Finite/Defs.lean", r"class inductive Finite "),
    ("mathlib", "Mathlib/Basic/Finite/Defs.lean", r"protected def Finite \(s : Set α\)"),
    ("mathlib", "Mathlib/Basic/Finite/Defs.lean", r"protected def Infinite \(s : Set α\)"),
    ("mathlib", "Mathlib/Logic/Equiv/Defs.lean", r"structure Equiv "),
    ("lean4", "src/Init/Prelude.lean", r"structure Fin \(n : Nat\)"),
    ("lean4", "src/Init/Prelude.lean", r"protected def Nat\.add"),
    ("lean4", "src/Init/Prelude.lean", r"instance instAddNat : Add Nat"),
]


# Differences that are known and explained (not a change of meaning; see the README).
KNOWN = {
    "Set": (
        "mathlib4 #41506 (ba9c63d, 13 Oct 2026, between the two pins) made `Set α` a one-field structure "
        "(constructor `Set.ofPred`, field `Set.Mem`) instead of the function type `α → Prop`. In both pins "
        "`{x | p x}` elaborates to `Set.ofPred fun x ↦ p x`, `a ∈ s` is `Set.Mem`, `a ∈ {x | p x}` reduces to "
        "`p a` by rfl, and sets are equal when they have the same members (`Set.ext`). So `Set α` still "
        "corresponds one to one to predicates on α, and the statement means the same in both pins; the Lean "
        "terms differ."),
}

# the two declarations covered by KNOWN["Set"]
KNOWN_DECLS = {DECLS[0][2], DECLS[1][2]}


def fetch(source: str, rev: str, path: str) -> str:
    url = (MATHLIB if source == "mathlib" else LEAN4).format(rev=rev, path=path)
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read().decode("utf-8")


def block(text: str, start_regex: str) -> str:
    """The declaration around its first line: the lines directly above it up to a blank line (its
    attributes and the end of its docstring), and everything below it up to a blank line followed
    by an unindented line."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if re.match(r"\s*" + start_regex, line):
            first = index
            while first > 0 and lines[first - 1].strip():
                first -= 1
            last = index
            while last + 1 < len(lines):
                following = lines[last + 1]
                if not following.strip():
                    nxt = next((l for l in lines[last + 2:] if l.strip()), "")
                    if not nxt.startswith((" ", "\t")):
                        break
                last += 1
            return "\n".join(l.rstrip() for l in lines[first:last + 1])
    return ""


def main() -> int:
    cache: dict = {}
    differences = unexplained = 0
    explained: set = set()
    for source, path, start in DECLS:
        revs = (REPLAY_MATHLIB, FC_MATHLIB) if source == "mathlib" else (REPLAY_LEAN, FC_LEAN)
        texts = []
        for rev in revs:
            key = (source, rev, path)
            if key not in cache:
                cache[key] = fetch(source, rev, path)
            texts.append(block(cache[key], start))
        same = texts[0] == texts[1] and texts[0] != ""
        known = not same and all(texts) and start in KNOWN_DECLS
        differences += 0 if same else 1
        unexplained += 0 if same or known else 1
        match = next((l for l in texts[0].splitlines() if re.match(r"\s*" + start, l)), "(not found)")
        label = "SAME" if same else ("KNOWN DIFF" if known else "DIFF")
        print(f"{label}  {source}:{path}  ::  {match.strip()}  ({len(texts[0].splitlines())} lines)")
        if not same:
            print("  --- replay pin:\n" + texts[0] + "\n  --- FC pin:\n" + texts[1] + "\n")
            if known:
                explained.add("Set")
    print(f"\n{len(DECLS) - differences}/{len(DECLS)} declarations have identical source text in "
          f"mathlib4@{REPLAY_MATHLIB[:7]} vs mathlib4@{FC_MATHLIB[:7]} and lean4@{REPLAY_LEAN} vs lean4@{FC_LEAN}.")
    for name in sorted(explained):
        print(f"Known difference ({name}): {KNOWN[name]}")
    print(f"Unexplained differences: {unexplained}.")
    return 0 if unexplained == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
