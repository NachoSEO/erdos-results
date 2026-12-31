#!/bin/bash
# Static audit of third-party Lean sources BEFORE building: looks for anything that runs code at build
# time or weakens the kernel check. Reads files only.
# usage: audit_sources.sh <folder> <new folder for comment-free copies> <allowed-imports regex> <lakefile: toml|none> <file.lean>...
#   The files are paths relative to <folder>. Comments, docstrings and string literals are blanked out
#   first (strip_lean_comments.py, line numbers kept), so the patterns only match code.
#   Every import must match the regex (anchored).
#   With "toml", <folder>/lakefile.toml must exist and be declarative, and lakefile.lean must not exist.
# Exit 0 only if no forbidden pattern is found (no `sorry` is allowed anywhere); set_option and
# attribute lines are listed for a human to read.
set -u -o pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
DIR="$(cd "$1" && pwd)" || exit 2; CODE="$2"; ALLOWED="$3"; LAKEFILE="$4"; shift 4
case "$CODE" in /*) ;; *) echo "folder for comment-free copies must be an absolute path"; exit 2;; esac
[ ! -e "$CODE" ] || { echo "folder for comment-free copies must not exist: $CODE"; exit 2; }
cd "$DIR" || exit 2
LEAN_FILES="$*"
[ -n "$LEAN_FILES" ] || { echo "no Lean files"; exit 2; }
for f in $LEAN_FILES; do [ -f "$f" ] && [ ! -L "$f" ] || { echo "missing or symlinked file: $f"; exit 2; }; done
echo "Lean files: $(echo $LEAN_FILES | wc -w | tr -d ' '), lines: $(cat $LEAN_FILES | wc -l | tr -d ' ')"
python3 -I "$HERE/strip_lean_comments.py" "$DIR" "$CODE" $LEAN_FILES || { echo "AUDIT: FAIL (could not strip comments)"; exit 1; }
forbidden=0
echo
if [ "$LAKEFILE" = toml ]; then
  echo "lakefile.toml (must be declarative: packages, requires, lean_libs only):"
  sed 's/^/  | /' lakefile.toml || exit 2
  if ls lakefile.lean >/dev/null 2>&1; then echo "  !! lakefile.lean present (Lean code run by Lake)"; forbidden=1; else echo "  no lakefile.lean"; fi
  # a TOML lakefile can still name scripts or extern libraries
  /usr/bin/grep -nE '^\s*\[\[?(script|extern_lib|lean_exe|target|input_file|input_dir)' lakefile.toml \
    && { echo "  !! lakefile.toml declares scripts, executables or custom targets"; forbidden=1; }
  /usr/bin/grep -nE '^\s*(moreLeanArgs|moreServerArgs|moreLinkArgs|weakLeanArgs|precompileModules|plugins|dynlibs)\b' lakefile.toml \
    && { echo "  !! lakefile.toml passes extra arguments, plugins or precompiled modules"; forbidden=1; }
else
  echo "no lakefile audited (the files are compiled inside another, upstream project)"
fi
echo
printf "%-30s %s\n" "pattern" "hits (file:line)"
# check <forbid|report> <label> <regex>
check() {
  local mode="$1" label="$2" regex="$3" hits
  hits=$(cd "$CODE" && /usr/bin/grep -nHE "$regex" $LEAN_FILES | cut -d: -f1,2 | tr '\n' ' ')
  printf "%-30s %s\n" "$label" "${hits:-none}"
  [ -z "$hits" ] && return 0
  [ "$mode" = forbid ] && forbidden=1
  return 0
}
check forbid "run_cmd/run_tac/run_elab" '\brun_(cmd|tac|elab|meta)\b'
check forbid "#eval/#exit/other # cmds" '(^|\s)#(eval|exit|reduce|check|print|guard_msgs|synth)\b'
check forbid "initialize" '\b(builtin_)?initialize\b'
check forbid "IO" '\bIO\b'
check forbid "extern/implemented_by" '@\[(extern|implemented_by)|\b(extern|implemented_by)\b'
check forbid "unsafe/partial" '\b(unsafe|partial)\b'
check forbid "macro/elab/syntax decls" '^\s*(local |scoped )?(macro|macro_rules|elab|elab_rules|syntax|declare_syntax_cat)\b'
check forbid "notation decls" '^\s*(local |scoped )?(notation|infix[lr]?|prefix|postfix)\b'
check forbid "import Lean (meta code)" '^\s*(public )?(meta )?import Lean\b'
check forbid "axiom/opaque/constant" '^\s*(private |protected )?(axiom|opaque|constant)\b'
check forbid "sorry/admit" '\b(sorry|admit)\b'
check forbid "native_decide/ofReduceBool" '\b(native_decide|ofReduceBool|Lean\.ofReduceBool|reduceBool)\b'
check forbid "skipKernelTC/debug opts" '\b(skipKernelTC|debug\.)'
check report "set_option" '\bset_option\b'
check report "attribute commands" '^\s*attribute\b'
check report "instance decls" '^\s*(@\[[^]]*\]\s*)?(private |protected |scoped |local )?(noncomputable )?instance\b'
check forbid "meta decls (module system)" '^\s*(public |private )?meta\b'
check forbid "init/csimp/export attrs" '@\[[^]]*\b(init|builtin_init|csimp|export|env_extension)\b'
check forbid "Lean.Elab/Meta/Environment" '\bLean\.(Elab|Meta|Environment|addDecl|Kernel)\b'
echo
echo "set_option lines (distinct, with counts):"
(cd "$CODE" && /usr/bin/grep -hE '\bset_option\b' $LEAN_FILES) | sed -E 's/^[[:space:]]+//; s/[[:space:]]+in[[:space:]]*$//' | sort | uniq -c | sed 's/^/  /'
echo "attribute lines:"; (cd "$CODE" && /usr/bin/grep -nHE '^\s*attribute\b' $LEAN_FILES) | sed 's/^/  /'
echo "instance lines:"; (cd "$DIR" && /usr/bin/grep -nHE '^\s*(@\[[^]]*\]\s*)?(private |protected |scoped |local )?(noncomputable )?instance\b' $LEAN_FILES) | cut -c1-160 | sed 's/^/  /'
echo "imports (each must match ^($ALLOWED)\$):"
imports=$(cd "$CODE" && /usr/bin/grep -hE '^[[:space:]]*(public )?(meta )?import ' $LEAN_FILES | sed -E 's/^[[:space:]]*(public )?(meta )?import //; s/[[:space:]]+$//' | sort -u)
echo "$imports" | sed 's/^/  /'
outside=$(echo "$imports" | /usr/bin/grep -vE "^($ALLOWED)\$")
[ -n "$outside" ] && { echo "$outside" | sed 's/^/  !! not allowed: /'; forbidden=1; }
echo "  (end)"
echo
if [ $forbidden -eq 0 ]; then echo "AUDIT: PASS (no forbidden pattern, no sorry, imports as allowed)"; exit 0
else echo "AUDIT: FAIL (forbidden pattern found)"; exit 1; fi
