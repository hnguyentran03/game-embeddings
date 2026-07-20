import streamlit as st
import streamlit.components.v1 as components

import ui
from core.explain import explain_profile, explain_query
from core.model import get_model
from core.search import rank_games

ui.setup("Game-space — Explain", ":material/travel_explore:")
ui.hero("ATTRIBUTION · LIME",
        "Why did it match?",
        "LIME perturbs the text and measures how the similarity moves — "
        "showing which words carried the match.")

try:
    model = get_model()
except Exception as e:
    st.error("Could not load the embedding model. Set `MODEL_PATH` to a local "
             "path or Hugging Face repo, or bake the model into the image.")
    st.exception(e)
    st.stop()

query = st.text_input("Query", value=st.session_state.get("last_query", ""))
if not query.strip():
    ui.empty_state("AWAITING QUERY",
                   "Type a query, then pick one of its matches to explain.")
    st.stop()

try:
    results = rank_games(query, model, n_results=5)
except Exception:
    st.error("Search index not found. Rebuild the Docker image to regenerate "
             "`data/chroma` (or run `python scripts/build_index.py` locally).")
    st.stop()

col_game, col_dir = st.columns([2, 2])
title = col_game.selectbox("Game to explain", results["Title"])
direction = col_dir.radio("What to explain", [
    "Which words of my query mattered",
    "Which words of the game profile mattered",
])

match = results.set_index("Title").loc[title]
ui.panel_label(f"SELECTED MATCH · COS {match['Similarity']:.3f}")
st.markdown(ui.ruler(match["Similarity"]), unsafe_allow_html=True)

if st.button("Explain this match", type="primary"):
    with st.spinner("Running LIME — this takes around 30 seconds..."):
        try:
            if direction == "Which words of my query mattered":
                explanation = explain_query(model, query, match["profile"])
            else:
                explanation = explain_profile(model, query, match["profile"])
        except Exception as error:
            st.warning(f"LIME failed: {error}")
            st.stop()
    ui.panel_label("LIME REPORT")
    components.html(explanation.as_html(), height=600, scrolling=True)
