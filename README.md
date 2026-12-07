# MalwareGuard AI

## Reproducibility rules
- Seed: `SEED = 42` everywhere (splits, models, SHAP sampling). Defined in `src/config.py`.
- Settings (seed, paths, FPR budgets) live only in `src/config.py`.
- Dependencies: `requirements.txt` (made with `pip freeze` after a working install).
- Python: 3.10 or 3.11.
- No data, samples or models in git. `data/` and `models/` are in `.gitignore`;
  `data/README.md` lists download paths.
- Test set is used once, at the end.

## Run log (fill in as you go)
| Item | Value |
|---|---|
| Python version | 3.14.10 |
| OS | Linux-7.2.15+kali-amd64-x86_64-with-glibc2.43 |
| CPU / RAM | 12 cores / 16.5 GB |
| Dataset + feature version | E
MBER 2018, feature version 2 |
| Split cut date | TODO (Stage 2) |
| Train / val sizes | TODO (Stage 2) |
| Hyperparameters | see reports/tuning_log.csv |
| Chosen threshold | TODO (Stage 4) |