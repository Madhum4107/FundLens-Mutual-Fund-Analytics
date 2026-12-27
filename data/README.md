# Data

This folder organizes the datasets used by the FundLens analytics workflow.

## Directory structure

```text
data/
├── raw/        # Input and source datasets
├── processed/  # Cleaned and transformed datasets
└── db/         # SQLite database used by the dashboard
```

## Data layers

### raw/

Contains the input CSV files used for mutual-fund scheme, NAV, industry, performance, portfolio, and transaction analysis. Separate NAV files may also be created by the optional data-fetch utility.

Treat raw input files as source data. Do not overwrite them during cleaning or transformation.

### processed/

Contains prepared datasets used by downstream analysis and reporting. Typical preparation steps include date parsing, type conversion, duplicate checks, missing-value handling, and standardized column formats.

### db/

Contains the SQLite database used by the Streamlit application. The dashboard expects:

```text
data/db/bluestock_mf.db
```

The database stores the structured tables queried by the application. It is excluded from Git tracking in the current local configuration; provide it through an appropriate, access-controlled deployment method after verifying that its contents are safe to publish.

## Data handling notes

- Validate data types, date ranges, duplicates, and missing values before analysis.
- Do not publish personal, confidential, or identifiable financial information.
- Keep a clear record of dataset sources, permissions, and update dates.
- Historical data should not be described as live market data unless it has been refreshed and verified.

See the root [data dictionary](../data_dictionary.md) for field definitions and the root project provenance notes for source and usage information.
