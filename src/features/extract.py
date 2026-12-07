import numpy as np
from ember.features import PEFeatureExtractor
from src.features import ember_compat

# Initialize EMBER version 2 extractor
_ext = PEFeatureExtractor(feature_version=2)


def extract(path_or_bytes):
    """
    Extract 2381 EMBER features from a Windows PE file.
    Accepts a file path or bytes.
    Returns a float32 array with shape (1, 2381).
    """

    if isinstance(path_or_bytes, (bytes, bytearray)):
        data = bytes(path_or_bytes)
    else:
        with open(path_or_bytes, "rb") as f:
            data = f.read()

    if not data:
        raise ValueError("Empty file.")

    if not data.startswith(b"MZ"):
        raise ValueError("Invalid PE file: missing MZ header.")

    features = np.asarray(
        _ext.feature_vector(data),
        dtype=np.float32
    ).reshape(1, -1)

    if features.shape[1] != 2381:
        raise ValueError(
            f"Expected 2381 features, got {features.shape[1]}"
        )

    if not np.isfinite(features).all():
        raise ValueError("Features contain NaN or infinity.")

    return features
