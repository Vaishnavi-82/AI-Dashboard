import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE sales(
    product TEXT,
    amount INTEGER
)
""")

cursor.execute("INSERT INTO sales VALUES ('Laptop',50000)")
cursor.execute("INSERT INTO sales VALUES ('Mobile',20000)")
cursor.execute("INSERT INTO sales VALUES ('Tablet',15000)")

conn.commit()
conn.close()

print("Database created successfully")