from pathlib import Path
import os,runpy,sys,json,hashlib,subprocess
root=Path(__file__).resolve().parents[1]
os.chdir(root)
sys.path.insert(0,str(root))
runpy.run_path('check_cleaning.py',run_name='__main__')
from cleaning import fit,apply
retry=[dict(order_id=k,service='north',items=v) for k,v in [('R1','2'),('R2','7'),('R3','11'),('R4',''),('R2','7'),('R5','bad')]]
contract=fit(retry)
contract.update(known_services=['north','south'],aliases={})
frozen=json.dumps(contract,sort_keys=True)
later=[dict(order_id='U1',service='west',items='88'),dict(order_id='U2',service='north',items='')]
clean,audit=apply(later,contract)
assert [r['items'] for r in clean]==[88,7]
assert clean[0]['high'] and clean[0]['service']=='unknown'
assert clean[1]['filled']
assert audit==[dict(later[0],reason='service_unknown')]
assert json.dumps(contract,sort_keys=True)==frozen
runs=[]
for args,code,expected in [(['fit','data/cleaning/train-orders.csv','--output','outputs/train'],0,'raw=7 clean=5 duplicate=1 quarantined=1 replacement=4'),(['apply','data/cleaning/evaluation-orders.csv','--output','outputs/evaluation'],0,'raw=3 clean=2 duplicate=0 quarantined=1 replacement=4'),(['apply','data/cleaning/not-present.csv'],2,'Cleaning stopped.'),(['apply','data/cleaning/evaluation-orders.csv','--output','outputs/evaluation'],0,'raw=3 clean=2 duplicate=0 quarantined=1 replacement=4')]:
    result=subprocess.run([sys.executable,'cleaning.py']+args,capture_output=True,text=True)
    assert result.returncode==code,(args,result.stderr)
    assert expected in result.stdout+result.stderr
    runs.append(dict(command=['python','cleaning.py']+args,status='passed',stdout=result.stdout,stderr=result.stderr))
report=dict(status='passed',python=sys.version,command='python tools/check_cleaning.py',scope='exact order rows and audit, frozen fit, stock and retry later data, importer and retry, missing path and recovery',runs=runs,check_source_sha256=hashlib.sha256((root/'check_cleaning.py').read_bytes()).hexdigest())
(root/'evidence/cleaning-output.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('PASS stock later retry and four CLI runs including fault recovery')
