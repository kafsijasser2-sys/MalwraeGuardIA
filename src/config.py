# src/config.py - single source of truth for all notebooks and scripts
SEED = 42
DATA_DIR = "data/ember2018/"
MODELS_DIR = "models/"
REPORTS_DIR = "reports/"

MAX_FPR = 0.01        # main false-positive budget (1%)
MAX_FPR_STRICT = 0.001  # strict variant (0.1%), also reported
