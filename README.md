<div align="center">

# 📊 FundLens
### Mutual Fund Intelligence & Analytics Platform

**Performance Analytics · Industry Trends · Investor Activity**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

**Portfolio adaptation maintained by Madhumitha M**  
[Email](mailto:madhum042007@gmail.com) · [GitHub](https://github.com/Madhum4107) · [LinkedIn](https://www.linkedin.com/in/madhumitha4107/)

</div>

---

## Project overview

FundLens is a mutual-fund analytics platform that brings scheme-level NAV history, fund performance metrics, industry AUM and SIP trends, and investor transaction patterns into one interactive dashboard.

This repository is a **portfolio adaptation and reproducible packaging** of the Bluestock Mutual Fund Analytics internship capstone materials supplied with the project. Original source materials and their attribution are retained; this repository does not claim sole authorship of the original capstone. See [THIRD_PARTY_CREDITS.md](THIRD_PARTY_CREDITS.md).

## Dashboard

The Streamlit dashboard provides:

- **Overview:** dataset coverage, selected-fund NAV snapshot and industry pulse.
- **Fund Explorer:** compare 1-year, 3-year and 5-year returns, Sharpe ratio and expense ratio.
- **Industry Trends:** monthly SIP inflows, fund-house AUM, category flows and folio growth.
- **Investor Activity:** transaction mix, transaction value and monthly activity.
- **About Me:** portfolio maintainer profile, photo, email, LinkedIn and GitHub links.
- **Methodology:** coverage notes and analytical limitations.

All figures are based on the datasets included in this repository. The dashboard does not claim that the bundled data is live.

## Technology

- Python, Pandas and NumPy
- SQLite and SQL
- Streamlit and Plotly
- Jupyter Notebook (optional; install separately for notebook work)
- Requests for the optional public NAV data fetch utility
- SciPy for portfolio and statistical analysis scripts

## Data included

The bundled SQLite database contains the `dim_fund`, `fact_nav`, `fact_transactions`, `fact_performance` and `fact_aum` tables. Supporting CSV datasets are included under `data/raw/`; cleaned outputs and analysis artifacts are retained under `data/processed/` and `reports/`.

The bundled NAV history spans **3 January 2022 to 29 May 2026**. This is a historical project dataset, not a real-time quote feed. Review `data_dictionary.md` for field definitions and `sql/queries.sql` for example analytical queries.

## Run locally (Windows 11)

Use Python 3.11 or newer. Python 3.13 is supported by the project setup, subject to the availability of compatible package wheels for your machine.

1. Extract the ZIP file.
2. Open the extracted `FundLens-Mutual-Fund-Analytics` folder.
3. Double-click `SETUP_AND_RUN_DASHBOARD.bat`.

Or run these commands in PowerShell from the project folder:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

The app opens in your browser at `http://localhost:8501`.

If PowerShell blocks activation, run the setup batch file instead; it does not require the `py` launcher.

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository under your own GitHub account.
2. Upload the contents of this project folder to the repository root (not the enclosing ZIP folder).
3. Confirm that `streamlit_app.py`, `requirements.txt` and `data/db/bluestock_mf.db` are present in the repository.
4. Open [Streamlit Community Cloud](https://share.streamlit.io/), sign in with GitHub and choose **Create app**.
5. Select your repository, branch and `streamlit_app.py` as the main file.
6. Deploy. When deployment succeeds, copy the generated app URL into the Live Demo section of your portfolio.

**No API key or `.env` file is required to run or deploy the dashboard.** The optional email utility requires your own email settings and is not used by the dashboard.

## Optional utilities

### Refresh sample NAV files

```powershell
python scripts\live_nav_fetch.py
```

This requests data from the public `mfapi.in` endpoint and writes separate `*_live.csv` files into `data/raw/`. It does not automatically overwrite the bundled curated CSV files or rebuild the SQLite database.

### Run analysis scripts

```powershell
python scripts\recommender.py
python scripts\monte_carlo.py
python scripts\portfolio_optimization.py
```

Some analysis scripts expect the bundled SQLite database and generated report files. Review each script's docstring before running it.

### Optional email report

Copy `.env.example` to `.env` and fill in your own sender, app password and recipient values. Never commit `.env` to GitHub. The dashboard does not need these settings.

## Repository structure

```text
FundLens-Mutual-Fund-Analytics/
├── .streamlit/
│   └── config.toml
├── data/
│   ├── db/
│   │   └── bluestock_mf.db
│   ├── processed/
│   └── raw/
├── dashboard/
│   └── bluestock_mf_dashboard.pbix
├── docs/
│   ├── Original_Capstone_Final_Report.docx
│   └── Original_PowerBI_Dashboard_Export.pdf
├── notebooks/
├── reports/
├── scripts/
├── sql/
├── streamlit_app.py
├── run_pipeline.py
├── requirements.txt
├── data_dictionary.md
└── README.md
```

## Security and reproducibility notes

- Personal credentials from the supplied archive have been excluded.
- `.env`, virtual environments, Python caches and local editor files are ignored by Git.
- File paths in the NAV fetcher and execution scripts are resolved relative to the project folder.
- The Streamlit app reads the bundled SQLite database using a path relative to `streamlit_app.py`.
- The original ZIP is not modified; this is a separate output folder.

## Important disclaimer

FundLens is an educational analytics and portfolio demonstration project. Historical returns, risk metrics and simulated outputs are not guarantees of future performance and are not investment advice. Verify data provenance, dates and calculations before using any result for a financial decision.

## Attribution

See [THIRD_PARTY_CREDITS.md](THIRD_PARTY_CREDITS.md) for the original project source reference and the scope of this portfolio adaptation.


### Optional: run the Jupyter notebooks

The dashboard setup intentionally skips Jupyter to keep Windows installation shorter and avoid long-path issues. If you want to run the notebooks, install the optional dependencies from the project folder:

```powershell
python -m pip install -r requirements-notebooks.txt
python -m jupyter lab
```
