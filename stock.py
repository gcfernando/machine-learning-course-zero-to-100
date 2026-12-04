"""CPU stock transfer adapter using the same tested cleaning contract."""
import argparse
import csv
import json
from pathlib import Path
from cleaning import fit, apply, write_csv

def read_stock(path):
    with open(path,newline='',encoding='utf-8') as stream:
        reader=csv.DictReader(stream)
        if reader.fieldnames != ['stock_id','warehouse','quantity']:
            raise ValueError('Required header is stock_id,warehouse,quantity')
        rows=list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError('Every stock row needs three fields')
    return [dict(order_id=r['stock_id'],service=r['warehouse'],items=r['quantity']) for r in rows]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation',choices=['fit','apply','check'])
    parser.add_argument('input',nargs='?')
    parser.add_argument('--contract',default='outputs/stock-contract.json')
    parser.add_argument('--output',default='outputs/stock')
    args=parser.parse_args()
    try:
        path=Path(args.contract).resolve()
        if args.operation=='check':
            saved=path.read_bytes()
            contract=json.loads(saved)
            clean,audit=apply(read_stock('data/cleaning/stock-later.csv'),contract)
            assert [r['items'] for r in clean]==[99,5]
            assert clean[0]['high'] and clean[0]['service']=='unknown'
            assert audit==[dict(order_id='T1',service='west',items='99',reason='service_unknown')]
            assert path.read_bytes()==saved and contract['replacement']==5
            print('PASS stock later counts, flags, raw west audit and unchanged saved replacement')
            return
        if not args.input:
            raise ValueError('Supply the stock CSV path')
        rows=read_stock(args.input)
        if args.operation=='fit':
            contract=fit(rows)
            contract.update(known_services=['north','south'],aliases={})
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(json.dumps(contract,indent=2)+'\n',encoding='utf-8')
        else:
            contract=json.loads(path.read_text(encoding='utf-8'))
        clean,audit=apply(rows,contract)
        result=[dict(stock_id=r['order_id'],warehouse=r['service'],quantity=r['items'],quantity_filled=r['filled'],high=r['high']) for r in clean]
        review=[dict(stock_id=r['order_id'],warehouse=r['service'],quantity=r['items'],reason=r['reason']) for r in audit]
        output=Path(args.output).resolve()
        output.parent.mkdir(parents=True,exist_ok=True)
        write_csv(str(output)+'-clean.csv',result,['stock_id','warehouse','quantity','quantity_filled','high'])
        write_csv(str(output)+'-review.csv',review,['stock_id','warehouse','quantity','reason'])
        print(f'raw={len(rows)} accepted={len(clean)} audit={len(audit)} replacement={contract["replacement"]}')
    except (OSError,ValueError,KeyError,AssertionError) as error:
        parser.exit(2,f'Stock check stopped. {error}\n')

if __name__=='__main__':
    main()
