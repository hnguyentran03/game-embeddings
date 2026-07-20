# Embedding Visualizations for Steam Games
The game descriptions are embedded using a Sentence Transformer. Then they are visualized using multiple dimension reduction techniques such as PCA, t-SNE and PaCMAP. 

The model is also fine tuned on a variety of generated queries to be able to search for games based on their genre as well. Last, LIME is used to explain the parts of the query and description that lead to the game being searched.

The dataset is taken from: https://www.kaggle.com/datasets/nikatomashvili/steam-games-dataset
Put the data into a `data/steam_games.csv` folder.

## Running the app

A Streamlit app (search / explain / visualize) lives in `app/`.

### Docker

```
docker build -t game-search .
docker run -p 8501:8501 game-search
```

Then open http://localhost:8501. Index size is baked at build time:
`docker build --build-arg INDEX_SIZE=5000 -t game-search .`

### Local

```
pip install -r requirements.txt
python scripts/build_index.py          # one-time, INDEX_SIZE=1000 default
streamlit run app/streamlit_app.py
```

Requires the fine-tuned model at `models/mpnet-game` (produced by the notebook's
fine-tuning section — note the `model.save(...)` cell is commented out and must be
run) and `data/steam_games.csv`.
