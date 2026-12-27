# Jupyter Notebooks

This folder contains the notebooks used to document the data preparation, exploratory analysis, performance evaluation, and advanced analytics workflow.

## Notebook sequence

Run the notebooks in numerical order when the required input datasets and dependencies are available.

| Notebook | Purpose |
|---|---|
| `01_data_ingestion.ipynb` | Load input datasets and inspect their structure |
| `02_data_cleaning.ipynb` | Clean, validate, and prepare data |
| `03_EDA_Analysis.ipynb` | Explore distributions, relationships, and trends |
| `04_Performance_Analytics.ipynb` | Calculate scheme performance and risk metrics |
| `05_Advanced_Analytics.ipynb` | Explore additional risk, portfolio, and investor analytics |

## Install notebook dependencies

From the repository root:

```powershell
python -m pip install -r requirements-notebooks.txt
python -m jupyter lab
```

Open the notebooks in Jupyter and run cells in order. Some notebooks may depend on files created by earlier notebooks.

## Analysis topics

The notebooks cover:

- Dataset inspection and schema validation
- Missing-value and duplicate handling
- Exploratory data analysis
- NAV and return analysis
- Volatility and risk-adjusted performance measures
- Portfolio and sector analysis
- Investor transaction and cohort exploration

## Reproducibility

- Run notebooks using the project environment and documented dependencies.
- Check input paths and dataset date coverage before execution.
- Re-run upstream notebooks when source data changes.
- Treat projections and simulated results as analytical scenarios, not forecasts or guarantees.
