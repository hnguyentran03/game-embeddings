"""Build the ChromaDB index and precomputed projections for the app.

Run once (done automatically during docker build):
    INDEX_SIZE=1000 python scripts/build_index.py
"""
import os
import pickle
import sys
from pathlib import Path

import chromadb
import numpy as np
import openTSNE
import pacmap
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
from core.profiles import load_games

RANDOM_STATE = 42
N_CLUSTERS = 7
FIELDS = {"description": "Game Description", "tags": "tags_text", "profile": "profile"}


def build_index(csv_path="data/steam_games.csv", model_path="models/mpnet-game",
                data_dir="data", index_size=1000):
    data_dir = Path(data_dir)
    artifacts = data_dir / "artifacts"
    artifacts.mkdir(parents=True, exist_ok=True)

    model = SentenceTransformer(model_path)
    games = load_games(csv_path).head(index_size).reset_index(drop=True)
    n = len(games)

    profile_embeddings = np.asarray(
        model.encode(games["profile"].tolist(), show_progress_bar=True))

    client = chromadb.PersistentClient(path=str(data_dir / "chroma"))
    try:
        client.delete_collection("games")
    except Exception:
        pass
    collection = client.create_collection("games", metadata={"hnsw:space": "cosine"})
    batch = 100
    for i in range(0, n, batch):
        chunk = games.iloc[i:i + batch]
        collection.add(
            ids=chunk["Title"].tolist(),
            documents=chunk["profile"].tolist(),
            embeddings=profile_embeddings[i:i + batch].tolist(),
        )

    rows = []
    for key, column in FIELDS.items():
        X = (profile_embeddings if column == "profile"
             else np.asarray(model.encode(games[column].tolist(),
                                          show_progress_bar=True)))
        np.save(artifacts / f"embeddings_{key}.npy", X)

        clusters = KMeans(n_clusters=min(N_CLUSTERS, n),
                          random_state=RANDOM_STATE).fit(X).labels_.astype(str)

        pca = PCA(n_components=3, random_state=RANDOM_STATE)
        pca_coords = pca.fit_transform(X)
        with open(artifacts / f"pca_{key}.pkl", "wb") as f:
            pickle.dump(pca, f)

        tsne = openTSNE.TSNE(n_components=2, random_state=RANDOM_STATE,
                             perplexity=min(30, max(2, (n - 1) // 3)))
        tsne_coords = tsne.fit(X)
        with open(artifacts / f"tsne_{key}.pkl", "wb") as f:
            pickle.dump(tsne_coords, f)

        reducer = pacmap.PaCMAP(n_components=2, random_state=RANDOM_STATE,
                                save_tree=True)
        pacmap_coords = reducer.fit_transform(X)
        # pacmap 0.9.1 exposes save() in the pacmap.pacmap submodule, not at
        # the top level; the (instance, common_prefix) signature is unchanged.
        pacmap.pacmap.save(reducer, str(artifacts / f"pacmap_{key}"))

        for method, coords in [("pca", pca_coords),
                               ("tsne", np.asarray(tsne_coords)),
                               ("pacmap", pacmap_coords)]:
            for j, title in enumerate(games["Title"]):
                rows.append({
                    "field": key, "method": method, "Title": title,
                    "cluster": clusters[j],
                    "x": float(coords[j, 0]), "y": float(coords[j, 1]),
                    "z": float(coords[j, 2]) if coords.shape[1] > 2 else float("nan"),
                })

    pd.DataFrame(rows).to_parquet(artifacts / "projections.parquet", index=False)
    print(f"Indexed {n} games into {data_dir}")


if __name__ == "__main__":
    build_index(
        csv_path=os.environ.get("CSV_PATH", "data/steam_games.csv"),
        model_path=os.environ.get("MODEL_PATH", "models/mpnet-game"),
        data_dir=os.environ.get("DATA_DIR", "data"),
        index_size=int(os.environ.get("INDEX_SIZE", "1000")),
    )
