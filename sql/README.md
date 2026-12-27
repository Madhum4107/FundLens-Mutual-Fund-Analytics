# SQL Resources

This folder contains the SQL definitions and analytical queries used by the FundLens data workflow.

## Files

- `schema.sql` — database table definitions and relational structure.
- `queries.sql` — examples of analytical queries for mutual-fund and transaction datasets.

## Schema workflow

The schema file defines the database structures used to organize fund, date, NAV, transaction, performance, and industry records. Review the actual definitions in `schema.sql` before creating or modifying the database.

## Query topics

The query collection demonstrates SQL operations such as:

- Joins across related datasets
- Aggregations and grouped summaries
- Common Table Expressions (CTEs)
- Window functions
- Time-based comparisons
- Fund-house and category-level analysis
- Transaction summaries

## Run queries

Use a SQLite client or Python's `sqlite3` module to open the project database and execute the required statements.

Example:

```python
import sqlite3

connection = sqlite3.connect("data/db/bluestock_mf.db")
result = connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
print(result.fetchall())
connection.close()
```

Check table and column names against the current database before running a query. The database file is excluded from Git tracking in the current local configuration and must be supplied separately for local execution or deployment.
