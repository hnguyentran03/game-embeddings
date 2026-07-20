import streamlit as st

from core.model import get_model
from core.search import rank_games

st.set_page_config(page_title="Steam Game Search", page_icon="🎮", layout="wide")
st.title("🎮 Steam Game Search")
st.caption("Semantic search over Steam games with a fine-tuned sentence transformer.")

try:
    model = get_model()
except Exception:
    st.error("Model not found at `models/mpnet-game`. Rebuild the Docker image "
             "with the fine-tuned model included.")
    st.stop()

query = st.text_input("Describe the game you're looking for",
                      placeholder="e.g. tactical shooter")
n_results = st.slider("Number of results", 1, 20, 5)

if not query.strip():
    st.info("Type a query above to search.")
    st.stop()

try:
    with st.spinner("Searching..."):
        results = rank_games(query, model, n_results=n_results)
except Exception:
    st.error("Search index not found. Rebuild the Docker image to regenerate "
             "`data/chroma` (or run `python scripts/build_index.py` locally).")
    st.stop()

st.session_state["last_query"] = query

for _, row in results.iterrows():
    with st.container(border=True):
        st.subheader(row["Title"])
        st.progress(max(0.0, min(1.0, row["Similarity"])),
                    text=f"Similarity: {row['Similarity']:.3f}")
        snippet = row["profile"][:300]
        st.write(snippet + ("..." if len(row["profile"]) > 300 else ""))
