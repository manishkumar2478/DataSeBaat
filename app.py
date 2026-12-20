import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)

password = os.getenv("PGPASSWORD")
if not password:
    raise SystemExit(
        "Missing PGPASSWORD environment variable. Set it before running app.py."
    )

conn = psycopg2.connect(
    host=os.getenv("PGHOST", "localhost"),
    port=int(os.getenv("PGPORT", "5433")),
    dbname=os.getenv("PGDATABASE", "postgres"),
    user=os.getenv("PGUSER", "postgres"),
    password=os.getenv("PGPASSWORD")
)
cur = conn.cursor()
cur.execute("SELECT city, SUM(amount) FROM sales GROUP BY city ORDER BY 2 DESC")
for row in cur.fetchall():
    print(row)

cur.execute("SELECT city, SUM(amount) FROM sales GROUP BY city ORDER BY 2 DESC")
print(cur.fetchall())

cur.execute("""
SELECT city, SUM(amount) AS total
FROM sales
WHERE sale_date >= date_trunc('month', CURRENT_DATE) - interval '1 month'
  AND sale_date < date_trunc('month', CURRENT_DATE)
GROUP BY city
ORDER BY total DESC
LIMIT 1
""")
print(cur.fetchall())
conn.close()