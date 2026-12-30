"""Compare graph lists as sets of isomorphism classes (nauty labelg canonical forms).
usage: sameset.py A.(g6|s6) B.(g6|s6)  -> prints sizes and whether the sets of classes are equal"""
import sys, subprocess


def classes(path):
    out = subprocess.run(['labelg', '-qg'], stdin=open(path), capture_output=True, text=True, check=True).stdout
    lines = out.split()
    return lines, set(lines)


def main():
    (la, a), (lb, b) = classes(sys.argv[1]), classes(sys.argv[2])
    print(f"{sys.argv[1]}: {len(la)} graphs, {len(a)} classes;  {sys.argv[2]}: {len(lb)} graphs, {len(b)} classes;  "
          f"only first {len(a - b)}, only second {len(b - a)};  SAME={a == b}")
    sys.exit(0 if a == b else 1)


if __name__ == '__main__':
    main()
