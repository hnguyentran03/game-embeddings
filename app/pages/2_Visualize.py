import pandas as pd
import plotly.express as px
import streamlit as st

from core.model import get_model
from core.projections import load_projections, project_query

st.set_page_config(page_title="Embedding Visualizations", page_icon="🗺️",
                   layout="wide")
st.title("🗺️ Embedding Visualizations")
st.caption("Precomputed projections of the indexed games. "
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
                 & (projections["method"] == method)]

if method == "pca":
    fig = px.scatter_3d(df, x="x", y="y", z="z", color="cluster",
                        hover_name="Title")
else:
    fig = px.scatter(df, x="x", y="y", color="cluster", hover_name="Title")

if query.strip():
    with st.spinner("Projecting query..."):
        point = project_query(query, field, method, get_model())
    query_df = pd.DataFrame({
        "x": [point[0, 0]], "y": [point[0, 1]],
        "z": [point[0, 2]] if method == "pca" else [None],
        "cluster": ["query"], "Title": [query],
    })
    if method == "pca":
        query_trace = px.scatter_3d(query_df, x="x", y="y", z="z",
                                    color="cluster", hover_name="Title").data[0]
    else:
        query_trace = px.scatter(query_df, x="x", y="y", color="cluster",
                                 hover_name="Title").data[0]
    query_trace.marker.symbol = "square"
    query_trace.marker.color = "black"
    fig.add_trace(query_trace)

fig.update_traces(hovertemplate="<b>%{hovertext}</b>")
fig.update_layout(height=700)
st.plotly_chart(fig, use_container_width=True)
