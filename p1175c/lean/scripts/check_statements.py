"""Statement check, run outside the sandbox with `python3 -I`: our copies of FC's definition and
statement are byte-identical to google-deepmind/formal-conjectures at the pinned commit, read from
the git object store of a local clone (not from its working tree).
usage: python3 -I check_statements.py <lean folder> <formal-conjectures clone> <commit>"""
import os, subprocess, sys

lean, repo, rev = sys.argv[1], sys.argv[2], sys.argv[3]
env = {"PATH": "/usr/bin:/bin", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null", "HOME": "/nonexistent"}
def git(*args):
    return subprocess.run(["/usr/bin/git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
                           "-C", repo, *args], env=env, check=True, capture_output=True, text=True).stdout
ok = True
def report(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name)
    ok = ok and cond

full = git("rev-parse", rev + "^{commit}").strip()
report("pinned commit %s exists in the clone" % full, full.startswith(rev))

vertex = git("show", full + ":FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean").splitlines()
p1175 = git("show", full + ":FormalConjectures/ErdosProblems/1175.lean").splitlines()
ours_cc = open(os.path.join(lean, "Sierpinski1175/FC/ChromaticCardinal.lean")).read().splitlines()
ours_st = open(os.path.join(lean, "Sierpinski1175/FC/Erdos1175.lean")).read().splitlines()

# chromaticCardinal: docstring + definition, the block starting at the docstring
i = next(k for k, l in enumerate(vertex) if l.startswith("/-- The chromatic cardinal is the minimal"))
block = vertex[i:i + 5]
report("FC block is the chromaticCardinal definition", block[3].startswith("noncomputable def chromaticCardinal.{u}"))
j = next(k for k, l in enumerate(ours_cc) if l.startswith("/-- The chromatic cardinal is the minimal"))
report("chromaticCardinal (docstring, signature, body) byte-identical to FC %s, Vertex.lean lines %d-%d"
       % (rev, i + 1, i + 5), ours_cc[j:j + 5] == block)
report("ChromaticCardinal.lean licence header = FC Vertex.lean header (14 lines)", ours_cc[:14] == vertex[:14])

# erdos_1175: the statement body, between `theorem erdos_1175 :` and `:= by`
a = p1175.index("theorem erdos_1175 :")
b = next(k for k in range(a, len(p1175)) if p1175[k].endswith(" := by"))
fc_body = p1175[a + 1:b] + [p1175[b][: -len(" := by")]]
c = ours_st.index("def erdos_1175_statement : Prop :=")
our_body = ours_st[c + 1:c + 1 + len(fc_body)]
report("erdos_1175_statement body byte-identical to FC %s, 1175.lean lines %d-%d (FC's trailing ' := by' dropped)"
       % (rev, a + 2, b + 1), our_body == fc_body)
report("Erdos1175.lean licence header = FC 1175.lean header (14 lines)", ours_st[:14] == p1175[:14])
print("STATEMENTS: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
