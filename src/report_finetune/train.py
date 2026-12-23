"""Fine-tune with LoRA (any device) or QLoRA (GPU), driven by a YAML config."""

import argparse
from pathlib import Path

import torch
import yaml
from datasets import Dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

from .data import build, to_training
from .modeling import load


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("config", type=Path)
    ap.add_argument("--out", type=Path, default=Path("outputs/adapter"))
    ap.add_argument("--wandb", action="store_true", help="log to Weights & Biases")
    args = ap.parse_args()
    cfg = yaml.safe_load(args.config.read_text())

    model, tokenizer = load(cfg["model"], cfg["four_bit"])
    rows = build("train", cfg["examples"], cfg["seed"])
    # Validation comes from training vocabulary. The test split stays untouched until the end.
    held = max(1, len(rows) // 20)
    train, valid = (
        Dataset.from_list([to_training(r) for r in part]) for part in (rows[held:], rows[:held])
    )

    gpu = torch.cuda.is_available()
    bf16 = gpu and torch.cuda.is_bf16_supported()
    trainer = SFTTrainer(
        model=model,
        processing_class=tokenizer,
        train_dataset=train,
        eval_dataset=valid,
        peft_config=LoraConfig(
            r=cfg["lora_rank"],
            lora_alpha=cfg["lora_alpha"],
            lora_dropout=0.05,
            target_modules="all-linear",
            task_type="CAUSAL_LM",
        ),
        args=SFTConfig(
            output_dir=str(args.out / "checkpoints"),
            num_train_epochs=cfg["epochs"],
            per_device_train_batch_size=cfg["batch_size"],
            gradient_accumulation_steps=cfg["gradient_accumulation"],
            gradient_checkpointing=gpu,
            learning_rate=float(cfg["learning_rate"]),
            lr_scheduler_type="cosine",
            max_length=cfg["max_length"],
            bf16=bf16,
            fp16=gpu and not bf16,
            use_cpu=not gpu,
            logging_steps=10,
            eval_strategy="epoch",
            save_strategy="no",
            report_to="wandb" if args.wandb else "none",
            seed=cfg["seed"],
        ),
    )
    trainer.train()
    trainer.save_model(str(args.out))
    tokenizer.save_pretrained(str(args.out))
    print(f"adapter saved to {args.out}")


if __name__ == "__main__":
    main()
