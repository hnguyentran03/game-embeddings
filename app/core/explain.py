import numpy as np
from lime.lime_text import LimeTextExplainer
from sentence_transformers import util

RANDOM_STATE = 42


def get_similarity(model, text_a: str, text_b: str) -> float:
    return util.cos_sim(model.encode([text_a]), model.encode([text_b])).item()


def _make_predict_fn(model, fixed_text: str):
    fixed_embedding = model.encode([fixed_text])

    def predict(texts):
        embeddings = model.encode(list(texts))
        return np.asarray(util.cos_sim(embeddings, fixed_embedding))

    return predict


def explain_query(model, query: str, profile: str,
                  num_samples: int = 100, num_features: int = 5):
    explainer = LimeTextExplainer(class_names=["Similar"],
                                  random_state=RANDOM_STATE)
    return explainer.explain_instance(query, _make_predict_fn(model, profile),
                                      num_samples=num_samples,
                                      num_features=num_features, top_labels=1)


def explain_profile(model, query: str, profile: str,
                    num_samples: int = 100, num_features: int = 5):
    explainer = LimeTextExplainer(class_names=["Similar"],
                                  random_state=RANDOM_STATE)
    return explainer.explain_instance(profile, _make_predict_fn(model, query),
                                      num_samples=num_samples,
                                      num_features=num_features, top_labels=1)
