import pytest


@pytest.fixture(scope="session")
def model():
    from core.model import get_model
    return get_model("models/mpnet-game")


@pytest.fixture(scope="session")
def tiny_index(tmp_path_factory):
    from scripts.build_index import build_index
    data_dir = tmp_path_factory.mktemp("index")
    build_index(
        csv_path="data/steam_games.csv",
        model_path="models/mpnet-game",
        data_dir=str(data_dir),
        index_size=20,
    )
    return str(data_dir)
