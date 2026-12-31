#!/usr/bin/env python3
"""Statement checks for the Erdős #143 replay (reads files only, runs no Lean).

usage: python3 -I check_statement.py <FC main 143.lean> <FC 9097e2f 143.lean> <DD checkout> <LtS checkout>

1. FC main (384a0d0): parts (i), (ii), (iii) are `research solved`, behrend_bound is `research open`.
2. Our copies (lean/Bridge143.lean, lean/Bridge143LtS.lean, lean/FcPin143.lean) of FC main's
   `WellSeparatedSet` and of the statements are byte-identical to FC main (FcPin143.lean: the same
   propositions up to whitespace, since there they sit inside `(type_of% …) = (…)`).
3. FC main against FC 9097e2f (the Left to Solve pin): `WellSeparatedSet` and part (i) are identical;
   main's part (ii) is the negation of 9097e2f's `(A) (h : WellSeparatedSet A) : Summable …`, whose
   form FcPin143.lean states; part (iii) is new on main.
4. DanDaDaDanDan: `WellSeparatedSet` and `erdos_143.parts.i` are byte-identical to FC main; the
   hypothesis `kll` in FcPin143.lean is `Erdos143.erdos_143_log_sum`'s statement, word for word.
5. Left to Solve: the two theorems are `OMA.solution : type_of% @Erdos143.erdos_143.parts.i` and
   `OMA.disproof : ¬ (type_of% @Erdos143.erdos_143.parts.ii)`.
6. Each tampered control is the bridge statement with exactly one change, and the same proof.
"""
import hashlib
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LEAN = REPO / "lean"
LTS_I = "proofs/Erdos143.erdos_143.parts.i.lean"
LTS_II = "proofs/Erdos143.erdos_143.parts.ii.lean"
failures = 0


def report(ok: bool, message: str) -> None:
    global failures
    failures += 0 if ok else 1
    print(("PASS  " if ok else "FAIL  ") + message)


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def statement(text: str, name: str) -> str:
    """Text from `theorem <name>` up to (not including) the first `:=` that ends the statement."""
    m = re.search(r"theorem " + re.escape(name) + r"(?=[\s:(]).*?(?=:= )", text, flags=re.S)
    if not m:
        raise SystemExit(f"statement {name} not found")
    return m.group(0)


def body(stmt: str) -> str:
    """The proposition of `theorem <name> : P`."""
    return re.sub(r"^theorem \S+ :", "", stmt, count=1)


def proof(text: str, name: str) -> str:
    """The proof text of `theorem <name> … := by …` up to the next blank line."""
    m = re.search(r"theorem " + re.escape(name) + r"(?=[\s:(]).*?:= by\n(.*?)(?:\n\n|\Z)", text, flags=re.S)
    if not m:
        raise SystemExit(f"proof of {name} not found")
    return m.group(1)


def definition(text: str) -> str:
    m = re.search(r"def WellSeparatedSet \(A : Set ℝ\) : Prop :=\n(?:  .*\n)+", text)
    if not m:
        raise SystemExit("def WellSeparatedSet not found")
    return m.group(0)


def attribute(text: str, name: str) -> str:
    m = re.search(r"@\[category ([^,\]]+)[^\]]*\]\s*theorem " + re.escape(name) + r"\b", text)
    return m.group(1).strip() if m else "missing"


def main() -> int:
    if len(sys.argv) != 5:
        print(__doc__)
        return 2
    fc_main, fc_pin = (Path(a).read_text(encoding="utf-8") for a in sys.argv[1:3])
    dd, lts = Path(sys.argv[3]), Path(sys.argv[4])
    for label, t in (("FC main 384a0d0", fc_main), ("FC 9097e2f", fc_pin)):
        print(f"{label} 143.lean sha256 {hashlib.sha256(t.encode()).hexdigest()}")
    parts = {p: f"erdos_143.parts.{p}" for p in ("i", "ii", "iii")}

    # 1. FC main categories
    for p, name in parts.items():
        report(attribute(fc_main, name) == "research solved", f"FC main marks {name} `research solved`")
    report(attribute(fc_main, "erdos_143.variants.behrend_bound") == "research open",
           "FC main marks erdos_143.variants.behrend_bound `research open` (not claimed)")
    fc_def = definition(fc_main)
    fc_stmt = {p: statement(fc_main, n) for p, n in parts.items()}

    # 2. our copies
    bridge = (LEAN / "Bridge143.lean").read_text(encoding="utf-8")
    bridge_lts = (LEAN / "Bridge143LtS.lean").read_text(encoding="utf-8")
    fcpin = (LEAN / "FcPin143.lean").read_text(encoding="utf-8")
    for fname, text, ps in (("Bridge143.lean", bridge, ("iii", "i")), ("Bridge143LtS.lean", bridge_lts, ("i", "ii"))):
        report(definition(text) == fc_def, f"{fname}: WellSeparatedSet byte-identical to FC main")
        for p in ps:
            report(statement(text, parts[p]) == fc_stmt[p], f"{fname}: {parts[p]} byte-identical to FC main")
    report(definition(fcpin) == fc_def, "FcPin143.lean: WellSeparatedSet byte-identical to FC main")
    for p in parts:
        m = re.search(r"theorem parts_" + p + r"_eq : \(type_of% @Erdos143\." + re.escape(parts[p]) + r"\) =\n(.*?)\) := rfl",
                      fcpin, flags=re.S)
        ok = m is not None and squash(m.group(1)).lstrip("(") == squash(body(fc_stmt[p]))
        report(ok, f"FcPin143.lean: parts_{p}_eq compares FC's own {parts[p]} with FC main's text")

    # 3. FC main against the LtS pin
    report(definition(fc_pin) == fc_def, "FC 9097e2f: WellSeparatedSet identical to FC main")
    report(statement(fc_pin, parts["i"]) == fc_stmt["i"], "FC 9097e2f: erdos_143.parts.i identical to FC main")
    pin_ii = statement(fc_pin, parts["ii"])
    m = re.fullmatch(r"theorem erdos_143\.parts\.ii \(A : Set ℝ\) \(h : WellSeparatedSet A\) :\s*(.*?)\s*", pin_ii, flags=re.S)
    concl = squash(m.group(1)) if m else None
    report(concl is not None and squash(body(fc_stmt["ii"])) == "¬ ∀ (A : Set ℝ), WellSeparatedSet A → " + concl,
           "FC main erdos_143.parts.ii = ¬ (FC 9097e2f's erdos_143.parts.ii as a ∀ statement)")
    # the binder `h` is renamed `_h` (unused-variable linter); binder names do not change the proposition
    m2 = re.search(r"theorem parts_ii_lts_form_eq :\n(.*?) =\n", fcpin, flags=re.S)
    report(m2 is not None and concl is not None and
           squash(m2.group(1)) == "(¬ ∀ (A : Set ℝ) (_h : Erdos143.WellSeparatedSet A), " + concl + ")",
           "FcPin143.lean: parts_ii_lts_form_eq states the negation of FC 9097e2f's erdos_143.parts.ii (binder h renamed _h)")
    report("erdos_143.parts.iii" not in fc_pin, "FC 9097e2f has no erdos_143.parts.iii (added on main in FC #6777)")

    # 4. DanDaDaDanDan
    dd_basic = (dd / "Erdos143/Basic.lean").read_text(encoding="utf-8")
    dd_main = (dd / "Erdos143.lean").read_text(encoding="utf-8")
    report(definition(dd_basic) == fc_def, "DD Erdos143/Basic.lean: WellSeparatedSet byte-identical to FC main")
    report(statement(dd_main, parts["i"]) == fc_stmt["i"], "DD Erdos143.lean: erdos_143.parts.i byte-identical to FC main")
    m = re.search(r"theorem erdos_143_log_sum \(A : Set ℝ\) \(hA : WellSeparatedSet A\) :\n(.*?) := by", dd_main, flags=re.S)
    dd_concl = squash(m.group(1)) if m else None
    print(f"      DD erdos_143_log_sum: (A : Set ℝ) (hA : WellSeparatedSet A) : {dd_concl}")
    m = re.search(r"\(kll : ∀ \(A : Set ℝ\) \(_hA : Erdos143\.WellSeparatedSet A\),\n(.*?)\) :\n", fcpin, flags=re.S)
    report(m is not None and dd_concl is not None and squash(m.group(1)) == dd_concl,
           "FcPin143.lean: hypothesis kll is Erdos143.erdos_143_log_sum's statement word for word (binder hA renamed _hA)")
    reduction = (LEAN / "Reduction143.lean").read_text(encoding="utf-8")
    m = re.search(r"\(hlog : (.*?)\) :\n", reduction, flags=re.S)
    report(m is not None and squash(m.group(1)) == dd_concl,
           "Reduction143.lean: hypothesis hlog is Erdos143.erdos_143_log_sum's conclusion word for word")

    # 5. Left to Solve
    t1 = (lts / LTS_I).read_text(encoding="utf-8")
    t2 = (lts / LTS_II).read_text(encoding="utf-8")
    report(len(re.findall(r"^theorem OMA\.solution : type_of% @Erdos143\.erdos_143\.parts\.i :=", t1, flags=re.M)) == 1,
           "LtS (i): theorem OMA.solution : type_of% @Erdos143.erdos_143.parts.i")
    report(len(re.findall(r"^theorem OMA\.disproof : ¬ \(type_of% @Erdos143\.erdos_143\.parts\.ii\) :=", t2, flags=re.M)) == 1,
           "LtS (ii): theorem OMA.disproof : ¬ (type_of% @Erdos143.erdos_143.parts.ii)")
    for label, t in (("(i)", t1), ("(ii)", t2)):
        report(not re.search(r"^\s*namespace (OMA\.)?Erdos143\b|^\s*(theorem|lemma|def|abbrev) (OMA\.)?Erdos143\.", t, flags=re.M),
               f"LtS {label}: declares nothing in Erdos143 or OMA.Erdos143 (the statement guard issue does not arise)")

    # 6. controls: (file, base file, base theorem, old, new)
    controls = [
        ("dd/M1_loglog.lean", bridge, "erdos_143.parts.iii", "(fun n : ℕ ↦ Real.log n)", "(fun n : ℕ ↦ Real.log (Real.log n))"),
        ("dd/M2_counting.lean", bridge, "erdos_143.parts.iii", "Set.Iio (n : ℝ), 1 / x)", "Set.Iio (n : ℝ), (1 : ℝ))"),
        ("dd/M3_no_separation.lean", bridge, "erdos_143.parts.iii", "WellSeparatedSet A →", "A ⊆ Set.Ioi 1 →"),
        ("dd/M4_part_i_one.lean", bridge, "erdos_143.parts.i", "atTop = 0", "atTop = 1"),
        ("lts/M1_i_one.lean", bridge_lts, "erdos_143.parts.i", "atTop = 0", "atTop = 1"),
        ("lts/M2_i_limsup.lean", bridge_lts, "erdos_143.parts.i", "liminf", "limsup"),
        ("lts/M3_i_no_separation.lean", bridge_lts, "erdos_143.parts.i", "WellSeparatedSet A →", "A ⊆ Set.Ioi 1 →"),
        ("lts/M4_ii_no_negation.lean", bridge_lts, "erdos_143.parts.ii", "¬ ∀", "∀"),
        ("lts/M5_ii_squared.lean", bridge_lts, "erdos_143.parts.ii", "1 / (x * Real.log x)", "1 / (x * Real.log x) ^ 2"),
        ("lts/M6_ii_integers.lean", bridge_lts, "erdos_143.parts.ii", "WellSeparatedSet A →",
         "WellSeparatedSet A ∧ A ⊆ Set.range ((↑) : ℕ → ℝ) →"),
        ("fcpin/M1_behrend_bound.lean", fcpin, "parts_iii_of_kll_theorem1", "@Erdos143.erdos_143.parts.iii",
         "@Erdos143.erdos_143.variants.behrend_bound"),
        ("fcpin/M2_negated_target.lean", fcpin, "parts_iii_of_kll_theorem1", "    type_of% @Erdos143.erdos_143.parts.iii",
         "    ¬ type_of% @Erdos143.erdos_143.parts.iii"),
    ]
    for fname, base_text, name, old, new in controls:
        ctext = (LEAN / "controls" / fname).read_text(encoding="utf-8")
        base = statement(base_text, name)
        want = base.replace(f"theorem {name}", "theorem control", 1)
        ok = want.count(old) == 1 and statement(ctext, "control") == want.replace(old, new)
        ok = ok and proof(ctext, "control") == proof(base_text, name)
        report(ok, f"control {fname}: one change ({old!r} -> {new!r}), same proof as {name}")
    rfl_controls = [
        ("fcpin/M3_iii_eq_loglog.lean", "iii", "(fun n : ℕ ↦ Real.log n)", "(fun n : ℕ ↦ Real.log (Real.log n))"),
        ("fcpin/M4_i_eq_one.lean", "i", "atTop = 0", "atTop = 1"),
        ("fcpin/M5_ii_eq_unnegated.lean", "ii", "(¬ ∀", "(∀"),
    ]
    for fname, p, old, new in rfl_controls:
        ctext = (LEAN / "controls" / fname).read_text(encoding="utf-8")
        base = statement(fcpin, f"parts_{p}_eq").replace(f"theorem parts_{p}_eq", "theorem control", 1)
        ok = base.count(old) == 1 and statement(ctext, "control") == base.replace(old, new)
        report(ok, f"control {fname}: parts_{p}_eq with one change ({old!r} -> {new!r}), same proof (rfl)")
    for fname, base_text, names in (("dd/P0_sorry_placeholder.lean", bridge, ["erdos_143.parts.iii"]),
                                    ("lts/P0_sorry_placeholder.lean", bridge_lts, ["erdos_143.parts.i", "erdos_143.parts.ii"]),
                                    ("fcpin/P0_sorry_placeholder.lean", fcpin, ["parts_iii_of_kll_theorem1"])):
        ctext = (LEAN / "controls" / fname).read_text(encoding="utf-8")
        ok = True
        for k, name in enumerate(names):
            cname = "control" if k == 0 else f"control{k + 1}"
            ok = ok and statement(ctext, cname) == statement(base_text, name).replace(f"theorem {name}", f"theorem {cname}", 1)
            ok = ok and proof(ctext, cname).strip() == "sorry"
        report(ok, f"placeholder {fname}: unchanged statement(s) of {', '.join(names)}, proved by sorry")

    print()
    print("STATEMENT CHECKS: " + ("PASS" if failures == 0 else f"FAIL ({failures})"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
