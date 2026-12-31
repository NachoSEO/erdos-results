#!/usr/bin/env python3
"""Copy Lean files with comments and string literals blanked out, keeping every line number.

usage: python3 -I strip_lean_comments.py <source folder> <output folder> <file.lean>...

Line comments (`--` to the end of the line), block comments and docstrings (`/- ... -/`, nested, as
Lean nests them) and string literals ("...", with backslash escapes) are replaced by spaces; newlines
are kept, so a hit at file:line in the copy is at the same file:line in the source. The audit greps
the copies, so words such as "partial" or "admit" inside a docstring are not taken for code.
Reads and writes text files only.
"""
import sys
from pathlib import Path


def strip(text: str) -> str:
    out = []
    i, n = 0, len(text)
    depth = 0          # block-comment nesting depth
    in_string = False
    while i < n:
        c = text[i]
        two = text[i:i + 2]
        if depth > 0:
            if two == "/-":
                depth += 1; out.append("  "); i += 2; continue
            if two == "-/":
                depth -= 1; out.append("  "); i += 2; continue
            out.append("\n" if c == "\n" else " "); i += 1; continue
        if in_string:
            if c == "\\" and i + 1 < n:
                out.append("  " if text[i + 1] != "\n" else " \n"); i += 2; continue
            if c == '"':
                in_string = False; out.append(" "); i += 1; continue
            out.append("\n" if c == "\n" else " "); i += 1; continue
        if two == "/-":
            depth = 1; out.append("  "); i += 2; continue
        if two == "--":
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i)); i = j; continue
        if c == '"':
            in_string = True; out.append(" "); i += 1; continue
        out.append(c); i += 1
    if depth or in_string:
        raise SystemExit("unterminated comment or string")
    return "".join(out)


def main() -> int:
    if len(sys.argv) < 4:
        print(__doc__); return 2
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    for rel in sys.argv[3:]:
        text = (src / rel).read_text(encoding="utf-8")
        stripped = strip(text)
        assert stripped.count("\n") == text.count("\n")
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(stripped, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
