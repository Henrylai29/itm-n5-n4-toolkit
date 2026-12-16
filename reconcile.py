"""Compare two local CSV exports of Japanese vocabulary practice attempts."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

FIELDS = ["attempt", "learner", "level", "pair", "submitted", "correct", "total"]


def read(path):
    rows = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("Expected columns " + ",".join(FIELDS))
        for n, r in enumerate(reader, 2):
            try:
                if None in r or not all(v and v.strip() for v in r.values()):
                    raise ValueError
                if r["level"] not in ("N5", "N4"):
                    raise ValueError
                timestamp = datetime.fromisoformat(r["submitted"])
                if timestamp.tzinfo is None:
                    raise ValueError
                score, total = int(r["correct"]), int(r["total"])
                if not 0 <= score <= total or total < 1:
                    raise ValueError
            except (TypeError, ValueError):
                raise ValueError(f"Invalid attempt on line {n}") from None
            rows.append((r["attempt"], r["learner"], r["level"], r["pair"],
                         score, total, timestamp))
    return rows


def compare(old, new):
    """Only count a match when unique in both directions. Never modify a record."""
    index = defaultdict(list)
    for j, row in enumerate(new):
        index[row[1:4]].append(j)
    old_ids, new_ids = (Counter(row[0] for row in group) for group in (old, new))
    edges = [[j for j in index[r[1:4]] if abs((new[j][-1]-r[-1]).total_seconds()) <= 120]
             for r in old]
    uses = Counter(j for group in edges for j in group)
    report = Counter()
    for i, group in enumerate(edges):
        if old_ids[old[i][0]] > 1:
            status = "duplicate_source_id"
        elif not group:
            status = "no_candidate"
        elif len(group) > 1 or uses[group[0]] > 1 or new_ids[new[group[0]][0]] > 1:
            status = "ambiguous"
        elif old[i][4:6] != new[group[0]][4:6]:
            status = "score_differs"
        else:
            status = "matched"
        report[status] += 1
    return dict(source_rows=len(old), target_rows=len(new),
                target_without_candidate=len(new)-len(uses), source_status=dict(report))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(read(args.source), read(args.target)), indent=2))
