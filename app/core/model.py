import os

import streamlit as st
from sentence_transformers import SentenceTransformer

LOCAL_MODEL_PATH = "models/mpnet-game"
HUB_MODEL_REPO = "hnguyentran03/mpnet-game"


def resolve_model_path() -> str:
    """Where to load the fine-tuned model from.

    ``MODEL_PATH`` wins if set. Otherwise use the baked-in copy when it is
    present (the Docker image) and fall back to the Hugging Face Hub repo
    when it is not (Streamlit Community Cloud, which has no local model).
    """
    override = os.environ.get("MODEL_PATH")
    if override:
        return override
    if os.path.isdir(LOCAL_MODEL_PATH):
        return LOCAL_MODEL_PATH
    return HUB_MODEL_REPO


@st.cache_resource(show_spinner="Loading embedding model...")
def get_model(path: str | None = None) -> SentenceTransformer:
    return SentenceTransformer(path or resolve_model_path())
