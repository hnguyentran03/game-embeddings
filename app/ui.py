"""Shared visual identity for the Game-space pages.

White "measurement instrument" theme: navy ink on paper, cobalt for
controls, ember reserved for data readouts. Chakra Petch carries display
type, IBM Plex Sans the body, IBM Plex Mono the numbers.
"""
import html

import streamlit as st

INK = "#16233C"
MUTED = "#5A6880"
LINE = "#E3E8F0"
WASH = "#F4F7FA"
ACCENT = "#2E5BFF"
EMBER = "#E85D2A"

# Validated on a white surface (dataviz palette checks): all-pairs
# normal-vision floor passes; the one CVD pair in the 6-8 band is covered
# by white marker rings and hover titles as secondary encoding.
CLUSTER_COLORS = ["#2a78d6", "#008300", "#e87ba4", "#eda100",
                  "#1baf7a", "#4a3aa7", "#a01f45"]

_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

.stApp {{
    background: #FFFFFF;
}}
.stApp, [data-testid="stSidebar"] {{
    font-family: "IBM Plex Sans", -apple-system, "Segoe UI", sans-serif;
    color: {INK};
}}
[data-testid="stHeader"] {{
    background: transparent;
}}
h1, h2, h3, [data-testid="stWidgetLabel"] p {{
    font-family: "Chakra Petch", "IBM Plex Sans", sans-serif !important;
}}
[data-testid="stWidgetLabel"] p {{
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: {MUTED};
}}

/* --- sidebar ------------------------------------------------------- */
[data-testid="stSidebar"] {{
    background: #FFFFFF;
    border-right: 1px solid {LINE};
}}
[data-testid="stSidebarNav"] {{
    display: none;
}}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] {{
    border-radius: 6px;
}}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] p {{
    font-family: "Chakra Petch", sans-serif !important;
    font-weight: 600;
    letter-spacing: 0.04em;
}}
.gs-brand {{
    padding: 0.4rem 0 0.9rem 0;
    border-bottom: 1px solid {LINE};
    margin-bottom: 0.6rem;
}}
.gs-brand-name {{
    font-family: "Chakra Petch", sans-serif;
    font-weight: 700;
    font-size: 1.25rem;
    letter-spacing: 0.14em;
    color: {INK};
}}
.gs-brand-sub {{
    font-family: "IBM Plex Mono", monospace;
    font-size: 0.68rem;
    color: {MUTED};
    margin-top: 0.15rem;
}}
.gs-side-note {{
    font-family: "IBM Plex Mono", monospace;
    font-size: 0.68rem;
    line-height: 1.6;
    color: {MUTED};
    border-top: 1px solid {LINE};
    padding-top: 0.8rem;
    margin-top: 1rem;
}}

/* --- hero ---------------------------------------------------------- */
.gs-hero {{
    padding: 0.5rem 0 0.8rem 0;
    border-bottom: 2px solid {INK};
    margin-bottom: 1.4rem;
}}
.gs-eyebrow {{
    font-family: "IBM Plex Mono", monospace;
    font-size: 0.72rem;
    letter-spacing: 0.22em;
    color: {ACCENT};
    margin: 0 0 0.5rem 0;
}}
.gs-h1 {{
    font-family: "Chakra Petch", sans-serif;
    font-weight: 700;
    font-size: 2.3rem;
    line-height: 1.1;
    color: {INK};
    margin: 0;
}}
.gs-sub {{
    font-size: 0.95rem;
    color: {MUTED};
    margin: 0.6rem 0 0 0;
    max-width: 46rem;
}}

/* --- result cards + similarity ruler ------------------------------- */
.gs-card {{
    border: 1px solid {LINE};
    border-radius: 8px;
    padding: 1rem 1.2rem 1.1rem 1.2rem;
    margin-bottom: 0.9rem;
    background: #FFFFFF;
}}
.gs-card-head {{
    display: flex;
    align-items: baseline;
    gap: 0.8rem;
    margin-bottom: 0.55rem;
}}
.gs-rank {{
    font-family: "IBM Plex Mono", monospace;
    font-size: 0.8rem;
    color: {MUTED};
}}
.gs-title {{
    font-family: "Chakra Petch", sans-serif;
    font-weight: 600;
    font-size: 1.15rem;
    color: {INK};
    flex: 1;
}}
.gs-readout {{
    font-family: "IBM Plex Mono", monospace;
    font-size: 0.8rem;
    font-weight: 600;
    color: {INK};
    white-space: nowrap;
}}
.gs-readout small {{
    color: {MUTED};
    font-weight: 400;
    margin-right: 0.35em;
}}
.gs-ruler {{
    position: relative;
    height: 14px;
    margin-bottom: 0.7rem;
    background:
        repeating-linear-gradient(90deg,
            {LINE} 0 1px, transparent 1px 10%);
    border-bottom: 1px solid {LINE};
}}
.gs-ruler-fill {{
    position: absolute;
    left: 0;
    bottom: 0;
    height: 5px;
    background: {EMBER};
}}
.gs-ruler-needle {{
    position: absolute;
    bottom: 0;
    width: 2px;
    height: 14px;
    background: {INK};
}}
.gs-snippet {{
    font-size: 0.88rem;
    line-height: 1.55;
    color: {MUTED};
    margin: 0;
}}

/* --- panels + empty state ------------------------------------------ */
.gs-panel-label {{
    font-family: "IBM Plex Mono", monospace;
    font-size: 0.72rem;
    letter-spacing: 0.22em;
    color: {MUTED};
    border-bottom: 1px solid {LINE};
    padding-bottom: 0.4rem;
    margin: 1.2rem 0 0.8rem 0;
}}
.gs-empty {{
    border: 1px dashed {LINE};
    border-radius: 8px;
    padding: 2.2rem 1.5rem;
    text-align: center;
    color: {MUTED};
    font-size: 0.92rem;
}}
.gs-empty .gs-empty-kicker {{
    font-family: "IBM Plex Mono", monospace;
    font-size: 0.7rem;
    letter-spacing: 0.22em;
    color: {ACCENT};
    display: block;
    margin-bottom: 0.5rem;
}}
</style>
"""


def setup(page_title: str, icon: str):
    """Page config, theme CSS, and the shared sidebar."""
    st.set_page_config(page_title=page_title, page_icon=icon, layout="wide")
    st.markdown(_CSS, unsafe_allow_html=True)
    with st.sidebar:
        st.markdown(
            '<div class="gs-brand">'
            '<div class="gs-brand-name">GAME-SPACE</div>'
            '<div class="gs-brand-sub">semantic search over Steam</div>'
            "</div>",
            unsafe_allow_html=True,
        )
        st.page_link("streamlit_app.py", label="Search",
                     icon=":material/search:")
        st.page_link("pages/1_Explain.py", label="Explain",
                     icon=":material/travel_explore:")
        st.page_link("pages/2_Visualize.py", label="Visualize",
                     icon=":material/scatter_plot:")
        st.page_link("pages/3_Catalog.py", label="Catalog",
                     icon=":material/list:")
        st.markdown(
            '<div class="gs-side-note">MODEL&nbsp; mpnet-base-v2 · fine-tuned'
            "<br>INDEX&nbsp; ChromaDB · cosine"
            "<br>XAI&nbsp;&nbsp;&nbsp; LIME</div>",
            unsafe_allow_html=True,
        )


def hero(eyebrow: str, title: str, sub: str):
    st.markdown(
        f'<div class="gs-hero">'
        f'<p class="gs-eyebrow">{html.escape(eyebrow)}</p>'
        f'<h1 class="gs-h1">{html.escape(title)}</h1>'
        f'<p class="gs-sub">{html.escape(sub)}</p>'
        f"</div>",
        unsafe_allow_html=True,
    )


def ruler(similarity: float) -> str:
    """The signature similarity ruler: ember fill, ink needle, tick scale."""
    pct = max(0.0, min(1.0, similarity)) * 100
    return (
        f'<div class="gs-ruler">'
        f'<div class="gs-ruler-fill" style="width:{pct:.1f}%"></div>'
        f'<div class="gs-ruler-needle" style="left:calc({pct:.1f}% - 1px)">'
        f"</div></div>"
    )


def result_card(rank: int, title: str, similarity: float, snippet: str):
    st.markdown(
        f'<div class="gs-card">'
        f'<div class="gs-card-head">'
        f'<span class="gs-rank">{rank:02d}</span>'
        f'<span class="gs-title">{html.escape(title)}</span>'
        f'<span class="gs-readout"><small>COS</small>{similarity:.3f}</span>'
        f"</div>"
        f"{ruler(similarity)}"
        f'<p class="gs-snippet">{html.escape(snippet)}</p>'
        f"</div>",
        unsafe_allow_html=True,
    )


def panel_label(text: str):
    st.markdown(f'<div class="gs-panel-label">{html.escape(text)}</div>',
                unsafe_allow_html=True)


def empty_state(kicker: str, text: str):
    st.markdown(
        f'<div class="gs-empty">'
        f'<span class="gs-empty-kicker">{html.escape(kicker)}</span>'
        f"{html.escape(text)}</div>",
        unsafe_allow_html=True,
    )


def style_plotly(fig, three_d: bool = False):
    """White-paper chart chrome: hairline grid, mono type, quiet axes."""
    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        font=dict(family="IBM Plex Mono, monospace", color=MUTED, size=12),
        legend=dict(title_text="", font=dict(color=INK)),
        margin=dict(l=10, r=10, t=30, b=10),
    )
    axis = dict(gridcolor=LINE, zerolinecolor=LINE, linecolor=LINE,
                title_font=dict(size=11))
    if three_d:
        scene_axis = dict(backgroundcolor="#FFFFFF", **axis)
        fig.update_layout(scene=dict(xaxis=scene_axis, yaxis=scene_axis,
                                     zaxis=scene_axis))
    else:
        fig.update_layout(plot_bgcolor="#FFFFFF")
        fig.update_xaxes(**axis)
        fig.update_yaxes(**axis)
    return fig
