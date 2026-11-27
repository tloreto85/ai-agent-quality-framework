import os
import pytest

def pytest_addoption(parser):
    parser.addoption("--live", action="store_true", default=False)

def pytest_collection_modifyitems(config, items):
    if not config.getoption("--live"):
        for item in items:
            if "semantic" in item.keywords:
                item.add_marker(pytest.mark.skip(reason="Use --live to enable paid evaluation"))
    elif not os.getenv("OPENAI_API_KEY"):
        raise pytest.UsageError("OPENAI_API_KEY is required for --live")
