#!/bin/bash
# Static audit of Leung's erdos-60 folder BEFORE building: looks for anything that runs code at
# build time or weakens the kernel check. Reads files only. usage: audit_sources.sh <erdos-60 folder>
set -u
cd "$1" || exit 2
LEAN_FILES=$(git ls-files '*.lean' | sort)
echo "Lean files: $(echo "$LEAN_FILES" | wc -l | tr -d ' '), lines: $(cat $LEAN_FILES | wc -l | tr -d ' ')"
echo
echo "lakefile.toml (must be declarative: packages, requires, lean_libs only):"
sed 's/^/  | /' lakefile.toml
ls lakefile.lean >/dev/null 2>&1 && echo "  !! lakefile.lean present (Lean code run by Lake)" || echo "  no lakefile.lean"
echo
printf "%-28s %s\n" "pattern" "hits (file:line)"
check() {
  local label="$1" regex="$2" hits
  hits=$(/usr/bin/grep -nE "$regex" $LEAN_FILES | /usr/bin/grep -vE '^[^:]+:[0-9]+:\s*--' | cut -d: -f1,2 | tr '\n' ' ')
  printf "%-28s %s\n" "$label" "${hits:-none}"
}
check "run_cmd/run_tac/run_elab" '\brun_(cmd|tac|elab|meta)\b'
check "#eval/#exit/other # cmds" '(^|\s)#(eval|exit|reduce|check|print|guard_msgs|synth)\b'
check "initialize" '\b(builtin_)?initialize\b'
check "IO" '\bIO\b'
check "extern/implemented_by" '@\[(extern|implemented_by)|\b(extern|implemented_by)\b'
check "unsafe/partial" '\b(unsafe|partial)\b'
check "macro/elab/syntax decls" '^\s*(local |scoped )?(macro|macro_rules|elab|elab_rules|syntax|declare_syntax_cat)\b'
check "notation decls" '^\s*(local |scoped )?(notation|infix[lr]?|prefix|postfix)\b'
check "import Lean (meta code)" '^\s*(public )?(meta )?import Lean\b'
check "axiom/opaque/constant" '^\s*(private |protected )?(axiom|opaque|constant)\b'
check "sorry/admit" '\b(sorry|admit)\b'
check "native_decide/ofReduceBool" '\b(native_decide|ofReduceBool|Lean\.ofReduceBool|reduceBool)\b'
check "skipKernelTC/debug opts" '\b(skipKernelTC|debug\.)'
check "set_option" '\bset_option\b'
check "attribute commands" '^\s*attribute\b'
echo
echo "set_option lines:"; /usr/bin/grep -nE '\bset_option\b' $LEAN_FILES | sed 's/^/  /'
echo "attribute lines:";  /usr/bin/grep -nE '^\s*attribute\b' $LEAN_FILES | sed 's/^/  /'
echo "imports outside this project and Mathlib:"
/usr/bin/grep -hE '^\s*(public )?(meta )?import ' $LEAN_FILES | sed -E 's/^\s*(public )?(meta )?import //' | sort -u \
  | /usr/bin/grep -vE '^(Mathlib|Erdos60)' | sed 's/^/  /' || true
echo "  (end)"
echo
echo "Non-Lean files (not executed by this replay):"; git ls-files | /usr/bin/grep -vE '\.lean$' | sed 's/^/  /'
