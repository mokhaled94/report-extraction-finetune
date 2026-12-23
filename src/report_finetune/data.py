"""Build a synthetic dataset: radiology-style sentences paired with structured findings.

Everything is generated, so there is no patient data. The test split uses findings,
locations and sentence templates that never occur in training, so a good score needs
generalisation and not recall.
"""

import argparse
import json
import random
from pathlib import Path

INSTRUCTION = (
    "Extract every finding from the radiology text as a JSON array. Each item has the keys "
    '"finding", "location", "status" ("present", "absent" or "uncertain") and "size_mm" '
    "(a number or null). Convert cm to mm. Output only JSON."
)

VOCAB = {
    "train": {
        "sized": ["nodule", "mass", "cyst", "lesion", "calcification", "polyp", "hematoma"],
        "plain": ["consolidation", "atelectasis", "edema", "fracture", "stenosis", "thickening"],
        "location": [
            "right upper lobe",
            "left lower lobe",
            "right kidney",
            "left hepatic lobe",
            "pancreatic head",
            "spleen",
            "left frontal lobe",
            "right adrenal gland",
            "thyroid isthmus",
            "L4 vertebral body",
        ],
        "present": [
            "There is a {size} {finding} in the {location}.",
            "A {size} {finding} is seen in the {location}.",
            "The {location} contains a {size} {finding}.",
            "{Location}: {size} {finding}.",
        ],
        "present_plain": [
            "There is {finding} in the {location}.",
            "{Finding} is seen in the {location}.",
            "{Location}: {finding}.",
        ],
        "absent": [
            "No {finding} in the {location}.",
            "There is no evidence of {finding} in the {location}.",
            "The {location} shows no {finding}.",
        ],
        "uncertain": [
            "Possible {finding} in the {location}.",
            "{Finding} in the {location} cannot be excluded.",
            "Questionable {finding} is seen in the {location}.",
        ],
    },
    "test": {
        "sized": ["aneurysm", "abscess", "granuloma", "adenoma"],
        "plain": ["hemorrhage", "fibrosis", "infarct"],
        "location": [
            "right middle lobe",
            "left kidney",
            "pancreatic tail",
            "right parietal lobe",
            "gallbladder fundus",
            "T12 vertebral body",
        ],
        "present": [
            "Within the {location}, a {finding} measuring {size} is identified.",
            "Note is made of a {size} {finding} involving the {location}.",
        ],
        "present_plain": [
            "Findings are consistent with {finding} involving the {location}.",
            "{Finding} is demonstrated within the {location}.",
        ],
        "absent": [
            "The {location} is free of {finding}.",
            "{Finding} is absent in the {location}.",
        ],
        "uncertain": [
            "Appearance is equivocal for {finding} in the {location}.",
            "The {location} may contain {finding}.",
        ],
    },
}


def make_example(rng: random.Random, vocab: dict) -> dict:
    sentences, items = [], []
    for location in rng.sample(vocab["location"], rng.randint(1, 4)):
        status = rng.choices(["present", "absent", "uncertain"], [5, 3, 2])[0]
        sized = status == "present" and rng.random() < 0.7
        finding = rng.choice(vocab["sized"] if sized else vocab["plain"])
        size_mm, size = None, ""
        if sized:
            size_mm = rng.randint(2, 60)
            in_cm = size_mm >= 10 and rng.random() < 0.5
            size = f"{size_mm / 10:g} cm" if in_cm else f"{size_mm} mm"
        kind = "present_plain" if status == "present" and not sized else status
        sentences.append(
            rng.choice(vocab[kind]).format(
                finding=finding,
                Finding=finding.capitalize(),
                location=location,
                Location=location[0].upper() + location[1:],
                size=size,
            )
        )
        items.append(
            {"finding": finding, "location": location, "status": status, "size_mm": size_mm}
        )
    return {"text": " ".join(sentences), "findings": items}


def build(split: str, n: int, seed: int) -> list[dict]:
    """Return n examples with distinct texts."""
    rng, seen, rows = random.Random(f"{split}-{seed}"), set(), []
    while len(rows) < n:
        row = make_example(rng, VOCAB[split])
        if row["text"] not in seen:
            seen.add(row["text"])
            rows.append(row)
    return rows


def prompt(text: str) -> list[dict]:
    return [{"role": "user", "content": f"{INSTRUCTION}\n\nText: {text}"}]


def to_training(row: dict) -> dict:
    """Prompt/completion form: the trainer computes loss on the completion only."""
    answer = json.dumps(row["findings"], separators=(", ", ": "))
    return {
        "prompt": prompt(row["text"]),
        "completion": [{"role": "assistant", "content": answer}],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=Path("data"))
    ap.add_argument("--train", type=int, default=2000)
    ap.add_argument("--test", type=int, default=200)
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for split, n in (("train", args.train), ("test", args.test)):
        path = args.out / f"{split}.jsonl"
        rows = build(split, n, args.seed)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), "utf-8")
        print(f"{n} rows in {path}")


if __name__ == "__main__":
    main()
