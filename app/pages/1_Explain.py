import streamlit as st
import streamlit.components.v1 as components

from core.explain import explain_profile, explain_query
from core.model import get_model
from core.search import rank_games

st.set_page_config(page_title="Explain a Match", page_icon="🔍", layout="wide")
st.title("🔍 Explain a Match")
st.caption("LIME shows which words drove the similarity between your query "
           "and a game.")

try:
    model = get_model()
except Exception:
    st.error("Model not found at `models/mpnet-game`. Rebuild the Docker image "
             "with the fine-tuned model included.")
    st.stop()

query = st.text_input("Query", value=st.session_state.get("last_query", ""))
if not query.strip():
    st.info("Type a query, then pick one of its matches to explain.")
    st.stop()

try:
    results = rank_games(query, model, n_results=5)
except Exception:
    st.error("Search index not found. Rebuild the Docker image to regenerate "
             "`data/chroma` (or run `python scripts/build_index.py` locally).")
    st.stop()
title = st.selectbox("Game to explain", results["Title"])

direction = st.radio("What to explain", [
    "Which words of my query mattered",
    "Which words of the game profile mattered",
])

if st.button("Explain", type="primary"):
    profile = results.set_index("Title").loc[title, "profile"]
    with st.spinner("Running LIME — this takes around 30 seconds..."):
        try:
            if direction == "Which words of my query mattered":
                explanation = explain_query(model, query, profile)
            else:
                explanation = explain_profile(model, query, profile)
        except Exception as error:
            st.warning(f"LIME failed: {error}")
            st.stop()
    components.html(explanation.as_html(), height=600, scrolling=True)
