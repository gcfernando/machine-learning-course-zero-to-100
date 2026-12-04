from pathlib import Path
import math,json,re
import numpy as np
from PIL import Image
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,observed,expected,tol=1e-6):
    assert np.allclose(observed,expected,rtol=tol,atol=tol),(id,name,observed,expected)
    checks.append(dict(id=id,case=name,observed=np.asarray(observed).tolist(),expected=np.asarray(expected).tolist(),status='passed'))
for row,e in [([128,128],[128/255,128/255]),([255,0],[1,0])]:check('21.1',str(row),(np.array(row,dtype=np.uint8).astype(float)/255).tolist(),e)
for box,e in [([1,0,3,2],[1,0,3,2]),([0,0,1,1],[3,0,4,1])]:check('21.2',str(box),[4-box[2],box[1],4-box[0],box[3]],e)
for rgb,e in [([0,0,255],29),([255,255,255],255)]:check('21.2.1',str(rgb),int(np.array(Image.fromarray(np.array([[rgb]],dtype=np.uint8)).convert('L'))[0,0]),e)
for image,e in [([[255,255,0],[255,255,0],[0,0,0]],[0,0,2,2]),([[0,0,0],[0,255,0],[0,0,0]],[1,1,2,2])]:
    rows,cols=np.where(np.array(image)>127);check('21.3',str(image),[cols.min(),rows.min(),cols.max()+1,rows.max()+1],e)
for image,t,e in [([[0,255],[0,255]],127,1),([[128,128],[128,128]],127,1)]:check('21.3.1',str(image),int(np.array(image).mean()>t),e)
def iou(a,b):
    inter=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]));area=lambda x:(x[2]-x[0])*(x[3]-x[1]);return inter/(area(a)+area(b)-inter)
for b,e in [([0,0,1,1],.25),([2,2,4,4],0)]:check('21.3.2',str(b),iou([0,0,2,2],b),e)
t=np.array([[1,1],[1,0]],bool)
for p,e in [(t,[1,1]),(np.zeros((2,2),bool),[0,0])]:
    inter=np.logical_and(t,p).sum();union=np.logical_or(t,p).sum();check('21.3.3',str(p),[inter/union,2*inter/(t.sum()+p.sum())],e)
check('21.3.4','6,8',math.dist([6,8],[0,0]),10);check('21.3.4','1,1',math.dist([1,1],[1,4]),3)
check('21.3.5','scene overlap',int(bool({'A','B'}&{'B','C'})),1);check('21.3.5','macro',[np.mean([.8,.4]),min([.8,.4])],[.6,.4])
check('21.4','phase1',list(range(8))[1::2],[1,3,5,7]);check('21.4','stride3',list(range(8))[::3],[0,3,6])
for flow,camera,e in [([3,0],[1,0],[4,0]),([0,2],[0,1],[0,2])]:check('21.4.1',str(camera),(np.array(flow)-camera)/.5,e)
for x,e in [([0,1],[0,1]),([1,1],[1/math.sqrt(2)]*2)]:check('21.5',str(x),np.array(x)/np.linalg.norm(x),e)
for p in [64,255]:
    normalized=p/255;quant=np.clip(round(normalized/(1/255)),0,255);check('21.6',str(p),[quant,quant/255],[p,normalized])
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'task/retry geometry and metric checks')
nodes=json.loads((CH/'evidence/nodes.json').read_text(encoding='utf-8'))
for n in nodes:n['quiz']['verification_status']='passed-author'
(CH/'evidence/nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
for p in CH.rglob('*.md'):
    for link in re.findall(r'\]\(([^ )]+)\)',p.read_text(encoding='utf-8-sig')):
        if '://' not in link:assert (p.parent/link.split('#')[0]).exists(),(p,link)
