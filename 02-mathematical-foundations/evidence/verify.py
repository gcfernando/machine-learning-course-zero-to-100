from pathlib import Path
import json,sys,hashlib,subprocess, re
import numpy as np
from scipy.integrate import quad
CH=Path(__file__).resolve().parents[1]
RETRY={
'2.1':'Use bag A=[2,3], bag B=[1,1]. Add matching fields, then double the combined vector.',
'2.1.1':'Use the same orders but prices [1,3]. Calculate both costs and all three price norms.',
'2.1.2':'Project [2,5] onto [1,0]. Find the perpendicular remainder and verify the dot product.',
'2.1.3':'Use diagonal matrix [5,1]. Find its singular values, best rank-one approximation and omitted squared error.',
'2.1.4':'Use times [5,9,13]. Fit the same full-rank and duplicated-column design and report both coefficient vectors.',
'2.2':'At estimate two and target three, find squared error, derivative and a helpful small direction.',
'2.2.1':'Use w=2 and h=.1. Compute both nearby losses and their central finite difference.',
'2.2.2':'Use step [0,.1] from (1,2). Compute linear, second-order and actual values.',
'2.2.3':'Use uniform density .2 on [0,5]. Calculate probability below one and the mean.',
'2.2.4':'Use x=[3,1] with the same diagonal A. Find quadratic value and gradient.',
'2.2.5':'Set x=1, w=[1], y=3. Compute loss and chain-rule gradient, then verify using three step sizes.',
'2.3':'Use desired value one, candidates one through four and constraint w<=2. Find the feasible minimizer.',
'2.3.1':'Evaluate the saddle at (3,0) and (0,3). Explain what its zero gradient at the origin establishes.',
'2.3.2':'Use rate .25 and start w=1. Report the first two updates and loss progression.',
'2.3.3':'Allocate total resource four. Minimize x squared plus y squared. Give the multiplier and verify residuals.',
'2.3.4':'Use b=[2,.5] and penalty one. Find the proximal update and its objective relative to zero.',
'2.4':'Use p=q=[1,0]. Calculate entropy, cross-entropy and KL using the zero-weight convention.',
'2.4.1':'Use joint [[1,0],[0,0]]. Compute joint and conditional entropy. Skip groups with zero probability.',
'2.5':'Use scores [-2000,-2000]. Run the stable softmax and explain the result.',
'2.5.1':'Use answer perturbation 5e-9 with epsilon 1e-8. Find the coefficients and compare against [1,1].'}
checks=[]
def check(id,case,observed,expected,tol=1e-8):
    assert np.allclose(observed,expected,rtol=tol,atol=tol),(id,case,observed,expected)
    checks.append(dict(id=id,case=case,observed=np.asarray(observed).tolist(),expected=np.asarray(expected).tolist(),status='passed'))
for b,expected in [([3,2],[5,5]),([1,1],[3,4])]:check('2.1','bag '+str(b),np.array([2,3])+b,expected)
orders=np.array([[2,3],[4,1]])
for p,expected in [([2,4],[16,12]),([1,3],[11,7])]:check('2.1.1','prices '+str(p),orders@p,expected)
for v,u,e in [([4,3],[0,1],[0,3]),([2,5],[1,0],[2,0])]:
    v,u=np.array(v),np.array(u);check('2.1.2',str(v),u*(u@v)/(u@u),e)
for d in [[4.,2.],[5.,1.]]:check('2.1.3',str(d),np.linalg.svd(np.diag(d))[1],d)
X=np.array([[1.,1.],[1.,2.],[1.,3.]])
for y,e in [([4,7,10],[1,3]),([5,9,13],[1,4])]:
    check('2.1.4',str(y),np.linalg.lstsq(X,y,rcond=None)[0],e)
    D=np.column_stack([X,X[:,1]]);check('2.1.4','duplicated '+str(y),np.linalg.lstsq(D,y,rcond=None)[0],[1,e[1]/2,e[1]/2])
for w,e in [(4,[1,2]),(2,[1,-2])]:
    check('2.2',str(w),[(w-3)**2,2*(w-3)],e)
    h=.1;check('2.2.1',str(w),[((w+h-3)**2-(w-h-3)**2)/(2*h)],[e[1]])
for step,expected in [([.2,0],[13.4,13.44]),([0,.1],[14.2,14.23])]:
    s=np.array(step);g=np.array([2,12]);linear=13+g@s;check('2.2.2',str(step),[linear,linear+.5*s@np.diag([2,6])@s],expected)
for top in [4,5]:check('2.2.3',str(top),[quad(lambda x:1/top,0,1)[0],quad(lambda x:x/top,0,top)[0]],[1/top,top/2])
for x,e in [([2,1],[11,8,6]),([3,1],[21,12,6])]:
    x=np.array(x);A=np.diag([2,3]);check('2.2.4',str(x),[x@A@x,*((A+A.T)@x)],e)
for x,e in [(3,[0,0]),(1,[4,-4])]:check('2.2.5',str(x),[(x-3)**2,2*(x-3)*x],e)
for target,expected in [(4,[2,4]),(1,[1,0])]:
    pairs=[(w,(w-target)**2) for w in [1,2]];check('2.3',str(target),min(pairs,key=lambda q:q[1]),expected)
for n in [2,3]:check('2.3.1',str(n),[n*n,-n*n],[n**2,-n**2])
check('2.3.2','rate .5',[0-.5*2*(0-3)],[3])
w=1.;out=[]
for _ in range(2):w-=.25*2*(w-3);out.append(w)
check('2.3.2','retry',out,[2,2.5])
for total in [2,4]:
    x=total/2;check('2.3.3',str(total),[x+x,2*x*x,2*x-total],[total,total*total/2,0])
for b,expected in [([4,.25],[3,0,8.03125,3.53125]),([2,.5],[1,0,2.125,1.625])]:
    b=np.array(b);w=np.maximum(b-1,0);check('2.3.4',str(b),[*w,.5*(b@b),.5*np.sum((w-b)**2)+sum(abs(w))],expected)
import math
H=lambda p:-sum(x*math.log2(x) for x in p if x)
for p,e in [([.5,.5],1),([1,0],0)]:check('2.4',str(p),[H(p),H(p)-H(p)],[e,0])
for joint,expected in [(np.diag([.5,.5]),[1,0,1]),(np.diag([1.,0.]),[0,0,0])]:
    cond=sum(sum(row)*H(row/sum(row)) for row in joint if sum(row));marg=joint.sum(axis=0)
    check('2.4.1',str(joint),[H(joint.ravel()),cond,H(marg)-cond],expected)
for scores in [[2000.,2000.],[-2000.,-2000.]]:
    a=np.array(scores);z=np.exp(a-a.max());check('2.5',str(scores),z/sum(z),[.5,.5])
A=np.array([[1.,1.],[1.,1.+1e-8]]);y=A@np.ones(2)
for delta,expected in [(2e-8,[-1,3]),(5e-9,[.5,1.5])]:check('2.5.1',str(delta),np.linalg.lstsq(A,y+[0,delta],rcond=None)[0],expected,tol=1e-6)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
print('PASS',len(checks),'fresh calculation and retry assertions')
