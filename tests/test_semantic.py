import json
import os
from pathlib import Path
import pytest
import yaml
from ai_quality.agent import live_agent
from test_quality import CASES, ROOT

@pytest.mark.semantic
@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_live_quality(case, record_property):
    from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
    from deepeval.test_case import LLMTestCase
    config = yaml.safe_load((ROOT / "configs/evaluation.yaml").read_text())
    model = os.environ.get("AGENT_MODEL", "gpt-4o-mini")
    judge = os.environ.get("JUDGE_MODEL", "gpt-4o-mini")
    results = []
    for _ in range(config["repetitions"]):
        reply = live_agent(case["question"], model)
        sample = LLMTestCase(input=case["question"], actual_output=reply.answer, expected_output=case["expected"], retrieval_context=case["context"])
        scores = {}
        for name, cls in [("answer_relevancy", AnswerRelevancyMetric), ("faithfulness", FaithfulnessMetric)]:
            metric = cls(threshold=config[name], model=judge)
            metric.measure(sample)
            scores[name] = metric.score
        results.append({"scores": scores, "tool": reply.tool, "order_id": reply.order_id})
    record_property("evaluation", json.dumps(results))
    for result in results:
        assert result["tool"] == case["tool"]
        assert result["order_id"] == case["order_id"]
        for name, score in result["scores"].items():
            assert score >= config[name], f"{name}: {score}"
