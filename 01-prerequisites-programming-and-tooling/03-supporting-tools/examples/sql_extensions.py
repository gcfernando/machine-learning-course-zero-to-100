import sqlite3
from pathlib import Path
import tempfile
import pandas as pd
from fastavro import writer, reader

db = sqlite3.connect(":memory:")
db.execute("create table trips (van text, day integer, parcels integer)")
db.executemany("insert into trips values (?,?,?)", [("A",1,2),("A",2,4),("B",1,3)])
db.execute("create table vans (van text primary key, zone text)")
db.executemany("insert into vans values (?,?)",[("A","north"),("B","south")])
sql = "with daily as (select trips.van, day, parcels, zone from trips left join vans on trips.van=vans.van) select van, day, zone, sum(parcels) over (partition by van order by day rows unbounded preceding) as running from daily order by van,day"
print(db.execute(sql).fetchall())
db.close()
rows = [{"van":"A","parcels":2},{"van":"B","parcels":3}]
schema = {"type":"record","name":"Trip","fields":[{"name":"van","type":"string"},{"name":"parcels","type":"long"}]}
with tempfile.TemporaryDirectory() as folder:
    parquet = Path(folder) / "trips.parquet"
    pd.DataFrame(rows).to_parquet(parquet, index=False)
    assert pd.read_parquet(parquet).to_dict("records") == rows
    avro = Path(folder) / "trips.avro"
    with avro.open("wb") as stream:
        writer(stream, schema, rows)
    with avro.open("rb") as stream:
        assert list(reader(stream)) == rows
print("Parquet and Avro round trips match")
