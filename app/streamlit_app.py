import streamlit as st

import ui
from core.model import get_model
from core.search import rank_games

ui.setup("Game-space — Search", ":material/search:")
ui.hero("SEMANTIC SEARCH · MPNET-BASE-V2 · FINE-TUNED",
        "Search games by meaning.",
        "Describe mechanics, mood, or setting in your own words — the index "
        "answers with the closest games in embedding space.")

try:
    model = get_model()
except Exception as e:
    st.error("Could not load the embedding model. Set `MODEL_PATH` to a local "
             "path or Hugging Face repo, or bake the model into the image.")
    st.exception(e)
    st.stop()

EXAMPLES = ["cozy farming sim", "tactical squad shooter",
            "story-rich space horror"]


def _use_example():
    if st.session_state["example"]:
        st.session_state["query"] = st.session_state["example"]


col_query, col_n = st.columns([4, 1])
query = col_query.text_input("Describe a game", key="query",
                             placeholder="e.g. tactical shooter with slow, "
                                         "deliberate gunfights")
n_results = col_n.slider("Results", 1, 20, 5)
st.pills("Examples", EXAMPLES, key="example", on_change=_use_example,
         label_visibility="collapsed")

if not query.strip():
    ui.empty_state("AWAITING QUERY",
                   "Describe a game to start searching, or pick an example "
                   "above.")
    st.stop()

try:
    with st.spinner("Searching..."):
        results = rank_games(query, model, n_results=n_results)
except Exception:
    st.error("Search index not found. Rebuild the Docker image to regenerate "
             "`data/chroma` (or run `python scripts/build_index.py` locally).")
    st.stop()

st.session_state["last_query"] = query

ui.panel_label(f"MATCHES · TOP {len(results)} · COSINE SIMILARITY")
for i, row in results.iterrows():
    snippet = row["profile"][:300]
    ui.result_card(i + 1, row["Title"], row["Similarity"],
                   snippet + ("..." if len(row["profile"]) > 300 else ""))
