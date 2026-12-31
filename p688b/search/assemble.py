"""Join the subtrees written by gen_sub.py into one certificate for n.
usage: assemble.py N SUBDIR OUT.json
Root: branch on 7 with the mirror (one residue a with a <= (n+1-a) mod 7 from each pair), each child a
branch on 11 with all 11 residues, each grandchild the subtree for (a7, a11). Exits 1 if any is missing
or not closed."""
import json, os, sys

n, subdir, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
root_res = [a for a in range(7) if a <= (n + 1 - a) % 7]
children, missing = [], []
for a7 in root_res:
    kids = []
    for a11 in range(11):
        f = os.path.join(subdir, f"sub_{n}_{a7}_{a11}.json")
        node = json.load(open(f))["node"] if os.path.exists(f) else None
        if node is None:
            missing.append((a7, a11))
        kids.append(node)
    children.append({"branch": 11, "residues": list(range(11)), "mirror": False, "children": kids})
if missing:
    print(f"n={n}: missing or open subtrees {missing}")
    sys.exit(1)
tree = {"branch": 7, "residues": root_res, "mirror": True, "children": children}
certs = json.load(open(out)) if os.path.exists(out) else {}
certs[f"{n}_7"] = {"n": n, "q": 7, "tree": tree}
json.dump(certs, open(out, "w"))
print(f"n={n}: assembled {len(root_res)} x 11 subtrees into {out}")
