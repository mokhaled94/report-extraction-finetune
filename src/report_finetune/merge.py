"""Merge the adapter into the base model, and optionally push it to the Hugging Face Hub."""

import argparse
from pathlib import Path

from peft import PeftConfig, PeftModel

from .modeling import load


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--adapter", type=Path, default=Path("outputs/adapter"))
    ap.add_argument("--out", type=Path, default=Path("outputs/merged"))
    ap.add_argument("--push", metavar="USER/NAME", help="Hub repo. Run `hf auth login` first.")
    args = ap.parse_args()
    # Merge into full-precision weights. Merging into 4-bit weights would lose accuracy.
    base, tokenizer = load(PeftConfig.from_pretrained(args.adapter).base_model_name_or_path)
    merged = PeftModel.from_pretrained(base, args.adapter).merge_and_unload()
    merged.save_pretrained(args.out)
    tokenizer.save_pretrained(args.out)
    print(f"merged model in {args.out}")
    if args.push:
        merged.push_to_hub(args.push, private=True)
        tokenizer.push_to_hub(args.push, private=True)
        print(f"pushed to {args.push} (private)")


if __name__ == "__main__":
    main()
