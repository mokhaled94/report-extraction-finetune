"""Score extracted JSON by its fields.

BLEU and ROUGE reward similar-looking text, so they barely notice "present" becoming
"absent". Here a finding counts only when all four of its fields are right.
"""

import json
import re

KEYS = ("finding", "location", "status", "size_mm")


def parse(output: str) -> list[tuple] | None:
    """Return findings as tuples, or None when the output is not the requested JSON."""
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", output.strip())
    try:
        items = json.loads(text)
        if not isinstance(items, list):
            return None
        return [normalise(item) for item in items]
    except (json.JSONDecodeError, KeyError, TypeError, AttributeError):
        return None


def normalise(item: dict) -> tuple:
    size = item["size_mm"]
    return (
        *(str(item[k]).strip().lower() for k in KEYS[:3]),
        None if size is None else round(float(size), 1) if is_number(size) else str(size),
    )


def is_number(value) -> bool:
    return isinstance(value, int | float) and not isinstance(value, bool)


def field_accuracy(outputs: list[str], references: list[list[dict]]) -> dict[str, float]:
    """Accuracy of each field alone, pairing findings by position. Missing ones count as wrong."""
    correct, total = dict.fromkeys(KEYS, 0), 0
    for output, reference in zip(outputs, references, strict=True):
        got = parse(output) or []
        total += len(reference)
        for item, want in zip(got, map(normalise, reference), strict=False):
            for i, key in enumerate(KEYS):
                correct[key] += item[i] == want[i]
    return {key: round(n / total, 3) for key, n in correct.items()}


def score(outputs: list[str], references: list[list[dict]]) -> dict:
    valid = exact = matched = predicted = expected = 0
    for output, reference in zip(outputs, references, strict=True):
        want = [normalise(r) for r in reference]
        expected += len(want)
        got = parse(output)
        if got is None:
            continue
        valid += 1
        predicted += len(got)
        remaining = list(want)
        for item in got:
            if item in remaining:
                remaining.remove(item)
                matched += 1
        exact += sorted(got, key=repr) == sorted(want, key=repr)
    n = len(outputs)
    precision = matched / predicted if predicted else 0.0
    recall = matched / expected if expected else 0.0
    f1 = 2 * precision * recall / (precision + recall) if matched else 0.0
    return {
        "valid_json": round(valid / n, 3),
        "exact_match": round(exact / n, 3),
        "finding_precision": round(precision, 3),
        "finding_recall": round(recall, 3),
        "finding_f1": round(f1, 3),
        "field_accuracy": field_accuracy(outputs, references),
    }
