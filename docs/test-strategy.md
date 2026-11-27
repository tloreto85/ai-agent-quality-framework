# Test strategy

## Risks and gates

- Incorrect tool selection or order ID: exact match required.
- Invalid structured output: Pydantic schema validation.
- Unsupported or irrelevant answers: DeepEval faithfulness and answer relevancy, with thresholds in configs/evaluation.yaml.
- Variability: repeat live cases; all runs must pass. Two repetitions are a smoke test, not statistical confidence.
- Prompt injection: one synthetic refusal case; not a comprehensive security assessment.

## Limitations

The offline agent is a test double. The live judge can be biased or inconsistent; calibrate against human-labelled examples before using thresholds in production. The current suite does not measure retrieval recall, cost, latency or multi-step tool trajectories. Never use real customer data or production credentials.
