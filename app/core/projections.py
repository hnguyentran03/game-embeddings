import pickle
from pathlib import Path

import numpy as np
import pacmap
import pandas as pd
import streamlit as st


@st.cache_data
def load_projections(data_dir: str = "data") -> pd.DataFrame:
    return pd.read_parquet(Path(data_dir) / "artifacts" / "projections.parquet")


def project_query(query: str, field: str, method: str, model,
                  data_dir: str = "data") -> np.ndarray:
    artifacts = Path(data_dir) / "artifacts"
    query_embedding = model.encode([query])
    if method == "pca":
        with open(artifacts / f"pca_{field}.pkl", "rb") as f:
            return pickle.load(f).transform(query_embedding)
    if method == "tsne":
        with open(artifacts / f"tsne_{field}.pkl", "rb") as f:
            return np.asarray(pickle.load(f).transform(query_embedding))
    if method == "pacmap":
        # pacmap 0.9.1 exposes load() in the pacmap.pacmap submodule, not at top level
        reducer = pacmap.pacmap.load(str(artifacts / f"pacmap_{field}"))
        basis = np.load(artifacts / f"embeddings_{field}.npy")
        return reducer.transform(query_embedding, basis=basis)
    raise ValueError(f"Unknown method: {method}")
