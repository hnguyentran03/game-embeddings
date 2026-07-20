FROM python:3.11-slim

WORKDIR /srv

# openTSNE and pacmap's annoy dependency ship no prebuilt wheels for some
# platforms (e.g. linux/arm64) and compile from source, which needs a C++
# toolchain that python:3.11-slim does not include.
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY .streamlit/ .streamlit/
COPY scripts/ scripts/
COPY models/mpnet-game/ models/mpnet-game/
COPY data/steam_games.csv data/steam_games.csv

ARG INDEX_SIZE=1000
ENV INDEX_SIZE=${INDEX_SIZE}
RUN python scripts/build_index.py

EXPOSE 8501
CMD ["streamlit", "run", "app/streamlit_app.py", \
     "--server.address=0.0.0.0", "--server.port=8501", \
     "--server.fileWatcherType=none"]
