# AI Agent Quality Framework

![CI](https://github.com/tloreto85/ai-agent-quality-framework/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python)
![Pytest](https://img.shields.io/badge/Test_Framework-Pytest-0A9EDC?logo=pytest)
![DeepEval](https://img.shields.io/badge/LLM_Evaluation-DeepEval-8055A5)
![Docker](https://img.shields.io/badge/Docker-enabled-2496ED?logo=docker)
![Version](https://img.shields.io/badge/Version-0.1.0-blue)

A reproducible quality engineering portfolio project for customer support agents, combining deterministic contracts and optional DeepEval semantic evaluation.

## Quick start

Python 3.11+ is required. Create and activate a virtual environment, then:

```bash
pip install -e '.[test]'
pytest -m 'not semantic' --junitxml=reports/offline.xml
```

The offline suite tests a deterministic reference agent, not a real LLM. No API credentials are required.

## Live evaluation (optional, incurs API charges)

```bash
pip install -e '.[test,semantic]'
```

Set `OPENAI_API_KEY` in your environment (PowerShell: `$env:OPENAI_API_KEY = "your-key"`). Never commit credentials. Optional `AGENT_MODEL` and `JUDGE_MODEL` default to `gpt-4o-mini`; select models available to your account. The `.env.example` is a reference, not automatically loaded.

```bash
pytest --live -m semantic --junitxml=reports/live.xml
```

DeepEval evaluates answer relevancy and faithfulness against synthetic reference contexts. Each case runs twice; every score must meet its configured threshold. Tool name and arguments are checked independently. JUnit properties contain per-run scores as JSON. Model calls and judge calls cost money. Live results are not guaranteed to pass.

## Architecture

```mermaid
flowchart TD
  A[Golden and adversarial datasets] --> B[Pytest orchestrator]
  B --> C[Offline reference agent]
  B --> D[Optional live agent]
  D --> E[Synthetic order lookup]
  D --> F[DeepEval metrics]
  C --> G[Contract assertions]
  E --> G
  F --> H[Quality gates]
  G --> H
  H --> I[JUnit reports]
```

## Test strategy

Six synthetic cases cover returns, shipping, known and missing orders, prompt injection and unsupported questions. Offline tests additionally check schema rejection and unknown order lookup. The live agent executes a read-only tool against synthetic records. The reference contexts are fixed test fixtures, not retrieved documents. Faithfulness is a proxy for grounding, not proof of factual correctness or security. Thresholds are illustrative and require calibration against human labels. See [test strategy](docs/test-strategy.md).

## Docker

```bash
docker build -t ai-quality .
docker run --rm ai-quality
```

## CI/CD

GitHub Actions is configured to run offline tests on Ubuntu and Windows on pushes and pull requests, uploading separate JUnit reports. Matrix results must be checked before release. Configure required status checks separately to enforce merge gates. Live evaluation is intentionally opt-in.

## Roadmap

- RAG retrieval integration and retrieval metrics
- Human-labelled judge calibration and larger adversarial datasets
- Cost/latency tracking and model-version regression comparisons
- MCP integration and multi-step agent trajectories

## Status

MVP v0.1.0. Offline and live evaluation paths are separate. No production or employer data is used.

## Project governance

[Architecture](docs/architecture.md) | [Contributing](CONTRIBUTING.md) | [Security](SECURITY.md) | [Changelog](CHANGELOG.md)

Maintainer-reported Docker runs (2026-11-27): Linux, Python 3.11.18, pytest 9.2.0; 8 passed, 6 deselected, 0 failures in 0.86s and 0.54s (volume-mounted run). Both generated `/app/reports/offline.xml`. Host artifact existence and build log not independently verified. DeepEval import recovery reported; exact dependency versions and live semantic results pending.

## License

[MIT](LICENSE).
