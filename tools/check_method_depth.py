"""Run the six classical method cases and their independent changed-input checks."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASE_NAMES = {"clusters", "decomposition", "adaptive", "resampling", "weighted-risk", "neighbors"}
TRANSFER_CHECKS = {
    "resampling": """
assert np.allclose(interpolate(point,neighbor,.75),[3.,5.])
try:
    interpolate(point,neighbor,1.1)
except ValueError:
    pass
else:
    raise AssertionError('out-of-segment interpolation accepted')
""",
    "weighted-risk": """
assert np.allclose(probabilities(np.array([0]*4+[1]*2)),[1/3,.5],atol=1e-6)
new={0:2*4,1:6*1}
assert new=={0:8,1:6} and min(new,key=new.get)==1
""",
    "neighbors": """
assert np.isclose(model.predict([[1.]])[0],3.)
assert set(model.kneighbors([[1.]])[1][0])=={0,1}
""",

    "clusters": """
extended = np.vstack([X, [[20.]]])
for model in [HDBSCAN(min_cluster_size=3,min_samples=2),
              OPTICS(min_samples=3,max_eps=.5,cluster_method='dbscan',eps=.5)]:
    groups=model.fit_predict(extended)
    assert groups[-1] == -1 and len(set(groups)-{-1}) == 2
""",
    "decomposition": """
pca = PCA(n_components=1).fit([[-1.,0.],[0.,0.],[1.,0.]])
restored = pca.inverse_transform(pca.transform([[0.,2.]]))
assert np.allclose(restored,[[0.,0.]]) and np.isclose(np.sum((restored-[0.,2.])**2),4)
try:
    NMF(n_components=1,init='random',random_state=23).fit([[-1.,2.],[1.,2.]])
except ValueError:
    pass
else:
    raise AssertionError('NMF accepted negative input')
""",
    "adaptive": """
import torch
constructors = {
    'SGD':lambda p:torch.optim.SGD([p],lr=.1,foreach=False),
    'momentum':lambda p:torch.optim.SGD([p],lr=.1,momentum=.9,foreach=False),
    'Nesterov':lambda p:torch.optim.SGD([p],lr=.1,momentum=.9,nesterov=True,foreach=False),
    'AdaGrad':lambda p:torch.optim.Adagrad([p],lr=.1,eps=1e-10,foreach=False),
    'RMSProp':lambda p:torch.optim.RMSprop([p],lr=.1,alpha=.9,eps=1e-8,foreach=False),
    'Adam':lambda p:torch.optim.Adam([p],lr=.1,betas=(.9,.99),eps=1e-8,foreach=False),
    'AdamW':lambda p:torch.optim.AdamW([p],lr=.1,betas=(.9,.99),eps=1e-8,weight_decay=.1,foreach=False),
}
for method, constructor in constructors.items():
    parameter = torch.tensor(1.,dtype=torch.float64,requires_grad=True)
    optimizer = constructor(parameter)
    observed=[]
    for gradient in [1.,-1.]:
        parameter.grad=torch.tensor(gradient,dtype=torch.float64)
        optimizer.step()
        observed.append(parameter.item())
    assert all(abs(a-b)<1e-12 for a,b in zip(observed,trace(method))), (method,observed)
    zeros=trace(method,(0.,0.))
    target=[.99,.9801] if method=='AdamW' else [1.,1.]
    assert all(abs(a-b)<1e-12 for a,b in zip(zeros,target))
""",
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    document = ROOT / "docs/classical-method-depth-workshop.md"
    source = document.read_text(encoding="utf-8-sig")
    chunks = re.split(r"^<!-- method-case: ([a-z-]+) -->\s*\n", source, flags=re.M)
    records = []
    for key, body in zip(chunks[1::2], chunks[2::2]):
        code = re.findall(r"^```python\s*\n(.*?)^```\s*$", body, re.M | re.S)
        expected = re.findall(r"^```text\s*\n(.*?)^```\s*$", body, re.M | re.S)
        assert len(code) == len(expected) == 1, key
        assert "**Exercise.**" in body and "<strong>Worked solution</strong>" in body, key
        with tempfile.TemporaryDirectory(prefix="ml-method-") as work:
            path = Path(work) / "case.py"
            path.write_text(code[0]+"\n"+TRANSFER_CHECKS[key], encoding="utf-8")
            run = subprocess.run([sys.executable, str(path)], cwd=work, capture_output=True,
                                 text=True, encoding="utf-8", timeout=60)
        passed = run.returncode == 0 and run.stdout.strip() == expected[0].strip()
        records.append(dict(case=key, passed=passed, stdout=run.stdout, stderr=run.stderr,
                            expected=expected[0].strip(), changed_input_solution_checked=passed, code_sha256=hashlib.sha256(code[0].encode()).hexdigest()))
        print("PASS" if passed else "FAIL", key)
    assert len(records) == len(CASE_NAMES) and {r["case"] for r in records} == CASE_NAMES
    result = dict(document="docs/classical-method-depth-workshop.md", source_sha256=hashlib.sha256(source.encode()).hexdigest(),
                  interpreter=sys.executable, results=records, passed=all(row["passed"] for row in records))
    if args.output:
        output = args.output if args.output.is_absolute() else ROOT / args.output
        output.parent.mkdir(exist_ok=True, parents=True)
        output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    if not result["passed"]:
        print(json.dumps(result, indent=2))
        raise SystemExit(1)

if __name__ == "__main__":
    main()
