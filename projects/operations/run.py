"""Run deterministic schema, retry and delayed-label exercises using SQLite."""
from contextlib import closing
import hashlib
import json
import math
from pathlib import Path
import sqlite3
import tempfile
import time

ROOT=Path(__file__).resolve().parent

def canonical(request):
    if set(request) != {'schema','length'}:
        raise ValueError('schema and length are required')
    if request['schema'] not in ('metres-v1','centimetres-v2'):
        raise ValueError('unknown length schema; restore metres-v1 adapter')
    value=request['length']
    if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value) or value<0:
        raise ValueError('length must be a finite nonnegative number')
    return value / (100 if request['schema']=='centimetres-v2' else 1)

def predict(request,version='approved-1'):
    length=canonical(request)
    return dict(review=length>=1.5,model_version=version,canonical_metres=length)

def process(db,rows,stop_after=None):
    for index,row in enumerate(rows):
        payload=json.dumps(row,sort_keys=True)
        existing=db.execute('SELECT payload FROM ledger WHERE id=?',(row['id'],)).fetchone()
        if existing:
            if existing[0]!=payload:
                raise ValueError('conflicting replay identity')
            continue
        try:
            result=predict(row['request'])
            status='scored'
        except ValueError as error:
            result={'reason':str(error)}
            status='rejected'
        with db:
            db.execute('INSERT INTO ledger VALUES (?,?,?,?)',(row['id'],payload,status,json.dumps(result)))
        if stop_after is not None and index+1==stop_after:
            raise InterruptedError('simulated interruption after committed row')

def reconcile(db,labels,as_of):
    predictions={row[0]:json.loads(row[1]) for row in db.execute("SELECT id,result FROM ledger WHERE status='scored'")}
    received={}
    audit=[]
    for row in labels:
        identity=row['id']
        if identity not in predictions:
            audit.append(dict(id=identity,reason='unmatched'))
        elif row['available_date']>as_of:
            audit.append(dict(id=identity,reason='not_yet_available'))
        elif identity in received:
            if received[identity]!=row['review_needed']:
                raise ValueError('conflicting label')
            audit.append(dict(id=identity,reason='duplicate'))
        else:
            received[identity]=row['review_needed']
    errors=sum(predictions[k]['review']!=v for k,v in received.items())
    pending=sorted(set(predictions)-set(received))
    return dict(as_of=as_of,predictions=len(predictions),labelled=len(received),pending=pending,
        coverage=len(received)/len(predictions),errors=errors,observed_error_rate=errors/len(received),audit=audit)

def main():
    old=predict(dict(schema='metres-v1',length=1))
    new=predict(dict(schema='centimetres-v2',length=100))
    assert old==new
    for bad in [{},{'schema':'inches-v9','length':3}]:
        try:
            predict(bad)
            raise AssertionError('malformed input accepted')
        except ValueError:
            pass
    assert predict(dict(schema='metres-v1',length=1))==old
    rows=[dict(id=f'P{i}',request=dict(schema='metres-v1',length=value)) for i,value in enumerate([0,1,2,3,4,5])]
    rows += [dict(id='R0',request=dict(schema='metres-v1',length=-1)),dict(id='R1',request=dict(schema='unknown',length=1))]
    with tempfile.TemporaryDirectory() as work:
        path=Path(work)/'ledger.sqlite'
        with closing(sqlite3.connect(path)) as db:
            db.execute('CREATE TABLE ledger (id TEXT PRIMARY KEY,payload TEXT NOT NULL,status TEXT NOT NULL,result TEXT NOT NULL)')
            try:
                process(db,rows,stop_after=3)
            except InterruptedError:
                pass
            assert db.execute('SELECT count(*) FROM ledger').fetchone()[0]==3
        # Simulate a fresh process by reopening the persistent database.
        with closing(sqlite3.connect(path)) as db:
            process(db,rows)
            process(db,rows)
            assert dict(db.execute('SELECT status,count(*) FROM ledger GROUP BY status'))==dict(scored=6,rejected=2)
            try:
                process(db,[dict(rows[0],request=dict(schema='metres-v1',length=9))])
                raise AssertionError('conflicting retry accepted')
            except ValueError:
                pass
            labels=[dict(id=f'P{i}',review_needed=i>=2,available_date='2026-01-11') for i in range(4)]
            labels += [dict(labels[0]),dict(id='missing',review_needed=False,available_date='2026-01-11'),dict(id='P4',review_needed=False,available_date='2026-01-12')]
            first=reconcile(db,labels,'2026-01-11')
            second=reconcile(db,labels,'2026-01-12')
            assert first['labelled']==4 and first['pending']==['P4','P5']
            assert second['labelled']==5 and second['pending']==['P5'] and second['errors']==1
            ledger=[dict(id=k,status=s,result=json.loads(r)) for k,s,r in db.execute('SELECT id,status,result FROM ledger ORDER BY id')]
    start=time.perf_counter()
    for _ in range(1000):
        predict(dict(schema='metres-v1',length=1))
    elapsed=time.perf_counter()-start
    # Rollback reactivates the approved version after a candidate contract fails validation.
    active='candidate-2'
    try:
        predict(dict(schema='unknown',length=1),version=active)
    except ValueError:
        active='approved-1'
    assert predict(dict(schema='metres-v1',length=1),version=active)==old
    report=dict(status='passed',source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        schema_equivalence=old,recovery_version=active,ledger=ledger,first_report=first,second_report=second,
        timing=dict(calls=1000,elapsed_seconds=elapsed,scope='in-process, single thread, local machine'),
        checks=['schema_equivalence','unknown_schema_rejected','missing_field_rejected','adapter_recovery',
        'committed_partial_run','persistent_reopen','idempotent_replay','conflicting_replay_rejected','six_predictions_two_rejects',
        'duplicate_label','unmatched_label','late_label','version_rollback'])
    (ROOT/'run.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
