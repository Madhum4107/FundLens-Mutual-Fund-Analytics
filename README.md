<div align="center">

# FundLens
### Mutual Fund Intelligence & Analytics Platform

**Performance Analytics · Industry Trends · Investor Activity**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

</div>

---

## Overview

FundLens is an interactive mutual-fund analytics application built to explore historical Net Asset Value (NAV), scheme performance, risk indicators, industry trends, and investor transaction patterns.

The project combines data preparation, SQL-based storage, quantitative analysis, and interactive visualizations in one Streamlit dashboard.

## Project objectives

- Explore historical NAV movements across mutual-fund schemes.
- Compare scheme returns and selected risk metrics.
- Review industry-level SIP, AUM, category-flow, and folio trends.
- Examine transaction activity using aggregated demographic and geographic dimensions.
- Present analytical outputs through interactive tables and charts.
- Keep the analysis reproducible through documented data and code workflows.

## Dashboard modules

| Module | Main capabilities |
|---|---|
| Overview | Dataset coverage, NAV snapshot, industry indicators |
| Fund Explorer | Scheme comparison, historical returns, Sharpe ratio, expense ratio |
| Industry Trends | SIP inflows, fund-house AUM, category flows, folio growth |
| Investor Activity | Transaction mix, transaction values, monthly activity |
| Project Information | Project purpose, scope, and methodology |
| About & Methodology | Data coverage, methodology, assumptions, limitations |

All dashboard figures are based on the historical data bundled with the project. The dashboard does not represent live market prices.

## Technology stack

- **Language:** Python
- **Data analysis:** Pandas, NumPy
- **Visualization:** Plotly
- **Dashboard:** Streamlit
- **Database:** SQLite
- **Querying:** SQL
- **Analysis environment:** Jupyter Notebook
- **Supporting analysis:** SciPy and related Python packages

## Data and analytical workflow

1. Load the raw mutual-fund datasets.
2. Validate columns, data types, and date fields.
3. Clean and transform the data for analysis.
4. Store structured records in SQLite.
5. Calculate performance and risk indicators.
6. Explore trends through notebooks, SQL queries, and Python scripts.
7. Present selected results in the Streamlit dashboard.

See [data_dictionary.md](data_dictionary.md) for field definitions and the README files inside each project folder for additional details.

## Repository structure

```text
FundLens-Mutual-Fund-Analytics/
├── .streamlit/       # Streamlit configuration
├── assets/           # Project images and assets
├── dashboard/        # Power BI dashboard file
├── data/
│   ├── raw/          # Input datasets
│   ├── processed/    # Cleaned datasets
│   └── db/           # Local SQLite database
├── docs/             # Project documentation
├── notebooks/        # Step-by-step analysis
├── reports/          # Charts, tables, and report outputs
├── scripts/          # Data and analysis utilities
├── sql/              # Database schema and queries
├── streamlit_app.py  # Main Streamlit application
├── run_pipeline.py   # Data pipeline entry point
├── requirements.txt
└── data_dictionary.md
```

## Run locally

### Requirements

- Python 3.11 or newer
- pip
- Git (optional, for cloning the repository)

### 1. Clone the repository

```bash
git clone https://github.com/Madhum4107/FundLens-Mutual-Fund-Analytics.git
cd FundLens-Mutual-Fund-Analytics
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Start the dashboard

```powershell
python -m streamlit run streamlit_app.py
```

Open the local URL printed in the terminal (normally `http://localhost:8501`).

The dashboard expects the SQLite database at `data/db/bluestock_mf.db` and the supporting CSV files under `data/raw/`. Ensure these required data files are available before starting the application.

## Optional analysis tools

Install notebook dependencies:

```powershell
python -m pip install -r requirements-notebooks.txt
python -m jupyter lab
```

Run individual analysis utilities from the repository root:

```powershell
python scripts\live_nav_fetch.py
python scripts\recommender.py
python scripts\monte_carlo.py
python scripts\portfolio_optimization.py
```

Review each script's documentation and required inputs before running it. The NAV fetch utility retrieves data from a public endpoint and does not automatically rebuild the dashboard database.

## Streamlit deployment

The application can be deployed through [Streamlit Community Cloud](https://share.streamlit.io/).

Before deployment, confirm that the repository contains:

- `streamlit_app.py`
- `requirements.txt`
- The required SQLite database at `data/db/bluestock_mf.db`
- The supporting CSV files used by the dashboard

The database is currently excluded from Git tracking in the local project configuration. Do not publish private or sensitive financial records. Before enabling public deployment, verify that the database and all included datasets are appropriate for public release, then make the required data available through a safe deployment approach.

After the data prerequisites are resolved:

1. Sign in to Streamlit Community Cloud with GitHub.
2. Select **Create app**.
3. Choose this repository and the `main` branch.
4. Set `streamlit_app.py` as the main file.
5. Deploy and test every dashboard module.

**Live dashboard:** Add the deployed application URL here when available.

## Project documentation

- [Data dictionary](data_dictionary.md)
- [Dashboard documentation](dashboard/README.md)
- [Data documentation](data/README.md)
- [Notebook documentation](notebooks/README.md)
- [Reports documentation](reports/README.md)
- [Scripts documentation](scripts/README.md)
- [SQL documentation](sql/README.md)

## Important notes

- The bundled NAV and performance data is historical, not a live quote feed.
- Analytical results depend on the quality, coverage, and definitions of the underlying datasets.
- Simulated outputs and historical performance do not predict future returns.
- This project is for educational and analytical demonstration only; it is not investment advice.
- The project uses historical mutual-fund datasets and selected materials supplied for an internship capstone. The repository maintainer has worked with the data and adapted the dashboard, project packaging, and portfolio presentation. Confirm applicable usage permissions before redistributing source materials.

---

**FundLens — Mutual Fund Intelligence & Analytics Platform**
