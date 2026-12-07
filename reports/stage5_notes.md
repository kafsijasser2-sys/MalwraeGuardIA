
# Stage 5 - SHAP Explainability

## Explainer
TreeExplainer (SHAP)

## Model
LightGBM binary classifier

## Explained output
Raw model output (log-odds margin)

## Global explanation
Number of validation samples: 2000

## Local explanation
Number of examples: 6

- 2 correctly classified benign samples
- 2 correctly classified malware samples
- 1 false positive
- 1 false negative

## Feature extraction
Feature extractor: PEFeatureExtractor
Feature version: 2
Number of features: 2381

## Interpretation limitations

SHAP distributes prediction contributions among features.
Correlated features can share attribution.
Feature importance is not proof that a file is malicious.

## Threshold
LightGBM validation threshold at 1% FPR: 0.898779
