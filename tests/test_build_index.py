from pathlib import Path

import chromadb
import pandas as pd


def test_build_index_populates_chroma(tiny_index):
    client = chromadb.PersistentClient(path=str(Path(tiny_index) / "chroma"))
    collection = client.get_collection("games")
    assert collection.count() == 20


def test_build_index_writes_projections(tiny_index):
    artifacts = Path(tiny_index) / "artifacts"
    df = pd.read_parquet(artifacts / "projections.parquet")
    # 20 games x 3 fields x 3 methods
    assert len(df) == 180
    assert set(df["field"]) == {"description", "tags", "profile"}
    assert set(df["method"]) == {"pca", "tsne", "pacmap"}
    assert df[df["method"] == "pca"]["z"].notna().all()
    for field in ["description", "tags", "profile"]:
        assert (artifacts / f"embeddings_{field}.npy").exists()
        assert (artifacts / f"pca_{field}.pkl").exists()
        assert (artifacts / f"tsne_{field}.pkl").exists()
