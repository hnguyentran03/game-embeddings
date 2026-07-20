import streamlit as st

import ui
from core.search import list_all_games

ui.setup("Game-space — Catalog", ":material/list:")

try:
    games = list_all_games()
except Exception as e:
    st.error("Could not read the game index. Rebuild the Docker image to "
             "regenerate `data/chroma` (or run `python scripts/build_index.py` "
             "locally).")
    st.exception(e)
    st.stop()

total = len(games)
ui.hero(f"INDEX · {total} GAMES",
        "Every game in the index.",
        "The complete set of titles the semantic-search model can match "
        "against — filter to check whether a game is in reach.")

query = st.text_input("Filter by title",
                      placeholder="e.g. portal, farming, roguelike")

needle = query.strip().lower()
if needle:
    mask = (games["Title"].str.lower().str.contains(needle, regex=False)
            | games["profile"].str.lower().str.contains(needle, regex=False))
    shown = games[mask]
else:
    shown = games

ui.panel_label(f"SHOWING {len(shown)} / {total}")

if shown.empty:
    ui.empty_state("NO MATCHES",
                   "No indexed game matches that filter. Try a shorter or "
                   "different term.")
    st.stop()

table = shown.assign(
    Profile=shown["profile"].str.slice(0, 160).str.rstrip()
    + shown["profile"].str.len().gt(160).map({True: "...", False: ""})
)[["Title", "Profile"]]

st.dataframe(table, use_container_width=True, hide_index=True,
             column_config={
                 "Title": st.column_config.TextColumn("Title", width="medium"),
                 "Profile": st.column_config.TextColumn("Profile",
                                                        width="large"),
             })
