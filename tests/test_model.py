def test_get_model_encodes_768_dim_vectors(model):
    embeddings = model.encode(["hello world"])
    assert embeddings.shape == (1, 768)
