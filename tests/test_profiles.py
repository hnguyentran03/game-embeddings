import pandas as pd

from core.profiles import create_profile, deacronym, load_games


def test_deacronym_expands_known_acronyms():
    assert deacronym(["FPS", "Indie"]) == ["First Person Shooter", "Indie"]


def test_create_profile_combines_fields():
    game = pd.Series({
        "Game Description": "A space shooter.",
        "Popular Tags": ["FPS", "Space"],
        "Game Features": ["Single-player"],
    })
    assert create_profile(game) == (
        "A space shooter. Tags: First Person Shooter, Space"
        " Features: Single-player"
    )


def test_load_games_parses_dedupes_and_builds_profiles(tmp_path):
    csv = tmp_path / "games.csv"
    pd.DataFrame({
        "Title": ["A", "A", "B"],
        "Game Description": ["desc a", "desc a", "desc b"],
        "Popular Tags": ["['FPS']", "['FPS']", "['Farm']"],
        "Game Features": ["['Co-op']", "['Co-op']", "['Single-player']"],
    }).to_csv(csv, index=False)

    df = load_games(str(csv))

    assert list(df["Title"]) == ["A", "B"]
    assert df.loc[0, "tags_text"] == "First Person Shooter"
    assert df.loc[0, "profile"] == "desc a Tags: First Person Shooter Features: Co-op"
