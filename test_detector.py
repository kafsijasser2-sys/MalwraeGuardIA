import sys
import joblib
import numpy as np

from src.features.extract import extract

MODEL_PATH = "models/detector_v1.joblib"

if len(sys.argv) != 2:
    print("Usage: python test_detector.py <path_to_exe>")
    sys.exit(1)

file_path = sys.argv[1]

# Load the trained detector and thresholds
art = joblib.load(MODEL_PATH)

model = art["model"]
threshold = float(art["threshold"])
threshold_strict = float(art["threshold_strict"])

try:
    # Extract PE features
    X = extract(file_path)
    X = np.asarray(X, dtype=np.float32)

    if X.ndim == 1:
        X = X.reshape(1, -1)

    if X.shape != (1, 2381):
        raise ValueError(f"Unexpected feature shape: {X.shape}")

    # Predict malware probability
    probability = float(model.predict_proba(X)[0, 1])

    print("\n--- MalwareGuardAI result ---")
    print(f"File: {file_path}")
    print(f"Malware probability: {probability:.4f}")
    print(f"Normal threshold: {threshold:.4f}")
    print(f"Strict threshold: {threshold_strict:.4f}")

    if probability >= threshold:
        print("RESULT: MALICIOUS / FLAGGED")
    else:
        print("RESULT: NOT FLAGGED")

    if probability >= threshold_strict:
        print("Strict threshold: FLAGGED")
    else:
        print("Strict threshold: NOT FLAGGED")

except Exception as e:
    print("Detection failed:", e)
    sys.exit(1)
