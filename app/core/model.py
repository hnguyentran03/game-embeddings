import os

import streamlit as st
from sentence_transformers import SentenceTransformer

DEFAULT_MODEL_PATH = os.environ.get("MODEL_PATH", "models/mpnet-game")


@st.cache_resource(show_spinner="Loading embedding model...")
def get_model(path: str = DEFAULT_MODEL_PATH) -> SentenceTransformer:
    return SentenceTransformer(path)
