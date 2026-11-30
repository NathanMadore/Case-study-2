# Case Study 2: A Currency Factor Model

MATH 60231, Financial Econometrics, HEC Montréal, Fall 2026 (individual work)

This project builds a factor model for currency returns, in four steps:

1. Gather exchange rates for five currency pairs with the same home currency, plus candidate factor data.
2. Run a principal component analysis (PCA) on the currency returns, with a hand-written PCA function (only the eigen-decomposition is built-in).
3. Use the PCA results to choose factors and estimate a factor model by regression.
4. Discuss a real-world application of the model.

The analysis is in the notebook; the discussion is in the report.

## Folder layout

```text
Case-study-2/
├── README.md
├── requirements.txt          Python packages (pinned versions)
├── case_study_2.ipynb        the analysis: every table and figure in the report
├── data/                     exchange rates (WRDS) and factor data
├── output/                   tables and figures saved by the notebook (PNG)
├── docs/
│   └── Currency Factor Model - fall2026.pdf   the assignment (not tracked)
└── report/
    └── Case study - Write-up.docx             the report
```

## Getting the data

The data files in `data/` are included, so the notebook runs as is.

- **Exchange rates:** WRDS → Federal Reserve Bank Reports → Foreign Exchange Rates → Data. Frequency, period and series: *to be completed*. These are the Federal Reserve's public H.10 rates, so they can be shared.
- **Factor data:** *to be completed* (source, series, frequency).

The assignment PDF is course material and is not in this repository. It is not needed to run the code.

## How to run

Requires Python 3.11 or later.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (macOS / Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Open `case_study_2.ipynb`, select the `.venv` kernel and run **Restart & Run All**.

- Run it from the repository root, because the data paths are relative (`data/`).
- Every table and figure is written to `output/` as a PNG, named after its number (for example `Table_2.1_...png`).

## Where each question is answered

| Brief | Notebook section | Tables / figures |
| --- | --- | --- |
| Q1 (a)–(d): data, returns, descriptive statistics | 1 | |
| Q2 (a)–(g): PCA | 2 | |
| Q3 (a)–(e): factor model | 3 | |
| Q4 (a)–(c): application (conceptual, no code) | 4 | – |

The report is a continuous text (introduction, body, conclusion). All tables and figures are in its appendix.

## Data

*To be completed: currencies, home currency, sample period, frequency, number of observations.*

## Assumptions

*To be completed.*

## Key results

*To be completed.*

## References

The full list is in the report's bibliography.
