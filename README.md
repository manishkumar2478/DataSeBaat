# DataSeBaat

DataSeBaat is a Python script that connects to a PostgreSQL database and reports
city-level sales totals.

## Features

The script prints:

- Sales totals grouped by city, ordered from highest to lowest.
- The previous calendar month's top-selling city.

## Prerequisites

- Python 3
- PostgreSQL, available on `localhost` port `5433`
- A `postgres` database with a `sales` table containing:
  - `city`
  - `amount`
  - `sale_date`
- The Python PostgreSQL driver:

  ```bash
  pip install psycopg2-binary
  ```

## Database Configuration

Set the database connection through environment variables before running the
script:

```powershell
$env:PGHOST = "localhost"
$env:PGPORT = "5433"
$env:PGDATABASE = "postgres"
$env:PGUSER = "postgres"
$env:PGPASSWORD = "your-password"
python app.py
```

Do not add passwords to `app.py`, this README, or any other tracked file.
Keep local `.env` or environment configuration files out of Git with the
project `.gitignore`.

## Run

From the project directory, run:

```bash
python app.py
```

The script opens a database connection, executes the sales queries, prints the
results, and closes the connection.
