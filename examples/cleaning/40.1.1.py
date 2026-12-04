import csv
with open('data/cleaning/train-orders.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
row = rows[3]
print(row['order_id'], repr(row['items']))
