import pytest

from core.projections import load_projections, project_query


def test_load_projections_has_all_combinations(tiny_index):
    df = load_projections(tiny_index)
    assert len(df) == 180


@pytest.mark.parametrize("method,dims", [("pca", 3), ("tsne", 2), ("pacmap", 2)])
def test_project_query_shape(tiny_index, model, method, dims):
    point = project_query("shooter game", "profile", method, model,
                          data_dir=tiny_index)
    assert point.shape == (1, dims)


def test_project_query_unknown_method_raises(tiny_index, model):
    with pytest.raises(ValueError):
        project_query("shooter", "profile", "umap", model, data_dir=tiny_index)
