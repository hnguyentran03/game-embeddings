from core.model import HUB_MODEL_REPO, LOCAL_MODEL_PATH, resolve_model_path


def test_get_model_encodes_768_dim_vectors(model):
    embeddings = model.encode(["hello world"])
    assert embeddings.shape == (1, 768)


def test_resolve_prefers_env_override(monkeypatch):
    monkeypatch.setenv("MODEL_PATH", "some/other-repo")
    assert resolve_model_path() == "some/other-repo"


def test_resolve_uses_local_dir_when_present(monkeypatch):
    monkeypatch.delenv("MODEL_PATH", raising=False)
    monkeypatch.setattr("os.path.isdir", lambda p: p == LOCAL_MODEL_PATH)
    assert resolve_model_path() == LOCAL_MODEL_PATH


def test_resolve_falls_back_to_hub_when_no_local_dir(monkeypatch):
    monkeypatch.delenv("MODEL_PATH", raising=False)
    monkeypatch.setattr("os.path.isdir", lambda p: False)
    assert resolve_model_path() == HUB_MODEL_REPO
