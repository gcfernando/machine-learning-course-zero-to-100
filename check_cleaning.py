"""Assertions for the immutable curriculum cleaning fixture."""
import csv
import json
from datetime import datetime
from pathlib import Path
from cleaning import read_rows, fit, apply

train=read_rows('data/cleaning/train-orders.csv')
later=read_rows('data/cleaning/evaluation-orders.csv')
contract=fit(train)
assert contract['replacement']==4
frozen=json.dumps(contract,sort_keys=True)
clean,audit=apply(train,contract)
assert len(train)==7 and len(clean)==5
assert [r['reason'] for r in audit]==['duplicate','invalid_count']
assert [r['order_id'] for r in clean]==['A001','A002','A003','A004','A006']
assert clean[2]==dict(order_id='A003',service='standard',items=4,filled=True,high=False)
assert clean[3]['items']==40 and clean[3]['high']
evaluation,review=apply(later,contract)
assert evaluation==[dict(order_id='B001',service='standard',items=100,filled=False,high=True),dict(order_id='B002',service='unknown',items=4,filled=True,high=False)]
assert [(r['order_id'],r['reason']) for r in review]==[('B003','negative_count'),('B002','service_unknown')]
assert review[1]['service']=='Drone'
apply([dict(r,items='999') for r in later],contract)
assert json.dumps(contract,sort_keys=True)==frozen
assert apply(later,contract)==(evaluation,review)
conflict=[dict(order_id='X',service='express',items='2'),dict(order_id='X',service='express',items='3')]
assert [r['reason'] for r in apply(conflict,contract)[1]]==['conflicting_id','conflicting_id']
assert apply([dict(order_id='Z',service='',items='')],contract)[0][0]['service']=='missing'
for values in [[''],['2','3']]:
    try:
        fit([dict(order_id=str(i),service='express',items=v) for i,v in enumerate(values)])
        raise AssertionError('Expected invalid training rule rejection')
    except ValueError:
        pass

def stock_rows(path):
    with open(path,newline='') as stream:
        return [dict(order_id=r['stock_id'],service=r['warehouse'],items=r['quantity']) for r in csv.DictReader(stream)]
stock_train=stock_rows('data/cleaning/stock-train.csv')
stock_contract=fit(stock_train)
stock_contract.update(known_services=['north','south'],aliases={})
assert stock_contract['replacement']==5
stock_clean,stock_review=apply(stock_train,stock_contract)
assert [r['items'] for r in stock_clean]==[3,5,9,5]
assert [r['reason'] for r in stock_review]==['duplicate','invalid_count']
stock_later,stock_audit=apply(stock_rows('data/cleaning/stock-later.csv'),stock_contract)
assert [r['items'] for r in stock_later]==[99,5]
assert stock_later[0]['high'] and stock_later[0]['service']=='unknown'
assert stock_contract['replacement']==5
retry=[dict(order_id=k,service='north',items=v) for k,v in [('R1','2'),('R2','7'),('R3','11'),('R4',''),('R2','7'),('R5','bad')]]
retry_contract=fit(retry)
assert retry_contract['replacement']==7
assert [r['items'] for r in apply(retry,retry_contract)[0]]==[2,7,11,7]
with open('data/cleaning/import-records.csv',newline='') as stream:
    raw=list(csv.DictReader(stream))
accepted,import_review=[],[]
for row in raw:
    if row['source']!='eu-v1':
        import_review.append(dict(row,reason='unknown_format'))
        continue
    try:
        date=datetime.strptime(row['date'],'%d/%m/%Y').date().isoformat()
    except ValueError:
        import_review.append(dict(row,reason='impossible_date'))
        continue
    amount=None if row['amount']=='' else float(row['amount'].replace(',','.'))
    accepted.append(dict(id=row['id'],date=date,amount=amount,region=row['region']))
assert accepted==[dict(id='00123',date='2026-03-02',amount=1.25,region='NA'),dict(id='00124',date='2026-03-05',amount=None,region='SE')]
assert [r['reason'] for r in import_review]==['unknown_format','impossible_date']
assert datetime.strptime('03/04/2026','%m/%d/%Y').date().isoformat()=='2026-03-04'
assert datetime.strptime('12/31/2026','%m/%d/%Y').date().isoformat()=='2026-12-31'
Path('outputs').mkdir(exist_ok=True)
Path('outputs/import-result.json').resolve().write_text(json.dumps(dict(accepted=accepted,review=import_review),indent=2),encoding='utf-8')
print('PASS exact rows, duplicates, conflicts, frozen fit, repeats, stock transfer/retry, declared importer and import retry')

