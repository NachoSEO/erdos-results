"""Source audit, run outside the sandbox with `python3 -I`: strip comments and string literals from
our Lean files and search for forbidden constructs. Imports must be Mathlib or our own modules.
usage: python3 -I audit_sources.py <lean folder>"""
import os, re, sys

root = sys.argv[1]
files = [os.path.join(root, "ShiftGraph1175.lean")]
for d, _, fs in os.walk(os.path.join(root, "ShiftGraph1175")):
    files += [os.path.join(d, f) for f in sorted(fs) if f.endswith(".lean")]
files.append(os.path.join(root, "checks", "Axioms.lean"))
for f in sorted(os.listdir(os.path.join(root, "checks", "controls"))):
    if f.endswith(".lean") and not f.startswith("P0_"):     # P0 uses `sorry` on purpose
        files.append(os.path.join(root, "checks", "controls", f))

def strip(src):
    out, i, n, depth = [], 0, len(src), 0
    while i < n:
        if depth == 0 and src.startswith("--", i):
            j = src.find("\n", i); i = n if j < 0 else j
        elif src.startswith("/-", i):
            depth += 1; i += 2
        elif depth > 0 and src.startswith("-/", i):
            depth -= 1; i += 2
        elif depth > 0:
            out.append("\n" if src[i] == "\n" else " "); i += 1
        elif src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            out.append('""'); i = j + 1
        else:
            out.append(src[i]); i += 1
    return "".join(out)

PATTERNS = {
    "sorry": r"\bsorry\b", "admit": r"\badmit\b", "axiom": r"\baxiom\b", "native_decide": r"native_decide",
    "opaque": r"\bopaque\b", "implemented_by": r"implemented_by", "extern": r"\bextern\b",
    "unsafe": r"\bunsafe\b", "partial": r"\bpartial\b", "run_cmd/run_tac": r"\brun_(cmd|tac|elab)\b",
    "#eval/#exit/#reduce": r"#(eval|exit|reduce)\b", "initialize": r"\binitialize\b", "IO": r"\bIO\b",
    "macro/elab/syntax/notation": r"\b(macro|macro_rules|elab|elab_rules|syntax|notation|infix|infixl|infixr|prefix|postfix)\b",
    "meta": r"\bmeta\b", "import Lean": r"^\s*import\s+Lean\b", "skipKernelTC": r"skipKernelTC",
    "ofReduceBool/trustCompiler": r"ofReduceBool|trustCompiler", "set_option": r"\bset_option\b",
    "attribute [instance]/local instance": r"\binstance\b",
}
bad = 0
for f in files:
    s = strip(open(f).read())
    rel = os.path.relpath(f, root)
    for name, pat in PATTERNS.items():
        for m in re.finditer(pat, s, re.M):
            line = s.count("\n", 0, m.start()) + 1
            print("FOUND %-28s %s:%d" % (name, rel, line)); bad += 1
    for m in re.finditer(r"^\s*import\s+(\S+)", s, re.M):
        if not (m.group(1).startswith("Mathlib.") or m.group(1) == "ShiftGraph1175" or m.group(1).startswith("ShiftGraph1175.")):
            print("FOUND %-28s %s: %s" % ("non-Mathlib import", rel, m.group(1))); bad += 1
print("audited %d files" % len(files))
print("AUDIT: " + ("PASS (none of %d patterns found; imports are Mathlib or ShiftGraph1175 only)" % len(PATTERNS) if bad == 0 else "FAIL (%d findings)" % bad))
sys.exit(0 if bad == 0 else 1)
