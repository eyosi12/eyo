from collections import Counter, defaultdict
import csv

REQUIRED = {"item_id", "text", "label", "annotator"}


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
        return list(reader)


def audit_rows(rows, annotator_a, annotator_b):
    grouped = defaultdict(dict)
    duplicate_rows = []
    seen = set()
    for row in rows:
        key = (row["item_id"], row["annotator"])
        if key in seen:
            duplicate_rows.append({"item_id": row["item_id"], "annotator": row["annotator"]})
        seen.add(key)
        grouped[row["item_id"]][row["annotator"]] = row["label"]

    pairs = []
    review_queue = []
    for item_id, labels in sorted(grouped.items()):
        if annotator_a not in labels or annotator_b not in labels:
            review_queue.append({"item_id": item_id, "reason": "missing annotator pair"})
            continue
        a, b = labels[annotator_a], labels[annotator_b]
        pairs.append((a, b))
        if a != b:
            review_queue.append({"item_id": item_id, "reason": "label disagreement", "labels": {annotator_a: a, annotator_b: b}})

    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n if n else 0.0
    labels = {v for pair in pairs for v in pair}
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum((ca[label] / n) * (cb[label] / n) for label in labels) if n else 0.0
    kappa = (observed - expected) / (1 - expected) if n and expected != 1 else (1.0 if n and observed == 1 else 0.0)
    return {
        "paired_items": n,
        "raw_agreement": round(observed, 4),
        "cohens_kappa": round(kappa, 4),
        "duplicate_rows": duplicate_rows,
        "review_queue": review_queue,
        "interpretation": "Agreement statistic only; inspect examples and task guidelines before drawing conclusions.",
    }
