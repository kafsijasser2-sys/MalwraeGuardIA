
import sys
import pathlib
import io

import joblib
import numpy as np
import streamlit as st

# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT = pathlib.Path(__file__).resolve().parents[1]

# Allow imports from project root
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.features.extract import extract

ARTIFACT_PATH = ROOT / "models" / "detector_v1.joblib"

MAX_MB = 20
MAX_BYTES = MAX_MB * 1024 * 1024
EXPECTED_FEATURES = 2381


# ============================================================
# STREAMLIT PAGE
# ============================================================

st.set_page_config(
    page_title="MalwareGuard AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ MalwareGuard AI")
st.subheader("AI-powered Windows malware detection")

st.warning(
    "Research prototype. Do not upload confidential files. "
    "Files are analysed statically and never executed. "
    "Only upload files you are authorized to analyze."
)


# ============================================================
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():
    if not ARTIFACT_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {ARTIFACT_PATH}"
        )

    artifact = joblib.load(ARTIFACT_PATH)

    required_keys = {
        "model",
        "threshold",
        "threshold_strict"
    }

    if not required_keys.issubset(artifact.keys()):
        raise ValueError(
            "Model artifact is missing required keys."
        )

    return artifact


try:
    art = load_model()
    model = art["model"]

    threshold = float(art["threshold"])
    threshold_strict = float(art["threshold_strict"])

except Exception as e:
    st.error(f"Could not load model: {e}")
    st.stop()


# ============================================================
# LOAD NPY FEATURES
# ============================================================

def load_npy_features(file_bytes):

    try:
        X = np.load(
            io.BytesIO(file_bytes),
            allow_pickle=False
        )

    except Exception as e:
        raise ValueError(
            f"Could not read NPY file: {e}"
        )

    if not isinstance(X, np.ndarray):
        raise ValueError("Invalid NumPy array.")

    if X.ndim == 1:
        X = X.reshape(1, -1)

    if X.shape != (1, EXPECTED_FEATURES):
        raise ValueError(
            f"Expected shape (1, {EXPECTED_FEATURES}), "
            f"received {X.shape}."
        )

    if not np.issubdtype(X.dtype, np.number):
        raise ValueError("Features must be numeric.")

    X = X.astype(np.float32)

    if not np.isfinite(X).all():
        raise ValueError(
            "Features contain NaN or infinite values."
        )

    return X


# ============================================================
# EXTRACT FEATURES FROM EXE
# ============================================================

def load_exe_features(file_bytes):

    if not file_bytes.startswith(b"MZ"):
        raise ValueError(
            "Invalid Windows executable: missing MZ header."
        )

    # Static PE feature extraction
    X = extract(file_bytes)

    X = np.asarray(X, dtype=np.float32)

    if X.ndim == 1:
        X = X.reshape(1, -1)

    if X.shape != (1, EXPECTED_FEATURES):
        raise ValueError(
            f"Unexpected PE feature shape: {X.shape}. "
            f"Expected (1, {EXPECTED_FEATURES})."
        )

    if not np.isfinite(X).all():
        raise ValueError(
            "Extracted features contain invalid values."
        )

    return X


# ============================================================
# FILE UPLOAD
# ============================================================

st.divider()

st.subheader("Upload a file")

uploaded_file = st.file_uploader(
    "Choose a file for malware analysis",
    type=["exe", "npy"],
    help=(
        "EXE: Windows PE executable. "
        "NPY: One EMBER feature vector containing 2381 features."
    )
)


# ============================================================
# ANALYSIS
# ============================================================

if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()
    filename = uploaded_file.name.lower()

    st.write("**File:**", uploaded_file.name)

    st.write(
        "**Size:**",
        f"{len(file_bytes) / (1024 * 1024):.3f} MB"
    )

    if len(file_bytes) == 0:
        st.error("The uploaded file is empty.")

    elif len(file_bytes) > MAX_BYTES:
        st.error(
            f"File exceeds the {MAX_MB} MB upload limit."
        )

    elif filename.endswith(".npy") or filename.endswith(".exe"):

        try:

            with st.spinner("Extracting features and analysing..."):

                # Choose the correct input pipeline
                if filename.endswith(".npy"):

                    st.info(
                        "Loading pre-extracted EMBER features..."
                    )

                    X = load_npy_features(file_bytes)

                else:

                    st.info(
                        "Extracting PE features from executable..."
                    )

                    X = load_exe_features(file_bytes)

                # LightGBM prediction
                score = float(
                    model.predict_proba(X)[0, 1]
                )

                if not np.isfinite(score) or not 0 <= score <= 1:
                    raise ValueError(
                        "Model returned an invalid score."
                    )

                is_malicious = score >= threshold
                is_strict = score >= threshold_strict

            # =================================================
            # RESULTS
            # =================================================

            st.divider()
            st.subheader("Analysis Results")

            if is_malicious:

                st.error("🚨 MALICIOUS FILE DETECTED")

                verdict = "Malicious"

            else:

                st.success("✅ No malware detected")

                verdict = "Benign"

            st.metric(
                label="Verdict",
                value=verdict
            )

            st.metric(
                label="Malware model score",
                value=f"{score * 100:.2f}%"
            )

            st.progress(score)

            st.write(
                f"**Normal threshold:** {threshold:.4f}"
            )

            st.write(
                f"**Strict threshold:** {threshold_strict:.4f}"
            )

            if is_strict:

                st.error(
                    "The sample also exceeds the strict threshold."
                )

            else:

                st.info(
                    "The sample does not exceed the strict threshold."
                )

            st.caption(
                "MalwareGuard AI v1 | EMBER 2018 | LightGBM. "
                "The model score is not a calibrated probability "
                "or a guarantee that a file is safe."
            )

        except Exception as e:

            st.error(f"Analysis failed: {e}")

    else:

        st.error("Unsupported file type.")


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "MalwareGuard AI | Static PE Analysis | "
    "Research Prototype"
)
