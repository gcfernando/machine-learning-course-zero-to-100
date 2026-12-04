import csv
with open('data/cleaning/import-records.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
print(rows[0]['id'], rows[0]['amount'], rows[0]['region'])
