"""Restore old scikit-learn behaviour used by EMBER's feature code.
Import this module BEFORE ember.features / PEFeatureExtractor."""
import ember.features as _ef
from sklearn.feature_extraction import FeatureHasher as _FH


class FeatureHasher(_FH):
    def transform(self, raw_X):
        if self.input_type == "string":
            raw_X = [list(x) if isinstance(x, str) else x for x in raw_X]
        return super().transform(raw_X)


_ef.FeatureHasher = FeatureHasher
