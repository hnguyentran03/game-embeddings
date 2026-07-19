from core.search import rank_games


def test_rank_games_returns_k_sorted_results(tiny_index, model):
    results = rank_games("shooter game", model, n_results=5, data_dir=tiny_index)
    assert list(results.columns) == ["Title", "Similarity", "profile"]
    assert len(results) == 5
    assert results["Similarity"].is_monotonic_decreasing
    assert results["Similarity"].between(-1, 1).all()


def test_rank_games_profiles_are_documents(tiny_index, model):
    results = rank_games("farm", model, n_results=1, data_dir=tiny_index)
    assert "Tags:" in results.loc[0, "profile"]
