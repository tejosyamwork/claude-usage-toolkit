"""Compare paired token usage measurements without sending data anywhere."""
import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED = {"task", "variant", "run", "input_tokens", "output_tokens", "passed"}


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
        rows, keys = [], set()
        for line, row in enumerate(reader, 2):
            if any(row.get(k) is None for k in REQUIRED):
                raise ValueError(f"Line {line}: missing field")
            task, variant, run = (row[k].strip() for k in ("task", "variant", "run"))
            if not task or not variant or not run:
                raise ValueError(f"Line {line}: task, variant and run are required")
            key = (task, variant, run)
            if key in keys:
                raise ValueError(f"Line {line}: duplicate task, variant and run")
            keys.add(key)
            try:
                inp, out = int(row["input_tokens"]), int(row["output_tokens"])
            except (ValueError, TypeError):
                raise ValueError(f"Line {line}: tokens must be whole numbers") from None
            if min(inp, out) < 0 or row["passed"].strip().lower() not in {"true", "false"}:
                raise ValueError(f"Line {line}: tokens must be nonnegative and passed must be true or false")
            rows.append((task, variant, run, inp + out, row["passed"].strip().lower() == "true"))
    if not rows:
        raise ValueError("No measurements found")
    return rows


def compare(rows, baseline="baseline"):
    groups = defaultdict(dict)
    for task, variant, run, total, passed in rows:
        groups[variant][(task, run)] = (total, passed)
    if baseline not in groups:
        raise ValueError(f"Baseline variant '{baseline}' not found")
    base = groups[baseline]
    results = []
    for variant in sorted(groups):
        if variant == baseline:
            continue
        current = groups[variant]
        pairs = sorted(base.keys() & current.keys())
        if not pairs:
            results.append((variant, 0, None, 0, 0, len(base), len(current)))
            continue
        b = sum(base[k][0] for k in pairs)
        v = sum(current[k][0] for k in pairs)
        change = (v - b) / b * 100 if b else None
        results.append((variant, len(pairs), change, sum(base[k][1] for k in pairs),
                        sum(current[k][1] for k in pairs), len(base)-len(pairs), len(current)-len(pairs)))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="CSV of measured usage")
    parser.add_argument("--baseline", default="baseline")
    args = parser.parse_args()
    try:
        results = compare(load(args.file), args.baseline)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    if not results:
        print("No comparison variants found.")
        return 0
    print("Variant | Pairs | Token change | Passed baseline -> variant | Unmatched baseline / variant")
    for name, count, change, bp, vp, ub, uv in results:
        value = f"{change:+.1f}%" if change is not None else "n/a"
        print(f"{name} | {count} | {value} | {bp}/{count} -> {vp}/{count} | {ub} / {uv}")
    print("Token change compares paired total input + output tokens, not subscription usage or cost.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
