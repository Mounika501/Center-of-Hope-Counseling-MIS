import mysql.connector
import config

conn = mysql.connector.connect(host=config.DB_HOST, user=config.DB_USER,
                               password=config.DB_PASSWORD, database=config.DB_NAME)
cur = conn.cursor()
with open("sql/schema.sql", encoding="utf-8") as f:
    lines = [l for l in f if not l.lstrip().startswith("#")]
for stmt in "".join(lines).split(";"):
    stmt = stmt.strip()
    if stmt:
        cur.execute(stmt)
        if cur.with_rows:
            cur.fetchall()
conn.commit()
conn.close()
print("Schema and sample data loaded.")