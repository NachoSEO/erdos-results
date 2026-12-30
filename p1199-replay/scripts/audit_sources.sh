#!/bin/bash
# Static audit of Leung's erdos-1199 folder BEFORE building: looks for anything that runs code at
# build time or weakens the kernel check. Reads files only. usage: audit_sources.sh <erdos-1199 folder>
# Exit 0 only if no forbidden pattern is found; `sorry` is allowed only in the statement file
# Challenge.lean, and set_option / attribute lines are listed for a human to read.
set -u -o pipefail
cd "$1" || exit 2
GIT="env -i PATH=/usr/bin:/bin HOME=/nonexistent GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null git -c core.hooksPath=/dev/null -c core.fsmonitor=false"
LEAN_FILES=$($GIT ls-files '*.lean' | sort) || exit 2
[ -n "$LEAN_FILES" ] || { echo "no Lean files"; exit 2; }
echo "Lean files: $(echo "$LEAN_FILES" | wc -l | tr -d ' '), lines: $(cat $LEAN_FILES | wc -l | tr -d ' ')"
echo
echo "lakefile.toml (must be declarative: packages, requires, lean_libs only):"
sed 's/^/  | /' lakefile.toml || exit 2
forbidden=0
if ls lakefile.lean >/dev/null 2>&1; then echo "  !! lakefile.lean present (Lean code run by Lake)"; forbidden=1; else echo "  no lakefile.lean"; fi
# a TOML lakefile can still name scripts or extern libraries
/usr/bin/grep -nE '^\s*\[\[?(script|extern_lib|lean_exe|target)' lakefile.toml && { echo "  !! lakefile.toml declares scripts, executables or custom targets"; forbidden=1; }
echo
printf "%-30s %s\n" "pattern" "hits (file:line)"
# check <forbid|report|sorry> <label> <regex>
check() {
  local mode="$1" label="$2" regex="$3" hits
  hits=$(/usr/bin/grep -nHE "$regex" $LEAN_FILES | /usr/bin/grep -vE '^[^:]+:[0-9]+:\s*--' | cut -d: -f1,2 | tr '\n' ' ')
  printf "%-30s %s\n" "$label" "${hits:-none}"
  [ -z "$hits" ] && return 0
  case "$mode" in
    forbid) forbidden=1 ;;
    sorry) echo "$hits" | tr ' ' '\n' | /usr/bin/grep -v '^$' | /usr/bin/grep -qv '^Challenge\.lean:' && forbidden=1 ;;
  esac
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
check sorry  "sorry/admit" '\b(sorry|admit)\b'
check forbid "native_decide/ofReduceBool" '\b(native_decide|ofReduceBool|Lean\.ofReduceBool|reduceBool)\b'
check forbid "skipKernelTC/debug opts" '\b(skipKernelTC|debug\.)'
check report "set_option" '\bset_option\b'
check report "attribute commands" '^\s*attribute\b'
check forbid "meta decls (module system)" '^\s*(public |private )?meta\b'
check forbid "init/csimp/export attrs" '@\[[^]]*\b(init|builtin_init|csimp|export|env_extension)\b'
check forbid "Lean.Elab/Meta/Environment" '\bLean\.(Elab|Meta|Environment|addDecl|Kernel)\b'
echo
echo "set_option lines:"; /usr/bin/grep -nHE '\bset_option\b' $LEAN_FILES | sed 's/^/  /'
echo "attribute lines:";  /usr/bin/grep -nHE '^\s*attribute\b' $LEAN_FILES | sed 's/^/  /'
echo "imports outside this project and Mathlib:"
outside=$(/usr/bin/grep -hE '^\s*(public )?(meta )?import ' $LEAN_FILES | sed -E 's/^\s*(public )?(meta )?import //' | sort -u \
  | /usr/bin/grep -vE '^(Mathlib|Erdos1199|Solution|Challenge)$|^(Mathlib|Erdos1199)\.')
[ -n "$outside" ] && { echo "$outside" | sed 's/^/  !! /'; forbidden=1; }
echo "  (end)"
echo
echo "Non-Lean files (not executed by this replay):"; $GIT ls-files | /usr/bin/grep -vE '\.lean$' | sed 's/^/  /'
echo
if [ $forbidden -eq 0 ]; then echo "AUDIT: PASS (no forbidden pattern; sorry only in Challenge.lean)"; exit 0
else echo "AUDIT: FAIL (forbidden pattern found)"; exit 1; fi
