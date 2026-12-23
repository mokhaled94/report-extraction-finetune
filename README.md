# Report Extraction Fine-Tuning

[![CI](https://github.com/mokhaled94/report-extraction-finetune/actions/workflows/ci.yml/badge.svg)](https://github.com/mokhaled94/report-extraction-finetune/actions/workflows/ci.yml)

Fine-tunes a small open LLM with LoRA to turn radiology text into structured JSON, then measures what it learned and what it only memorised. It covers the full path: dataset, training, evaluation, merging and serving.

```mermaid
flowchart LR
    D[Synthetic dataset] --> T[LoRA or QLoRA training]
    T --> A[Adapter]
    A --> E[Evaluate on seen and unseen vocabulary]
    A --> M[Merged model]
    M --> S[vLLM endpoint]
```

## Results

SmolLM2-135M-Instruct, 1,200 training examples, one epoch, 38 minutes on a 2-core CPU.

| Model and test set | Valid JSON | Exact match | Finding F1 |
|---|---|---|---|
| Base, unseen vocabulary | 0% | 0% | 0.000 |
| Tuned, unseen vocabulary | 100% | 8.5% | **0.188** |
| Tuned, seen vocabulary, new texts | 100% | 95.4% | **0.980** |

**The model learned the format but not the general task.** On unseen vocabulary, most fields hold up and one collapses:

| Field | Seen | Unseen |
|---|---|---|
| Finding name | 0.990 | **0.255** |
| Location | 0.998 | 0.878 |
| Status | 0.996 | 0.786 |
| Size in mm | 0.984 | 0.912 |

Training used only 13 finding names, so the model tends to produce a familiar-looking word instead of copying the new one. In the first test example, "aneurysm" becomes "atelectomy". An evaluation on seen vocabulary alone would have reported 98% and hidden this.

The next step is variety, not more epochs: hundreds of finding names, more sentence templates and a larger base model. Raw outputs for 10 unselected examples are in [side_by_side.md](results/side_by_side.md), and all scores are in [metrics.json](results/metrics.json).

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

python -m report_finetune.train configs/cpu.yaml
python -m report_finetune.evaluate configs/cpu.yaml
python -m report_finetune.merge
```

Training needs about 5 GB of free memory. To read the dataset, run `python -m report_finetune.data`.

### Larger model on a GPU

[`configs/qlora.yaml`](configs/qlora.yaml) trains Qwen2.5-7B-Instruct in 4-bit on one NVIDIA GPU:

```bash
pip install -e ".[gpu,tracking]"
python -m report_finetune.train configs/qlora.yaml --out outputs/qwen --wandb
python -m report_finetune.evaluate configs/qlora.yaml --adapter outputs/qwen --out results/qwen
```

This configuration has not been run yet, so no results are claimed for it.

### Serve

```bash
pip install vllm
vllm serve outputs/merged --served-model-name report-extractor
```

This gives an OpenAI-compatible API. To publish the model, run `python -m report_finetune.merge --push USER/NAME`, which creates a private Hugging Face repository.

## Design notes

- **The data is synthetic**, so there is no patient information and every label is correct by construction.
- **Test vocabulary and templates never occur in training.** A test in the suite enforces it.
- **Scoring compares fields, not text.** BLEU and ROUGE barely notice "present" becoming "absent". Here a finding counts only if all four fields are right.
- **Loss covers the answer only**, so the model is not trained to repeat the prompt.
- **Merging uses full-precision weights**, because merging into 4-bit weights loses accuracy.

## Limits

Synthetic sentences are much simpler than real reports. These scores say nothing about clinical performance, and the model is not for clinical use.

MIT licensed. Base models keep their own licences.
