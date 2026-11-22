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
| Python version | TODO |
| OS | TODO |
| CPU / RAM | TODO |
| Dataset + feature version | EMBER 2018, feature version 2 |
| Split cut date | TODO (Stage 2) |
| Train / val sizes | TODO (Stage 2) |
| Hyperparameters | see reports/tuning_log.csv |
| Chosen threshold | TODO (Stage 4) |