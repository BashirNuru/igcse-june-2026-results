"""Extract per-subject cumulative grade distributions from Cambridge's IGCSE
June 2026 results statistics PDFs (A*-G and 9-1) and write tidy CSVs.

Usage:
  python src/extract.py <A*-G pdf> <9-1 pdf>
Needs `pdftotext` (poppler-utils) on PATH.
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

from subject_groups import GROUPS, NINE_ONE_EQUIVALENT

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "processed"

SCALES = {
    "A*-G": {"grades": ["A*", "A", "B", "C", "D", "E", "F", "G"],
             "cols": ["Astar", "A", "B", "C", "D", "E", "F", "G"], "prefix": "igcse_june2026"},
    "9-1": {"grades": ["9", "8", "7", "6", "5", "4", "3", "2", "1"],
            "cols": ["9", "8", "7", "6", "5", "4", "3", "2", "1"], "prefix": "igcse_9-1_june2026"},
}


def pdf_text(pdf: Path) -> str:
    return subprocess.run(["pdftotext", "-layout", str(pdf), "-"],
                          check=True, capture_output=True, text=True).stdout


def parse(text: str, n_values: int):
    row = re.compile(r"^(\S.*?)\s{2,}((?:\d+\.\d\s+){%d}\d+\.\d)\s*$" % (n_values - 1))
    rows = []
    for line in text.splitlines():
        m = row.match(line)
        if m:
            rows.append((m.group(1).strip(), [float(x) for x in m.group(2).split()]))
    return rows


def group_of(subject, scale):
    name = subject if scale == "A*-G" else NINE_ONE_EQUIVALENT.get(subject)
    return name, GROUPS.get(name)


def validate(rows, scale):
    problems = []
    k = len(SCALES[scale]["grades"])
    for subject, v in rows:
        cum, ungraded = v[:k], v[k]
        if any(cum[i] > cum[i + 1] for i in range(k - 1)):
            problems.append(f"{scale} {subject}: cumulative % not non-decreasing")
        if abs(cum[-1] + ungraded - 100) > 0.11:
            problems.append(f"{scale} {subject}: lowest grade-or-above + ungraded != 100")
        if group_of(subject, scale)[1] is None:
            problems.append(f"{scale} {subject}: not mapped in subject_groups.py")
    if not rows:
        problems.append(f"{scale}: no rows parsed - is this the right PDF?")
    return problems


def write(rows, scale):
    spec = SCALES[scale]
    k = len(spec["grades"])
    wide = OUT / f"{spec['prefix']}_cumulative.csv"
    with wide.open("w", newline="") as f:
        w = csv.writer(f)
        extra = ["equivalent_A*-G_subject"] if scale == "9-1" else []
        w.writerow(["series", "scale", "subject", *extra, "subject_group",
                    *[f"cum_pct_{c}" for c in spec["cols"]], "pct_ungraded"])
        for subject, v in rows:
            eq, grp = group_of(subject, scale)
            w.writerow(["June 2026", scale, subject, *([eq] if scale == "9-1" else []), grp, *v])
    long = OUT / f"{spec['prefix']}_grade_shares_long.csv"
    with long.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["series", "scale", "subject", "subject_group", "grade", "pct_at_grade", "cum_pct_at_or_above"])
        for subject, v in rows:
            _, grp = group_of(subject, scale)
            prev = 0.0
            for g, c in zip(spec["grades"], v[:k]):
                w.writerow(["June 2026", scale, subject, grp, g, round(c - prev, 1), c])
                prev = c
            w.writerow(["June 2026", scale, subject, grp, "U", v[k], ""])
    return wide, long


def main(pdf_ag, pdf_91):
    OUT.mkdir(parents=True, exist_ok=True)
    for scale, pdf in (("A*-G", pdf_ag), ("9-1", pdf_91)):
        rows = parse(pdf_text(Path(pdf)), len(SCALES[scale]["grades"]) + 1)
        problems = validate(rows, scale)
        if problems:
            sys.exit("Validation failed:\n" + "\n".join(problems))
        wide, long = write(rows, scale)
        print(f"{scale}: {len(rows)} subjects -> {wide.relative_to(ROOT)}, {long.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
