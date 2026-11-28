# Changelog

## Unreleased

- Repository governance, architecture documentation and issue/PR templates.
- README navigation and badge placement.
- MIT license, Windows/Linux CI matrix and release preparation.

## 0.1.0 — MVP foundation (not yet tagged)

- Offline reference agent, reply schema and synthetic datasets.
- Pytest contracts and optional OpenAI/DeepEval evaluation.
- Configurable thresholds and repetitions.
- Dockerfile and offline GitHub Actions with JUnit artifacts.

Maintainer-reported Docker runs (2026-11-27): Linux, Python 3.11.18, pytest 9.2.0; 8 passed, 6 deselected, 0 failures in 0.86s and 0.54s (volume-mounted run). Both generated `/app/reports/offline.xml`. Host artifact existence and build log not independently verified. DeepEval import recovery reported; exact dependency versions and live semantic results pending.
