from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from cleaning import read_rows, fit, apply
rows = read_rows('data/cleaning/train-orders.csv')
contract = fit(rows)
clean, audit = apply(rows, contract)
print(len(clean), [r['reason'] for r in audit])
