from math import log,exp,cos,pi,isclose
import numpy as np
from pathlib import Path
import json

def main():
    checks={}
    for errors,want in [([2,4],(10,3,2.5)),([1,5],(13,3,2.5))]:
        a=np.array(errors,dtype=float)
        values=(float(np.mean(a*a)),float(np.mean(abs(a))),float(np.mean(np.where(abs(a)<=1,.5*a*a,abs(a)-.5))))
        assert values==want
    checks["regression_losses"]="passed"
    assert np.allclose([-log(.9),-log(.1)],[.1053605157,2.302585093],atol=1e-9)
    assert np.allclose([-log(.75),-log(.25)],[.28768207245,1.38629436112],atol=1e-9)
    assert isclose(log(1+exp(-1)),.3132616875,abs_tol=1e-9)
    assert isclose(log(1+exp(1)),1.3132616875,abs_tol=1e-9)
    assert isclose(log(1+exp(-3)),.04858735157,abs_tol=1e-9)
    checks["probability_and_ranking"]="passed"
    assert isclose(1-.1*(2*(1-3)),1.4)
    assert isclose(2-.25*(2*(2-3)),2.5)
    def sequential(targets):
        weight=0.
        for target in targets:weight-=.1*2*(weight-target)
        return weight
    assert isclose(sequential([1,3]),.76) and isclose(sequential([3,1]),.68)
    assert isclose(3-.1*1-.1*1.9,2.71)
    assert np.allclose([.2*.5*(1+cos(pi*t/4)) for t in [0,2,4]],[.2,.1,0])
    assert np.allclose(np.array([6,8])*min(1,5/10),[3,4])
    checks["updates_schedules_clipping"]="passed"
    assert min(range(3),key=[1,.7,.9].__getitem__)==1
    assert isclose(4-.1*(.5+.1*4)/2,3.955)
    assert isclose(4-.1*.5/2-.1*.4,3.935)
    assert isclose(2-.1*(.5+.2),1.93)
    assert min(range(4),key=[4,2.5,2.8,3].__getitem__)==1
    assert min(range(4),key=[3,2,2,2.1].__getitem__)==1
    assert np.mean([6,9,12])==9 and np.mean([2,4,6])==4
    checks["regularization_and_checkpoint"]="passed"
    assert 3*2*2*4==48 and 4*3*5==60
    assert min({"A":.5,"B":.5,"C":.6},key=lambda k:({"A":.5,"B":.5,"C":.6}[k],k))=="A"
    rates=np.exp(np.random.default_rng(7).uniform(np.log(.01),np.log(.1),100))
    assert np.all((rates>=.01)&(rates<=.1))
    candidates=[("baseline",.9,1),("candidate",.7,5),("large",.65,50)]
    assert min([r for r in candidates if r[2]<=3],key=lambda r:r[1])[0]=="baseline"
    assert min([r for r in candidates if r[2]<=60],key=lambda r:r[1])[0]=="large"
    checks["search_budgets_and_selection"]="passed"
    for w in [1.,2.,3.]:
        eps=1e-5;f=lambda x:(x-3)**2
        numeric=(f(w+eps)-f(w-eps))/(2*eps)
        assert abs(numeric-2*(w-3))<1e-8
    checks["gradient_tolerance"]="passed"
    (Path(__file__).parent/"quiz-checks.json").write_text(json.dumps(checks,indent=2),encoding="utf-8")
    print("PASS",len(checks),"independent optimization task/retry groups")
if __name__=="__main__":
    main()
