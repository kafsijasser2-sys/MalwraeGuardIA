import pathlib
import joblib
import numpy as np
from src.features.extract import extract
from app_logic import validate

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_extractor_shape_and_nan():
    x = extract((ROOT / "tests/safe_sample.exe").read_bytes())
    assert x.shape == (1, 2381)
    assert not np.isnan(x).any()


def test_rejects_non_pe():
    assert validate(b"hello") is not None
    assert validate(b"") is not None
    assert validate(b"MZ" + b"\x00" * 10) is None


def test_model_loads_and_scores():
    art = joblib.load(ROOT / "models/detector_v1.joblib")
    X = np.load(ROOT / "tests/vec_example.npy")
    s = art["model"].predict_proba(X)[:, 1]
    assert np.allclose(s, np.load(ROOT / "tests/vec_example_score.npy"), atol=1e-6)
    assert 0 <= art["threshold"] <= art["threshold_strict"] <= 1