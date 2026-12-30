#!/usr/bin/env python3
"""Statement checks for the Erdős #60 replay (reads files only, runs no Lean).

1. The statement of Replay60.erdos_60 in lean/ReplayBridge60.lean is byte-identical to
   `theorem erdos_60` in Formal Conjectures (FC) FormalConjectures/ErdosProblems/60.lean at FC_COMMIT,
   and FC marks it `research solved` with a formal_proof link to PALOMAR-2026-12-09-000059.
2. Up to whitespace, it is also identical to Leung's statement in Solution.lean and Challenge.lean.
3. Each negative control differs from the bridge statement by exactly one intended substitution.

Usage: python3 -I check_statement.py <path to Leung's erdos-60 folder> [<local copy of FC 60.lean>]
"""
import hashlib
import re
import sys
import urllib.request
from pathlib import Path

FC_COMMIT = "384a0d0e79b08027ae992a3feda8fa75c794806a"
FC_URL = ("https://raw.githubusercontent.com/google-deepmind/formal-conjectures/"
          f"{FC_COMMIT}/FormalConjectures/ErdosProblems/60.lean")
REPO = Path(__file__).resolve().parent.parent
BRIDGE = REPO / "lean" / "ReplayBridge60.lean"
CONTROLS = {
    "M1_c_ge_zero.lean": ("c > 0 ∧", "c ≥ 0 ∧"),
    "M2_no_negation.lean": ("    ¬ (∃ c", "    (∃ c"),
    "M3_triangles.lean": ("≃g cycleGraph 4)", "≃g cycleGraph 3)"),
}


def statement(text: str) -> str:
    """Text from `theorem erdos_60 :` up to and including the first `:=`."""
    match = re.search(r"theorem erdos_60 :.*?:=", text, flags=re.S)
    if not match:
        raise SystemExit("statement not found")
    return match.group(0)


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

    print(f"FC 60.lean @ {FC_COMMIT[:7]} sha256 {hashlib.sha256(fc_text.encode()).hexdigest()}")
    fc_statement = statement(fc_text)
    bridge_statement = statement(BRIDGE.read_text(encoding="utf-8"))
    report(fc_statement == bridge_statement, "bridge statement is byte-identical to FC main erdos_60")
    attribute = re.search(r"@\[category ([^,\]]+),[^\]]*\]\s*theorem erdos_60 :", fc_text, flags=re.S)
    report(attribute is not None and attribute.group(1).strip() == "research solved",
           "FC marks erdos_60 `research solved`")
    report("PALOMAR-2026-12-09-000059" in fc_text, "FC formal_proof link names PALOMAR-2026-12-09-000059")
    for name in ("Solution.lean", "Challenge.lean"):
        other = statement((leung / name).read_text(encoding="utf-8"))
        report(squash(other) == squash(fc_statement),
               f"Leung's {name} statement equals FC's up to whitespace")
    for name, (old, new) in CONTROLS.items():
        control = statement((REPO / "lean" / "controls" / name).read_text(encoding="utf-8"))
        ok = bridge_statement.count(old) == 1 and bridge_statement.replace(old, new) == control
        report(ok, f"control {name} = bridge statement with {old.strip()!r} -> {new.strip()!r}")
    placeholder = statement((REPO / "lean" / "controls" / "P0_sorry_placeholder.lean").read_text(encoding="utf-8"))
    report(placeholder == bridge_statement, "placeholder control P0 has the unchanged statement")
    print(f"\n{'ALL PASS' if failures == 0 else str(failures) + ' FAILURE(S)'}")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
