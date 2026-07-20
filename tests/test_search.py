from core.search import list_all_games, rank_games


def test_rank_games_returns_k_sorted_results(tiny_index, model):
    results = rank_games("shooter game", model, n_results=5, data_dir=tiny_index)
    assert list(results.columns) == ["Title", "Similarity", "profile"]
    assert len(results) == 5
    assert results["Similarity"].is_monotonic_decreasing
    assert results["Similarity"].between(-1, 1).all()


def test_rank_games_profiles_are_documents(tiny_index, model):
    results = rank_games("farm", model, n_results=1, data_dir=tiny_index)
    assert "Tags:" in results.loc[0, "profile"]


def test_list_all_games_returns_every_indexed_game(tiny_index):
    games = list_all_games(data_dir=tiny_index)
    assert list(games.columns) == ["Title", "profile"]
    assert len(games) == 20
    assert games["Title"].is_monotonic_increasing
    assert games["profile"].str.contains("Tags:").all()
