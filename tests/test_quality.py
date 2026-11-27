import json
from pathlib import Path
import pytest
from pydantic import ValidationError
from ai_quality.agent import Reply, offline_agent, lookup_order
ROOT = Path(__file__).resolve().parents[1]
CASES = [case for name in ("golden", "adversarial") for case in json.loads((ROOT / "datasets" / f"{name}.json").read_text())]

@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_offline_contract(case):
    reply = offline_agent(case["question"])
    assert case["contains"] in reply.answer.lower()
    assert reply.tool == case["tool"]
    assert reply.order_id == case["order_id"]
    assert Reply.model_validate_json(reply.model_dump_json()) == reply

def test_invalid_schema():
    with pytest.raises(ValidationError):
        Reply(answer="test", tool="delete_order")

def test_unknown_order():
    assert lookup_order("invalid") == "not found"
