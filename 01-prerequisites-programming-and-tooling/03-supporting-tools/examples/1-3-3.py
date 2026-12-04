import sqlite3
connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE trips (van TEXT, parcels INTEGER)")
connection.executemany("INSERT INTO trips VALUES (?, ?)", [("A", 2), ("A", 3), ("B", 4)])
rows = connection.execute("SELECT van, SUM(parcels) FROM trips GROUP BY van ORDER BY van").fetchall()
connection.close()
print(rows)
