#!/usr/bin/env python3
"""Statement checks for the Erdős #1199 replay (reads files only, runs no Lean).

1. The statement of Replay1199.erdos_1199 in lean/ReplayBridge1199.lean is byte-identical to
   `theorem erdos_1199` in Formal Conjectures (FC) FormalConjectures/ErdosProblems/1199.lean at
   FC_COMMIT, and FC marks it `research solved` with a formal_proof link to PALOMAR-2026-12-09-000064.
2. It is also byte-identical to Leung's statement in Solution.lean and Challenge.lean.
3. Each negative control differs from the bridge statement by exactly one intended substitution,
   and the bridge's "variant is false" lemmas state the negation of controls M2 and M3.

Usage: python3 -I check_statement.py <path to Leung's erdos-1199 folder> [<local copy of FC 1199.lean>]
"""
import hashlib
import re
import sys
import urllib.request
from pathlib import Path

FC_COMMIT = "384a0d0e79b08027ae992a3feda8fa75c794806a"
FC_URL = ("https://raw.githubusercontent.com/google-deepmind/formal-conjectures/"
          f"{FC_COMMIT}/FormalConjectures/ErdosProblems/1199.lean")
PALOMAR_ID = "PALOMAR-2026-12-09-000064"
REPO = Path(__file__).resolve().parent.parent
BRIDGE = REPO / "lean" / "ReplayBridge1199.lean"
CONTROLS = {
    "M1_three_colours.lean": ("(color : ℕ → Fin 2)", "(color : ℕ → Fin 3)"),
    "M2_distinct_colours.lean": ("color n = color m", "color n ≠ color m"),
    "M3_swapped_quantifiers.lean": ("∀ (color : ℕ → Fin 2), ∃ (A : Set ℕ),",
                                    "∃ (A : Set ℕ), ∀ (color : ℕ → Fin 2),"),
}
# bridge lemma name -> control whose statement it negates
NEGATED = {
    "ne_variant_is_false": "M2_distinct_colours.lean",
    "swapped_variant_is_false": "M3_swapped_quantifiers.lean",
}


def statement(text: str, name: str = "erdos_1199") -> str:
    """Text from `theorem <name> :` up to and including the first `:=`."""
    match = re.search(r"theorem " + re.escape(name) + r" :.*?:=", text, flags=re.S)
    if not match:
        raise SystemExit(f"statement {name} not found")
    return match.group(0)


def body(stmt: str) -> str:
    """The proposition: the statement without `theorem <name> :` and the final `:=`."""
    return re.sub(r"^theorem \S+ :", "", stmt)[:-2]


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    leung = Path(sys.argv[1])
    if len(sys.argv) > 2:
        fc_text = Path(sys.argv[2]).read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(FC_URL, timeout=60) as response:
            fc_text = response.read().decode("utf-8")
    failures = 0

    def report(ok: bool, message: str) -> None:
        nonlocal failures
        failures += 0 if ok else 1
        print(("PASS  " if ok else "FAIL  ") + message)

    print(f"FC 1199.lean @ {FC_COMMIT[:7]} sha256 {hashlib.sha256(fc_text.encode()).hexdigest()}")
    fc_statement = statement(fc_text)
    bridge_text = BRIDGE.read_text(encoding="utf-8")
    bridge_statement = statement(bridge_text)
    report(fc_statement == bridge_statement, "bridge statement is byte-identical to FC main erdos_1199")
    attribute = re.search(r"@\[category ([^,\]]+),[^\]]*\]\s*theorem erdos_1199 :", fc_text, flags=re.S)
    report(attribute is not None and attribute.group(1).strip() == "research solved",
           "FC marks erdos_1199 `research solved`")
    report(attribute is not None and PALOMAR_ID in attribute.group(0),
           f"FC formal_proof link of erdos_1199 names {PALOMAR_ID}")
    report("open Pointwise" in fc_text and "open Pointwise" in bridge_text,
           "FC and the bridge both `open Pointwise` (A+A is Mathlib's pointwise sumset)")
    for name in ("Solution.lean", "Challenge.lean"):
        other = statement((leung / name).read_text(encoding="utf-8"))
        report(other == fc_statement, f"Leung's {name} statement is byte-identical to FC's")
    for name, (old, new) in CONTROLS.items():
        control = statement((REPO / "lean" / "controls" / name).read_text(encoding="utf-8"))
        ok = bridge_statement.count(old) == 1 and bridge_statement.replace(old, new) == control
        report(ok, f"control {name} = bridge statement with {old.strip()!r} -> {new.strip()!r}")
    for lemma, name in NEGATED.items():
        control = statement((REPO / "lean" / "controls" / name).read_text(encoding="utf-8"))
        negation = squash(body(statement(bridge_text, lemma)))
        report(negation == "¬ (" + squash(body(control)) + ")",
               f"bridge lemma {lemma} states the negation of control {name}")
    placeholder = statement((REPO / "lean" / "controls" / "P0_sorry_placeholder.lean").read_text(encoding="utf-8"))
    report(placeholder == bridge_statement, "placeholder control P0 has the unchanged statement")
    print(f"\n{'ALL PASS' if failures == 0 else str(failures) + ' FAILURE(S)'}")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
