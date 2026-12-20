import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5433,
    dbname="postgres",
    user="postgres",
    password="Admin@123"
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