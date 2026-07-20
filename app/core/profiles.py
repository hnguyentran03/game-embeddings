"""Game profile construction, extracted from steam_desc.ipynb."""
from ast import literal_eval

import pandas as pd


def deacronym(tags):
    new_tags = []
    for tag in tags:
        match tag.split():
            case ["MMORPG"]:
                new_tag = "Massively Multiplayer Online Role-Playing Game"
            case [s1, "RPG", s2]:
                new_tag = s1.strip() + " Role-Playing Game " + s2.strip()
            case ["RPG"]:
                new_tag = "Role-Playing Game"
            case ["FPS"]:
                new_tag = "First Person Shooter"
            case ["Sci-fi"]:
                new_tag = "Science Fiction"
            case ["PvP"]:
                new_tag = "Player versus Player"
            case ["PvE"]:
                new_tag = "Player versus Entity"
            case ["MOBA"]:
                new_tag = "Multiplayer Online Battle Arena Video Games"
            case _:
                new_tag = tag
        new_tags.append(new_tag)
    return new_tags


def create_profile(game):
    tags = ", ".join(deacronym(game["Popular Tags"]))
    features = ", ".join(deacronym(game["Game Features"]))
    return game["Game Description"] + " Tags: " + tags + " Features: " + features


def load_games(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    df = df.dropna(subset=["Title"]).drop_duplicates("Title").reset_index(drop=True)
    df["Game Description"] = df["Game Description"].fillna("").astype(str)
    df["Popular Tags"] = df["Popular Tags"].fillna("[]").apply(literal_eval)
    df["Game Features"] = df["Game Features"].fillna("[]").apply(literal_eval)
    df["tags_text"] = df["Popular Tags"].apply(lambda t: ", ".join(deacronym(t)))
    df["profile"] = df.apply(create_profile, axis=1)
    return df[["Title", "Game Description", "Popular Tags", "Game Features",
               "tags_text", "profile"]]
