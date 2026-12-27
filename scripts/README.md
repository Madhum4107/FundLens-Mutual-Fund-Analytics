# Python Scripts

This folder contains standalone utilities for data retrieval, fund analysis, reporting, scheduling, and portfolio analytics.

## Available scripts

| Script | Purpose |
|---|---|
| `live_nav_fetch.py` | Retrieve available NAV observations from a public data endpoint |
| `recommender.py` | Rank schemes using selected risk and performance fields |
| `send_email_report.py` | Generate and send an email report using configured credentials |
| `scheduler.py` | Schedule configured data-fetch tasks |
| `monte_carlo.py` | Run a Monte Carlo scenario analysis |
| `portfolio_optimization.py` | Explore portfolio allocations using an optimization routine |

## Run scripts

Run commands from the repository root:

```powershell
python scripts\live_nav_fetch.py
python scripts\recommender.py
python scripts\send_email_report.py
python scripts\scheduler.py
python scripts\monte_carlo.py
python scripts\portfolio_optimization.py
```

Not every script is required to run the Streamlit dashboard.

## Configuration and safety

- Review each script before execution and confirm its input and output paths.
- The email utility requires sender, app-password, and recipient settings supplied through a local environment file.
- Never commit passwords, tokens, or populated environment files.
- The NAV fetch utility depends on the availability and response format of its public endpoint.
- Scheduling behavior depends on the local environment and scheduler process being active.

## Output files

Some scripts write generated CSV or image outputs under the `reports/` folder. Review existing outputs before overwriting them.
