"""Compare the outputs of hdirect.c and h912.c on the same range [1, N].

Usage: python3 compare_prefix.py DIRECT_PREFIX H912_PREFIX
Exit status 0 iff every table and every summary count agrees.
"""
import sys
from pathlib import Path


def summary(prefix: str) -> dict:
    out = {}
    for line in Path(prefix + ".summary").read_text().split("\n"):
        if "=" in line:
            key, value = line.split("=", 1)
            out[key] = value
    return out


def main() -> int:
    direct, fast = sys.argv[1], sys.argv[2]
    ok = True
    for kind in ("first_inc", "first_dec", "first_eq", "first_val", "ckpt"):
        a = Path(f"{direct}.{kind}").read_text().split("\n")
        b = Path(f"{fast}.{kind}").read_text().split("\n")
        if kind == "ckpt":  # h912 also writes its initial point and special points; compare common n
            da = dict(l.split()[:2] for l in a if l.strip())
            db = dict(l.split()[:2] for l in b if l.strip())
            common = sorted(set(da) & set(db), key=int)
            same = all(da[n] == db[n] for n in common)
            print(f"{kind}: {len(common)} common checkpoints, {'same' if same else 'DIFFERENT'}")
        else:
            same = a == b
            print(f"{kind}: {len([l for l in a if l.strip()])} rows, {'same' if same else 'DIFFERENT'}")
        ok &= same
    sa, sb = summary(direct), summary(fast)
    for key in ("up", "down", "zero", "bad_steps", "sum_h_hi", "sum_h_lo", "fp_hn", "fp_h2"):
        same = sa[key] == sb[key]
        print(f"{key}: {sa[key]} {'=' if same else '!='} {sb[key]}")
        ok &= same
    print("PREFIX AGREEMENT" if ok else "DISAGREEMENT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
