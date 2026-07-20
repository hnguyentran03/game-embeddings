import pandas as pd
import plotly.express as px
import streamlit as st

import ui
from core.model import get_model
from core.projections import load_projections, project_query

ui.setup("Game-space — Visualize", ":material/scatter_plot:")
ui.hero("PROJECTION · PCA / T-SNE / PACMAP",
        "The map of game-space.",
        "Precomputed projections of the indexed games, colored by cluster. "
        "Add a query to see where it lands.")

METHODS = {"PCA (3D)": "pca", "t-SNE": "tsne", "PaCMAP": "pacmap"}
FIELDS = {"Description": "description", "Tags": "tags", "Profile": "profile"}

col1, col2, col3 = st.columns(3)
method = METHODS[col1.selectbox("Method", list(METHODS))]
field = FIELDS[col2.selectbox("Text field", list(FIELDS))]
query = col3.text_input("Query overlay (optional)")

try:
    projections = load_projections()
except Exception:
    st.error("Projections not found. Rebuild the Docker image to regenerate "
             "`data/artifacts` (or run `python scripts/build_index.py` locally).")
    st.stop()

df = projections[(projections["field"] == field)
                 & (projections["method"] == method)].copy()
df["cluster"] = "Cluster " + df["cluster"].astype(str)
cluster_order = sorted(df["cluster"].unique())

plot_kwargs = dict(color="cluster", hover_name="Title",
                   color_discrete_sequence=ui.CLUSTER_COLORS,
                   category_orders={"cluster": cluster_order})
if method == "pca":
    fig = px.scatter_3d(df, x="x", y="y", z="z", **plot_kwargs)
    fig.update_traces(marker=dict(size=3.5,
                                  line=dict(width=1, color="#FFFFFF")))
else:
    fig = px.scatter(df, x="x", y="y", **plot_kwargs)
    fig.update_traces(marker=dict(size=7,
                                  line=dict(width=1, color="#FFFFFF")))

if query.strip():
    with st.spinner("Projecting query..."):
        point = project_query(query, field, method, get_model())
    query_df = pd.DataFrame({
        "x": [point[0, 0]], "y": [point[0, 1]],
        "z": [point[0, 2]] if method == "pca" else [None],
        "cluster": ["Your query"], "Title": [query],
    })
    if method == "pca":
        query_trace = px.scatter_3d(query_df, x="x", y="y", z="z",
                                    color="cluster", hover_name="Title").data[0]
        query_trace.marker.size = 7
    else:
        query_trace = px.scatter(query_df, x="x", y="y", color="cluster",
                                 hover_name="Title").data[0]
        query_trace.marker.size = 14
    query_trace.marker.symbol = "diamond"
    query_trace.marker.color = ui.INK
    query_trace.marker.line = dict(width=2, color="#FFFFFF")
    fig.add_trace(query_trace)

fig.update_traces(hovertemplate="<b>%{hovertext}</b>")
fig.update_layout(height=700)
ui.style_plotly(fig, three_d=(method == "pca"))
st.plotly_chart(fig, use_container_width=True)
