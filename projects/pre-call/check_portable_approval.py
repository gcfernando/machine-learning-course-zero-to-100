"""Reject material refits and unknown approvals without changing the shipped artifact."""
import copy
import json
from pathlib import Path
import tempfile
from portable_approval import verify_candidate, TRUSTED_SHA256

root=Path(__file__).resolve().parent
artifact=root/'evidence/approved-model.json'
digest=root/'evidence/approved-digest.txt'
before=artifact.read_bytes(); original=json.loads(before)
verify_candidate(original,artifact,digest)
cases=[]
for label,change in [
    ('material coefficient', lambda c:c['coefficients'].__setitem__(0,c['coefficients'][0]+1e-6)),
    ('category order', lambda c:c['categories'].reverse()),
    ('policy threshold', lambda c:c.__setitem__('threshold',0.2)),
    ('nonfinite parameter', lambda c:c.__setitem__('intercept',float('nan'))),
    ('unknown key', lambda c:c.__setitem__('unknown',1))]:
    candidate=copy.deepcopy(original); change(candidate)
    try:verify_candidate(candidate,artifact,digest)
    except ValueError:cases.append(label)
    else:raise AssertionError(label)
with tempfile.TemporaryDirectory() as name:
    folder=Path(name); unknown=folder/'approved.json'; recorded=folder/'digest.txt'
    unknown.write_bytes(before+b' ');recorded.write_text(TRUSTED_SHA256,encoding='ascii')
    try:verify_candidate(original,unknown,recorded)
    except ValueError:cases.append('unknown bytes despite identical parsed parameters')
    else:raise AssertionError('unknown approved bytes accepted')
    unknown.write_bytes(before);recorded.write_text('0'*64,encoding='ascii')
    try:verify_candidate(original,unknown,recorded)
    except ValueError:cases.append('changed recorded trust anchor')
    else:raise AssertionError('unknown trust anchor accepted')
assert artifact.read_bytes()==before
report=dict(status='passed',cases=cases,approved_bytes_preserved=True)
(root/'evidence/refit-negative-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print('PASS',len(cases),'refit/approval rejection cases; approved bytes preserved')
