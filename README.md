# Game-space — Semantic Search over Steam

Search Steam games by *meaning* instead of keywords. Describe the mechanics,
mood, or setting you're after in plain language and the app returns the closest
games in embedding space — then shows you *why* they matched and *where* they
sit on a map of the whole catalog.

Built on a Sentence Transformer (`all-mpnet-base-v2`) fine-tuned on synthetic
gameplay queries, a ChromaDB vector index, LIME attribution, and precomputed
PCA / t-SNE / PaCMAP projections.

## Features

- **Semantic search** — natural-language queries ranked by cosine similarity
  over a fine-tuned MPNet embedding of each game's profile.
- **Explainability (LIME)** — for any match, see which words of your query (or
  of the game's profile) actually drove the similarity score.
- **Embedding visualization** — 2D/3D projections of the catalog (PCA, t-SNE,
  PaCMAP) colored by KMeans cluster, with your query overlaid on the map.
- **Catalog browser** — the full set of indexed titles, filterable, so you can
  check what's in reach of the search.

## Architecture at a glance

```mermaid
flowchart TD
    CSV[Steam CSV] --> PROF[profile text]
    PROF --> MPNET[fine-tuned MPNet] --> EMB[embeddings]
    EMB --> CHROMA[ChromaDB index<br/>cosine · HNSW]
    EMB --> PROJ[PCA / t-SNE / PaCMAP<br/>+ KMeans clusters]
    CHROMA --> APP[Streamlit app<br/>Search · Explain · Visualize · Catalog]
    PROJ --> APP
```

- **Offline (build once):** `scripts/build_index.py` embeds every game profile,
  writes them to a persistent ChromaDB collection, and precomputes the
  dimensionality-reduction projections + cluster labels into `data/artifacts/`.
- **Online (per request):** the Streamlit app encodes the user's query with the
  same model and either queries ChromaDB (search), runs LIME (explain), or
  projects the query into a saved reduction (visualize).

The model is fine-tuned separately in `steam_desc.ipynb`; the app loads the
result from a local copy or falls back to the [Hugging Face Hub][hub].

## Tech stack

- **[Streamlit](https://streamlit.io/)** — the multi-page web UI and caching
  layer; deployed on Streamlit Community Cloud.
- **[sentence-transformers](https://www.sbert.net/)** (+ **PyTorch**) — the MPNet
  embedding model (`all-mpnet-base-v2`), fine-tuned with
  `MultipleNegativesRankingLoss` and served from the Hugging Face Hub.
- **[ChromaDB](https://www.trychroma.com/)** — the persistent vector index,
  cosine similarity over an HNSW graph.
- **[scikit-learn](https://scikit-learn.org/)** — PCA and KMeans clustering.
- **[openTSNE](https://opentsne.readthedocs.io/)** &
  **[PaCMAP](https://github.com/YingfanWang/PaCMAP)** — non-linear dimensionality
  reduction with out-of-sample projection so a live query can be mapped.
- **[Plotly](https://plotly.com/python/)** — the interactive 2D/3D scatter plots.
- **[LIME](https://github.com/marcotcr/lime)** — word-level attribution for the
  Explain page.
- **pandas / NumPy / PyArrow** — data wrangling and the Parquet artifacts.
- **pytest** — the test suite; **Docker** for containerized builds.

## Running locally

The app is already deployed on Streamlit Community Cloud — the steps below are
for running the multi-page Streamlit app (Search / Explain / Visualize /
Catalog) locally from `app/`.

### Docker

```
docker build -t game-search .
docker run -p 8501:8501 game-search
```

Then open http://localhost:8501. The index is built into the image at build
time; change its size with a build arg:

```
docker build --build-arg INDEX_SIZE=5000 -t game-search .
```

### Local

```
pip install -r requirements.txt
python scripts/build_index.py          # one-time; INDEX_SIZE=1000 by default
streamlit run app/streamlit_app.py
```

This needs the fine-tuned model at `models/mpnet-game` and the dataset at
`data/steam_games.csv` (see below).

## Data & model

- **Dataset:** [Steam Games Dataset on Kaggle][kaggle]. Download it to
  `data/steam_games.csv`.
- **Model:** the fine-tuned Sentence Transformer, produced by `steam_desc.ipynb`
  (run the `model.save(...)` cell — it ships commented out). If no local copy
  exists, the app pulls [`hnguyentran03/mpnet-game`][hub] from the Hub.

[kaggle]: https://www.kaggle.com/datasets/nikatomashvili/steam-games-dataset
[hub]: https://huggingface.co/hnguyentran03/mpnet-game
