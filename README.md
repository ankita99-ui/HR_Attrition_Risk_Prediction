# HR Attrition Risk Prediction

End-to-end machine learning workflow to predict employee attrition risk and support early HR retention actions with explainable risk segments.

## Portfolio Highlights

- Built an attrition prediction pipeline from HR tabular data.
- Generated risk distribution outputs for decision-ready HR segmentation.
- Included reproducible setup, secure secret handling, and CI workflow.
- Structured for further productionization into modular `src/` code.

## Business Problem

Employee attrition increases hiring cost, disrupts team continuity, and lowers productivity.  
This project helps HR teams identify likely attrition cases earlier and prioritize interventions by risk tier.

## Solution Overview

1. Prepare HR data and clean features.
2. Train and evaluate classification model(s).
3. Score employees and assign risk ranges.
4. Export prediction and distribution artifacts for reporting.

## Project Structure

```text
HR Project/
|-- data/
|   `-- raw/
|-- outputs/
|   `-- predictions/
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|-- HR_Attiration_Data.ipynb
|-- HR_Employee_Attrition.csv
|-- requirement.txt
|-- sql_prep.sql
|-- .env.example
|-- .gitignore
|-- LICENSE
`-- README.md
```

## Tech Stack

- Python
- Jupyter Notebook
- SQL (data preparation)
- Scikit-learn ecosystem
- GitHub Actions (CI)

## Model Performance

Primary reporting metrics below are from the logistic regression run (balanced setup), which gives stronger recall for the attrition class.

| Metric | Value |
|---|---|
| Accuracy | `0.74` |
| Precision (Attrition class = 1) | `0.36` |
| Recall (Attrition class = 1) | `0.74` |
| F1 Score (Attrition class = 1) | `0.48` |
| ROC-AUC | `0.818` |
| PR-AUC | `0.606` |

Additional tuning snapshot (Random Forest + GridSearch):
- Best ROC-AUC: `0.8123`
- Best F1: `0.3684`

## Key Output Artifacts

- `outputs/predictions/risk_distribution_bins.csv`: risk-segment level distribution for HR analysis.
- Additional prediction outputs can be stored under `outputs/predictions/`.

## Workflow Diagram

```text
Raw HR Data -> Cleaning/Feature Prep -> Model Training -> Evaluation -> Risk Scoring -> CSV Outputs
```

## Quickstart

### 1) Clone repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd "<your-repo>"
```

### 2) Create and activate virtual environment (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Install dependencies

```bash
pip install -r requirement.txt
```

### 4) Launch notebook

```bash
jupyter notebook
```

Run `HR_Attiration_Data.ipynb` cells in sequence.

## Reproducibility and Security

- Keep dependency versions pinned in `requirement.txt`.
- Keep secrets only in `.env`; do not commit secrets.
- Use a fixed random seed for stable model comparison.
- CI workflow runs on push/PR via `.github/workflows/ci.yml`.

## Portfolio Notes (for Recruiters)

- This project demonstrates practical ML lifecycle skills: data prep, modeling, evaluation, and output communication.
- The exported risk distributions are directly usable by HR/business stakeholders.
- Next step: migrate notebook logic to a production-ready package with tests and API/CLI entry points.

## Roadmap

- Refactor notebook workflow into `src/` modules.
- Add unit tests for preprocessing and scoring.
- Add experiment tracking and model versioning.
- Add dashboard/report layer for non-technical stakeholders.

## License

This project is licensed under the MIT License. See `LICENSE`.
