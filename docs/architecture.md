# Technical architecture

```mermaid
flowchart TD
 A[JSON fixtures] --> B[Pytest]
 B --> C[Offline reference agent]
 B --> D[Optional OpenAI agent]
 D --> E[Synthetic order lookup]
 D --> F[DeepEval judge]
 C --> G[Contract assertions]
 E --> G
 F --> H[Quality gates]
 G --> H
 H --> I[JUnit XML]
```

`src/ai_quality/agent.py` defines the Pydantic reply contract and agents. JSON datasets provide expected tool arguments and fixed reference contexts. YAML config defines thresholds and repetitions. Offline tests require no credentials; live tests check tool metadata, relevancy and faithfulness for each repetition. GitHub Actions uploads offline JUnit artifacts. Docker provides an offline environment.

## Limitations

Synthetic data only. One read-only tool call per response; no RAG or MCP yet. Fixed contexts are not retrieved documents. Faithfulness is not proof of factual accuracy. Two repetitions are not statistically robust. Docker offline execution was reported successful; live evaluation remains unverified. See [test strategy](test-strategy.md).
