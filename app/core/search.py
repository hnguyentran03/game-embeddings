from pathlib import Path

import chromadb
import pandas as pd
import streamlit as st


@st.cache_resource
def get_collection(data_dir: str = "data"):
    client = chromadb.PersistentClient(path=str(Path(data_dir) / "chroma"))
    return client.get_collection("games")


@st.cache_data
def list_all_games(data_dir: str = "data") -> pd.DataFrame:
    result = get_collection(data_dir).get(include=["documents"])
    return (pd.DataFrame({"Title": result["ids"],
                          "profile": result["documents"]})
            .sort_values("Title").reset_index(drop=True))


def rank_games(query: str, model, n_results: int = 5,
               data_dir: str = "data") -> pd.DataFrame:
    collection = get_collection(data_dir)
    query_embeddings = model.encode([query]).tolist()
    result = collection.query(query_embeddings=query_embeddings,
                              n_results=n_results,
                              include=["distances", "documents"])
    return pd.DataFrame({
        "Title": result["ids"][0],
        "Similarity": [1 - d for d in result["distances"][0]],
        "profile": result["documents"][0],
    }).sort_values("Similarity", ascending=False).reset_index(drop=True)
