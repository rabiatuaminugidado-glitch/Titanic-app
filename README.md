# Titanic Atlas

A responsive, animated Flask explorer for the bundled Titanic logistic regression model.

## Run locally
Use Python 3.11 or 3.12. From the project directory:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. For production on Linux: `gunicorn --bind 0.0.0.0:8000 app:app` behind a configured HTTPS reverse proxy.

## Model contract and caveats
The supplied pickle was created with scikit-learn 1.6.1 and expects Pclass, Sex, Age, SibSp, Parch, Fare, Embarked in that order. The original training code is missing. The app assumes female=0/male=1 and Cherbourg=0/Queenstown=1/Southampton=2; verify these mappings against the original preprocessing before relying on predictions. No model evaluation or calibration evidence was provided. The visual feature contributions are coefficient times encoded input, not SHAP values or causal effects. Only load trusted pickle files. This project is educational.

## Endpoints
GET / — explorer; POST /predict — HTML form or JSON (pclass, sex, age, sibsp, parch, fare, embarked); GET /health — health check.

## Data Observatory
Visit `/analytics` for eleven interactive Chart.js charts, five cohort filters, summary statistics, dynamic insights, missingness analysis, paginated records and filtered CSV export. Chart.js 4.4.9 loads from jsDelivr; internet is required for animated charts. Numerical chart tables remain accessible if the CDN is unavailable.

The bundled data/titanic.csv is the standard 891-row Kaggle Titanic labelled training dataset from the local Gradio sample copy. Neither supplied archive contained training data; this reference dataset is not verified as the model's actual training data. Replace with the actual CSV (same schema) if available. No imputation is applied in the dashboard. Source: https://www.kaggle.com/competitions/titanic/data

### Appearance
Use the Light mode / Dark mode switch in either page header. The first visit follows the device appearance preference; subsequent manual choices are saved in browser local storage and shared across the Prediction Lab and Data Observatory. Chart.js colours adapt to the selected theme.
