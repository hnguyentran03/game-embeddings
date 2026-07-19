from core.explain import explain_profile, explain_query, get_similarity


def test_get_similarity_orders_related_texts(model):
    sim_related = get_similarity(model, "shooter game", "a first person shooter")
    sim_unrelated = get_similarity(model, "shooter game", "peaceful farming sim")
    assert sim_related > sim_unrelated


def test_explain_query_returns_word_weights(model):
    explanation = explain_query(model, "tactical shooter",
                                "A competitive first person shooter.",
                                num_samples=10, num_features=2)
    weights = explanation.as_list(label=0)
    assert 1 <= len(weights) <= 2
    assert all(isinstance(word, str) and isinstance(weight, float)
               for word, weight in weights)


def test_explain_profile_explains_the_profile_words(model):
    explanation = explain_profile(model, "farming",
                                  "Grow crops and raise animals on your farm.",
                                  num_samples=10, num_features=3)
    words = [word for word, _ in explanation.as_list(label=0)]
    profile_words = "Grow crops and raise animals on your farm".split()
    assert all(any(w in pw for pw in profile_words) for w in words)
