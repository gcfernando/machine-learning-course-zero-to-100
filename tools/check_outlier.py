from pathlib import Path
import sys,json,hashlib,subprocess
from statistics import mean,median,pstdev,quantiles
root=Path(__file__).resolve().parents[1]
# Verify worked values and independent quiz/retry values against calculations.
assert abs(mean([abs(y-mean([10,12,14,16,18,40])) for y in [14,16,40]])-85/9)<1e-10
for sample in [[2,4,6,40],[3,5,7,41]]:
    m=median(sample);mad=median([abs(x-m) for x in sample]);a,_,b=quantiles(sample,method='inclusive')
    assert abs((sample[-1]-mean(sample))/pstdev(sample))<3
    assert .6745*(sample[-1]-m)/mad>3.5
    assert sample[-1]>b+1.5*(b-a)
from sklearn.ensemble import IsolationForest
detector=IsolationForest(random_state=7,n_estimators=100,contamination=.1).fit([[10],[12],[14],[16],[18]])
assert detector.predict([[12],[50]]).tolist()==[1,-1]
assert detector.predict([[16],[60]]).tolist()==[1,-1]
assert [round(mean([abs(y-p) for y in [4,6,40]]),6) for p in [12,8,6]]==[14,12.666667,12]
report={'status':'passed','python':sys.version,'scripts':{},'quiz_checks':['7.4.1.2 task and translated retry','7.4.1.3 task and retry','7.4.3 development comparison and zero-spread handling']}
for name in ['7.4.1.2','7.4.1.3','7.4.3-comparison']:
    path=root/'examples/cleaning'/f'{name}.py'
    result=subprocess.run([sys.executable,str(path)],capture_output=True,text=True,check=True)
    report['scripts'][name]={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'stdout':result.stdout}
(root/'evidence/outlier-extensions.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
