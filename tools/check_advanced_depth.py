"""Replay the advanced workshop's worked blocks and changed-input solutions."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TRANSFERS = {
    'penalties': '''assert isclose(shrink(-2,.5,1),-.75)
assert shrink(.4,.5,2)==0
assert isclose(2-.1*(1+.2*2),1.86)
assert isclose(2*(1-.1*.2)-.1,1.86)''',
    'training-changes': '''assert 4/.5==8 and .5*8==4
assert all(isclose(a,b) for a,b in zip([(1-.2)*int(i==0)+.2/2 for i in range(2)],[.9,.1]))
assert min(range(3),key=lambda i:[.4,.3,.35][i])==1''',
    'search-spaces': '''expanded=list(itertools.product([.01,.1,1.],[1,2,3]))
assert len(expanded)==9 and len([c for c in expanded if c[1]<=2])==6
assert [random.Random(1).random()] != [random.Random(2).random()]''',
    'bayesian-search': '''new_ei={c:sum(p*max(.15-h[c],0) for p,h in zip(posterior,curves)) for c in ['B','C']}
assert new_ei['B']==0 and new_ei['C']>0
same=[exp(-.5*((.1-observed)/sigma)**2)]*2
assert all(isclose(v/sum(same),.5) for v in same)''',
    'halving': '''rungs=[(4//(2**i),2**i) for i in range(3)]
assert rungs==[(4,1),(2,2),(1,4)]
assert sum(n*r for n,r in rungs)==12
assert min(late,key=late.get) != min(early,key=early.get)''',
    'population': '''inherited=2.4-.1*2*(2.4-3)
weak=.6-.1*2*(.6-3)
assert isclose(inherited,2.52) and isclose(weak,1.08)''',
    'architecture': '''assert fit(1)(-3)==0 and fit(2)(-3)==3
assert abs(fit(1)(-3)-3)==3 and abs(fit(2)(-3)-3)==0
assert [w for w in errors if w<=0]==[]''',
    'hmm': '''likelihood,path,post=infer(['A','A'])
assert isclose(likelihood,.2984) and path==('H','H')
assert isclose(post[('H','H')],.2688/.2984)
assert isclose(initial['H']*emission['H']['A']*transition['H']['C']*emission['C']['A'],.0144)''',
    'crf': '''changed,prob=conditional([0,1],2)
maximum=max(changed.values())
assert {p for p,s in changed.items() if s==maximum}=={(0,0),(1,1)}
assert min(p for p,s in changed.items() if s==maximum)==(0,0)
assert isclose(sum(prob.values()),1)''',
    'normalizing-flow': '''assert isclose(flow_log_density(1,-2,1),flow_log_density(1,2,1))
try:
    flow_log_density(1,0,1)
except ValueError:
    pass
else:
    raise AssertionError('zero flow scale was accepted')''',
    'flow-score': '''new_clean,new_sigma,new_epsilon=3.,2.,.5
new_noisy=new_clean+new_sigma*new_epsilon
assert new_noisy==4 and -(new_noisy-new_clean)/(new_sigma**2)==-.25
assert 2-(-1)==3 and (1-.25)*(-1)+.25*2==-.25''',
    'gan': '''new_w,new_b,new_theta=-1.,0.,0.
gradient=(sigmoid(new_w*new_theta+new_b)-1)*new_w
updated=new_theta-.1*gradient
assert isclose(gradient,.5) and isclose(updated,-.05)
assert gen_loss(new_w,new_b,updated)<gen_loss(new_w,new_b,new_theta)'''
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    source = (ROOT/'docs/advanced-depth-workshop.md').read_text(encoding='utf-8')
    chunks = re.split(r'<!-- advanced-depth-case: ([a-z-]+) -->', source)
    cases = dict(zip(chunks[1::2], chunks[2::2]))
    assert set(cases) == set(TRANSFERS), 'Workshop and transfer coverage differ'
    results = []
    for key, body in cases.items():
        code = re.search(r'^```python\n(.*?)\n```', body, re.M | re.S)[1]
        expected = re.search(r'Expected output\s*\n```text\n(.*?)\n```', body, re.S)[1]
        assert all(label in body for label in ('**Exercise.**','Worked solution','Fresh retry','Retry solution'))
        with tempfile.TemporaryDirectory(prefix='advanced-depth-') as work:
            script = Path(work)/'case.py'
            script.write_text(code, encoding='utf-8')
            worked = subprocess.run([sys.executable,'-I',str(script)],capture_output=True,timeout=30)
            assert worked.returncode == 0, (key,worked.stderr.decode('utf-8','replace'))
            assert worked.stdout.decode('utf-8').replace('\r\n','\n').strip() == expected.strip(), (key,'output mismatch')
            script.write_text(code+'\n'+TRANSFERS[key]+'\nprint("transfer and retry checks passed")\n',encoding='utf-8')
            transfer = subprocess.run([sys.executable,'-I',str(script)],capture_output=True,timeout=30)
            assert transfer.returncode == 0, (key,transfer.stderr.decode('utf-8','replace'))
            assert transfer.stdout.decode('utf-8').strip().endswith('transfer and retry checks passed')
        results.append(dict(case=key,code_sha256=hashlib.sha256(code.encode()).hexdigest(),
                            worked_stdout=worked.stdout.decode('utf-8').strip(),
                            transfer_stdout=transfer.stdout.decode('utf-8').strip(),status='passed'))
        print('PASS',key)
    report = dict(status='passed',python=sys.version,platform=platform.platform(),cases=len(results),
                  executions=2*len(results),source_sha256=hashlib.sha256(source.encode()).hexdigest(),results=results,
                  scope='Worked calculations and numerical transfer/retry checks; interpretive answers require a reviewer')
    if args.output:
        output = args.output if args.output.is_absolute() else ROOT/args.output
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(len(results),'worked cases and',len(results),'changed-input checks passed')


if __name__ == '__main__':
    main()
