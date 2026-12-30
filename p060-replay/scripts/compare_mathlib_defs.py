#!/usr/bin/env python3
"""Compare the source text of the Mathlib declarations that the Formal Conjectures statement of
erdos_60 relies on, between Leung's Mathlib pin (used for the replay) and FC main's Mathlib pin.

Reads files from raw.githubusercontent.com (no code is executed). Usage:
    python3 -I compare_mathlib_defs.py [--offline DIR_A DIR_B]
"""
import re
import sys
import urllib.request

REPLAY_MATHLIB = "065356127b1dc0016f66b7283ce0ce2c4055aa55"  # Leung's lake-manifest (v4.35.0-rc2)
FC_MATHLIB = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"      # FC 384a0d0 lake-manifest (v4.36.0)

# (file, regex that starts the declaration)
DECLS = [
    ("Mathlib/Combinatorics/SimpleGraph/Extremal/Basic.lean", r"noncomputable def extremalNumber "),
    ("Mathlib/Combinatorics/SimpleGraph/CycleGraph.lean", r"def cycleGraph : "),
    ("Mathlib/Combinatorics/SimpleGraph/Copy.lean", r"structure Copy "),
    ("Mathlib/Combinatorics/SimpleGraph/Copy.lean", r"abbrev IsContained "),
    ("Mathlib/Combinatorics/SimpleGraph/Copy.lean", r"abbrev Free "),
    ("Mathlib/Combinatorics/SimpleGraph/Subgraph.lean", r"structure Subgraph "),
    ("Mathlib/Combinatorics/SimpleGraph/Subgraph.lean", r"protected def coe "),
    ("Mathlib/Combinatorics/SimpleGraph/Finite.lean", r"def edgeFinset : "),
    ("Mathlib/Combinatorics/SimpleGraph/Maps.lean", r"abbrev Iso "),
    ("Mathlib/Data/Set/Card.lean", r"noncomputable def encard "),
    ("Mathlib/Data/Set/Card.lean", r"noncomputable def ncard "),
    ("Mathlib/Analysis/Real/Sqrt.lean", r"noncomputable def sqrt : ℝ≥0 ≃o ℝ≥0"),
    ("Mathlib/Analysis/Real/Sqrt.lean", r"@\[irreducible\] noncomputable def sqrt \(x : ℝ\)"),
]


def fetch(rev: str, path: str) -> str:
    url = f"https://raw.githubusercontent.com/leanprover-community/mathlib4/{rev}/{path}"
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read().decode("utf-8")


def block(text: str, start_regex: str) -> str:
    """The declaration from its start line up to the first blank line."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if re.match(r"\s*" + start_regex, line):
            out = []
            for following in lines[index:]:
                if not following.strip():
                    break
                out.append(following.rstrip())
            return "\n".join(out)
    return ""


def main() -> int:
    cache: dict = {}
    differences = 0
    for path, start in DECLS:
        texts = []
        for rev in (REPLAY_MATHLIB, FC_MATHLIB):
            key = (rev, path)
            if key not in cache:
                cache[key] = fetch(rev, path)
            texts.append(block(cache[key], start))
        same = texts[0] == texts[1] and texts[0] != ""
        differences += 0 if same else 1
        first_line = texts[0].splitlines()[0] if texts[0] else "(not found)"
        print(f"{'SAME' if same else 'DIFF'}  {path}  ::  {first_line.strip()}")
        if not same:
            print("  --- replay Mathlib:\n" + texts[0] + "\n  --- FC Mathlib:\n" + texts[1])
    print(f"\n{len(DECLS) - differences}/{len(DECLS)} declarations have identical source text "
          f"in mathlib4@{REPLAY_MATHLIB[:7]} and mathlib4@{FC_MATHLIB[:7]}.")
    return 0 if differences == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
