import json

import pytest

from report_finetune.data import VOCAB, build, to_training
from report_finetune.metrics import parse, score


def test_dataset_is_reproducible_and_unique():
    a = build("train", 300, 7)
    assert a == build("train", 300, 7) != build("train", 300, 8)
    assert len({r["text"] for r in a}) == 300


def test_splits_share_no_vocabulary_or_templates():
    for key in VOCAB["train"]:
        assert not set(VOCAB["train"][key]) & set(VOCAB["test"][key])


@pytest.mark.parametrize("split", ["train", "test"])
def test_every_label_is_supported_by_the_text(split):
    for row in build(split, 200, 1):
        for item in row["findings"]:
            assert item["finding"] in row["text"].lower()
            assert item["location"].lower() in row["text"].lower()
            if (mm := item["size_mm"]) is not None:
                assert f"{mm} mm" in row["text"] or f"{mm / 10:g} cm" in row["text"]


def test_training_target_round_trips():
    row = build("train", 1, 3)[0]
    target = to_training(row)["completion"][0]["content"]
    assert json.loads(target) == row["findings"]


REF = [
    {"finding": "cyst", "location": "spleen", "status": "present", "size_mm": 12},
    {"finding": "edema", "location": "left lung", "status": "absent", "size_mm": None},
]


def test_perfect_output_in_any_order():
    result = score([json.dumps(REF[::-1])], [REF])
    assert result["exact_match"] == result["finding_f1"] == 1.0


def test_one_wrong_field_makes_the_finding_wrong():
    wrong = [REF[0], {**REF[1], "status": "present"}]
    result = score([json.dumps(wrong)], [REF])
    assert (result["exact_match"], result["finding_f1"]) == (0.0, 0.5)


def test_field_accuracy_isolates_the_wrong_field():
    wrong = [REF[0], {**REF[1], "status": "present"}]
    fields = score([json.dumps(wrong)], [REF])["field_accuracy"]
    assert fields == {"finding": 1.0, "location": 1.0, "status": 0.5, "size_mm": 1.0}


@pytest.mark.parametrize("bad", ["", "none", "{}", '[{"finding": "cyst"}]', "[1]", "[null]"])
def test_malformed_output_scores_zero(bad):
    assert parse(bad) is None
    assert score([bad], [REF])["finding_f1"] == 0.0


def test_code_fences_are_tolerated():
    assert len(parse(f"```json\n{json.dumps(REF)}\n```")) == 2
