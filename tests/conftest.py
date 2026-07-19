import pytest


@pytest.fixture(scope="session")
def model():
    from core.model import get_model
    return get_model("models/mpnet-game")
