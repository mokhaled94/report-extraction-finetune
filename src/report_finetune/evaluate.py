"""Compare the base model with the fine-tuned adapter.

The main score uses the test split, whose vocabulary and templates never occur in training.
A second score uses new texts built from training vocabulary. The gap between the two shows
how much the model memorised.
"""

import argparse
import json
from pathlib import Path

import torch
import yaml
from peft import PeftModel

from .data import build, prompt
from .metrics import score
from .modeling import load


@torch.inference_mode()
def generate(model, tokenizer, texts: list[str], batch_size: int = 16) -> list[str]:
    tokenizer.padding_side = "left"
    model.eval()
    outputs = []
    for i in range(0, len(texts), batch_size):
        batch = tokenizer.apply_chat_template(
            [prompt(t) for t in texts[i : i + batch_size]],
            add_generation_prompt=True,
            padding=True,
            return_tensors="pt",
            return_dict=True,
        ).to(model.device)
        ids = model.generate(
            **batch, max_new_tokens=256, do_sample=False, pad_token_id=tokenizer.pad_token_id
        )
        new = ids[:, batch["input_ids"].shape[1] :]
        outputs += tokenizer.batch_decode(new, skip_special_tokens=True)
    return outputs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("config", type=Path)
    ap.add_argument("--adapter", type=Path, default=Path("outputs/adapter"))
    ap.add_argument("--examples", type=int, default=200)
    ap.add_argument("--out", type=Path, default=Path("results"))
    ap.add_argument("--skip-base", action="store_true", help="keep the base scores on file")
    args = ap.parse_args()
    cfg = yaml.safe_load(args.config.read_text())
    metrics_file = args.out / "metrics.json"

    rows = build("test", args.examples, cfg["seed"])
    texts, references = [r["text"] for r in rows], [r["findings"] for r in rows]
    trained_on = {r["text"] for r in build("train", cfg["examples"], cfg["seed"])}
    seen = [
        r for r in build("train", args.examples, cfg["seed"] + 1) if r["text"] not in trained_on
    ]

    model, tokenizer = load(cfg["model"], cfg["four_bit"])
    if args.skip_base:
        base, base_score = None, json.loads(metrics_file.read_text())["base"]
    else:
        base = generate(model, tokenizer, texts)
        base_score = score(base, references)
    model = PeftModel.from_pretrained(model, args.adapter)
    tuned = generate(model, tokenizer, texts)
    tuned_seen = generate(model, tokenizer, [r["text"] for r in seen])

    report = {
        "model": cfg["model"],
        "train_examples": cfg["examples"],
        "test_examples": len(rows),
        "base": base_score,
        "fine_tuned": score(tuned, references),
        "fine_tuned_seen_vocabulary": {
            "examples": len(seen),
            **score(tuned_seen, [r["findings"] for r in seen]),
        },
    }
    print(json.dumps(report, indent=2))
    args.out.mkdir(parents=True, exist_ok=True)
    metrics_file.write_text(json.dumps(report, indent=2) + "\n")
    if base is None:
        return

    # The first examples, not picked ones, so the page shows typical behaviour.
    lines = ["# Side by side", "", "The first 10 test examples, unselected.", ""]
    for i in range(min(10, len(rows))):
        expected = json.dumps(references[i])
        lines += [f"## Example {i + 1}", "", f"> {texts[i]}", ""]
        for name, output in (("Expected", expected), ("Base", base[i]), ("Tuned", tuned[i])):
            lines += [f"**{name}**", "", "````text", output.strip()[:600], "````", ""]
    (args.out / "side_by_side.md").write_text("\n".join(lines), "utf-8")


if __name__ == "__main__":
    main()
