"""Merge the per-chunk outputs of h912.c into the result tables.

Usage: python3 merge.py OUTDIR PREFIX1 [PREFIX2 ...]
Each PREFIX is a run of h912 (files PREFIX.summary, .first_inc, .first_dec, .first_eq,
.first_val, .runs, .ckpt). The attribution ranges [ALO, AHI] of the chunks must be
disjoint and consecutive; this is checked.
"""
import json
import sys
from pathlib import Path


def read_pairs(path: Path) -> dict:
    table = {}
    for line in path.read_text().split("\n"):
        if line.strip():
            key, value = map(int, line.split()[:2])
            table[key] = value
    return table


def read_summary(path: Path) -> dict:
    summary = {}
    for line in path.read_text().split("\n"):
        if line.startswith("open_runs "):
            summary["open_runs"] = line[len("open_runs "):].strip()
        elif "=" in line:
            key, value = line.split("=", 1)
            summary[key.strip()] = value.strip()
    return summary


def merge_first(tables: list) -> dict:
    merged = {}
    for table in tables:
        for key, start in table.items():
            if key not in merged or start < merged[key]:
                merged[key] = start
    return dict(sorted(merged.items()))


def main() -> None:
    outdir = Path(sys.argv[1])
    prefixes = [Path(p) for p in sys.argv[2:]]
    outdir.mkdir(parents=True, exist_ok=True)
    summaries = [read_summary(Path(str(p) + ".summary")) for p in prefixes]
    ranges = sorted((int(s["ALO"]), int(s["AHI"])) for s in summaries)
    for (lo1, hi1), (lo2, hi2) in zip(ranges, ranges[1:]):
        assert lo2 == hi1 + 1, f"attribution ranges not consecutive: {hi1} {lo2}"
    total_lo, total_hi = ranges[0][0], ranges[-1][1]
    for s in summaries:
        assert int(s["bad_steps"]) == 0
        # every run attributed to the chunk must have been closed before HI
        open_inc, open_dec, open_eq = (int(x.split("=")[1]) for x in s["open_runs"].split())
        for start in (open_inc, open_dec, open_eq):
            assert start > int(s["AHI"]), f"open run starting at {start} inside attribution range"

    combined = {
        "range": [total_lo, total_hi],
        "up": sum(int(s["up"]) for s in summaries),
        "down": sum(int(s["down"]) for s in summaries),
        "zero": sum(int(s["zero"]) for s in summaries),
        "sum_h": sum((int(s["sum_h_hi"]) << 64) + int(s["sum_h_lo"]) for s in summaries),
        "fp_hn": "%016x" % (sum(int(s["fp_hn"], 16) for s in summaries) % (1 << 64)),
        "fp_h2": "%016x" % (sum(int(s["fp_h2"], 16) for s in summaries) % (1 << 64)),
        "cpu_seconds": round(sum(float(s["t_total"]) for s in summaries), 1),
    }
    maxima = [tuple(int(x) for x in s["max_h"].replace("first_at=", "").split()) for s in summaries]
    best = max(maxima, key=lambda t: (t[0], -t[1]))
    combined["max_h"] = {"value": best[0], "first_at": best[1]}

    kinds = {"first_inc": "A357389", "first_dec": "A357391", "first_eq": "A357386", "first_val": "A342091"}
    merged = {}
    for kind in kinds:
        merged[kind] = merge_first([read_pairs(Path(str(p) + "." + kind)) for p in prefixes])
        with open(outdir / f"{kind}.txt", "w") as handle:
            for key, start in merged[kind].items():
                handle.write(f"{key} {start}\n")

    # contiguous b-file prefixes (a(n) known for n = 1..K, or 0..K for A342091)
    def contiguous(table: dict, first: int) -> int:
        k = first
        while k in table:
            k += 1
        return k - 1

    combined["A357389_terms"] = {str(k): v for k, v in merged["first_inc"].items()}
    combined["A357391_terms"] = {str(k): v for k, v in merged["first_dec"].items()}
    combined["A357386_contiguous_to"] = contiguous(merged["first_eq"], 1)
    combined["A342091_contiguous_to"] = contiguous(merged["first_val"], 0)

    # record-length runs of equal values (A357387): a run is a record if every earlier run is shorter
    records = []
    best_start = None
    for length in sorted(merged["first_eq"], reverse=True):
        start = merged["first_eq"][length]
        if best_start is None or start < best_start:
            best_start = start
            records.append((start, length))
    records.sort()
    with open(outdir / "A357387_records.txt", "w") as handle:
        for start, length in records:
            handle.write(f"{start} {length}\n")
    combined["A357387_records"] = len(records)

    runs = []
    for p in prefixes:
        for line in Path(str(p) + ".runs").read_text().split("\n"):
            if line.strip():
                runs.append(line)
    runs.sort(key=lambda l: (l.split()[0], int(l.split()[1])))
    with open(outdir / "long_runs.txt", "w") as handle:
        handle.write("\n".join(runs) + "\n")
    combined["long_inc_runs"] = {}
    combined["long_dec_runs"] = {}
    for line in runs:
        kind, start, length = line.split()[:3]
        key = "long_inc_runs" if kind == "inc" else "long_dec_runs"
        combined[key][length] = combined[key].get(length, 0) + 1

    ckpt = {}
    for p in prefixes:
        for line in Path(str(p) + ".ckpt").read_text().split("\n"):
            parts = line.split()
            if len(parts) >= 2:
                n, h = int(parts[0]), int(parts[1])
                if n in ckpt:
                    assert ckpt[n] == h, f"checkpoint disagreement at {n}"
                ckpt[n] = h
    with open(outdir / "checkpoints.txt", "w") as handle:
        for n in sorted(ckpt):
            handle.write(f"{n} {ckpt[n]}\n")
    (outdir / "summary.json").write_text(json.dumps(combined, indent=1, default=str) + "\n")
    print(json.dumps({k: v for k, v in combined.items() if k not in ("A357389_terms", "A357391_terms")}, indent=1, default=str))
    print("A357389", combined["A357389_terms"])
    print("A357391", combined["A357391_terms"])


if __name__ == "__main__":
    main()
