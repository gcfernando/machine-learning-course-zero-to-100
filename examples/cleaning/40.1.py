import csv
with open('data/cleaning/train-orders.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
print(len(rows))
