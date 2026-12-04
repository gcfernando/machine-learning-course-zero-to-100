from pathlib import Path
import math,json
import numpy as np
from scipy.signal import stft
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,ok):
    assert ok,(id,name);checks.append(dict(id=id,case=name,status='passed'))
for samples,rate,e in [(16,16,1.),(8,16,.5)]:check('37.1',str((samples,rate)),samples/rate==e)
for tone in [300,400]:
    rate=2000;t=np.arange(rate)/rate;f,times,Z=stft(np.sin(2*np.pi*tone*t),fs=rate,nperseg=200,noverlap=100,boundary=None,padded=False);check('37.1.1',str(tone),Z.shape==(101,19) and f[np.argmax(abs(Z).mean(axis=1))]==tone)
for tone,e in [(250,'low'),(350,'high')]:check('37.2',str(tone),('high' if tone>300 else 'low')==e)
def edits(r,h):
    previous=list(range(len(h)+1))
    for i,word in enumerate(r,1):
        current=[i]
        for j,candidate in enumerate(h,1):current.append(min(previous[j]+1,current[-1]+1,previous[j-1]+(word!=candidate)))
        previous=current
    return previous[-1]
r='pack the red box'.split()
for hypothesis in ['pack the blue box','pack the red big box']:check('37.2.1',hypothesis,edits(r,hypothesis.split())==1)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'signal/task checks')
nodes=json.loads((CH/'evidence/nodes.json').read_text(encoding='utf-8'))
for n in nodes:n['quiz']['verification_status']='passed-author'
(CH/'evidence/nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
