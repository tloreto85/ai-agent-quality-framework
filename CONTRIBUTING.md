# Contributing

Use English and focused branches from main. Discuss substantial changes in an issue. Use Conventional Commits and link issues in pull requests.

## Validation

Activate a Python 3.11+ virtual environment, then run:

```bash
pip install -e '.[test]'
pytest -m 'not semantic' --junitxml=reports/offline.xml
```

Add regression tests for behavior changes. Wait for CI before merging. Live tests are optional and may incur charges; document model, thresholds and results. Never commit secrets or real customer data. No open-source license has been selected yet; discuss external contributions with the maintainer.
