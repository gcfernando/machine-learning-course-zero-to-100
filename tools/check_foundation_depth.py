"""Run the eleven practical depth cases and their independent changed-input checks."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASE_NAMES = {"gram-schmidt", "factors", "spectral", "derivatives", "kkt", "optimizers", "information", "credible", "variational", "smoothing", "accumulation"}

TRANSFER_CHECKS = {
    "smoothing": """
new=np.array([6.,14.,6.,14.])
assert np.mean((new[1:]-10)**2)==16
assert np.mean((smooth(new)[1:]-10)**2)==0
assert smooth(np.array([10.,30.]))[-1]==20
""",
    "accumulation": """
reverse=update([[0],[1,2]])
assert all(abs(a-b)<1e-12 for a,b in zip(reverse,full))
assert (-4-26)/2==-15 and 0-.1*(-15)==1.5
""",

    "credible": """
new=beta(2,6)
left,right=new.ppf([.1,.9])
assert np.isclose(new.mean(),.25) and np.isclose(new.cdf(right)-new.cdf(left),.8)
""",
    "variational": """
for correlation, expected in [(0.,1.),(.6,.64)]:
    mean,variance,divergence=approximate(correlation)
    assert np.allclose(mean,0,atol=1e-6)
    assert np.allclose(variance,[expected,expected],atol=1e-6)
    assert np.isclose(divergence,-.5*np.log(expected),atol=1e-9)
""",

    "gram-schmidt": """
new = np.array([[1.,2.],[1.,2.],[0.,0.]])
assert np.linalg.matrix_rank(new) == 1
assert np.allclose(new @ [-2.,1.], 0)
try:
    basis(new)
except ValueError:
    pass
else:
    raise AssertionError('dependent directions accepted')
""",
    "factors": """
assert np.allclose(np.linalg.solve(A, [6.,5.]), [1.,1.])
new = np.array([[1.,2.],[2.,1.]])
assert np.allclose(np.linalg.eigvalsh(new), [-1.,3.])
try:
    np.linalg.cholesky(new)
except np.linalg.LinAlgError:
    pass
else:
    raise AssertionError('indefinite input accepted')
""",
    "spectral": """
new_beta = np.linalg.pinv(A) @ [6.,12.]
assert np.allclose(new_beta, [3.,3.])
assert np.allclose(A @ [6.,0.], [6.,12.])
assert np.linalg.norm(new_beta)**2 < np.linalg.norm([6.,0.])**2
assert np.array([0.,1.]) @ S @ np.array([0.,1.]) == 0
""",
    "derivatives": """
new = np.array([1.,2.]); grid = np.eye(2)*h
jac = np.column_stack([(outputs(new+s)-outputs(new-s))/(2*h) for s in grid])
grad = np.array([(loss(new+s)-loss(new-s))/(2*h) for s in grid])
assert np.allclose(jac, [[1.,1.],[2.,1.]])
assert np.allclose(grad, [4.,2.])
""",
    "kkt": """
for bound, want_x, want_cost, lam in [(4.,3.,0.,0.), (2.,2.,1.,2.)]:
    fit = minimize(lambda v:(v[0]-3)**2, [0.], jac=lambda v:np.array([2*(v[0]-3)]),
                   bounds=[(None,bound)], method='L-BFGS-B')
    position = float(fit.x[0])
    assert fit.success and np.isclose(position,want_x)
    assert np.isclose(fit.fun,want_cost) and np.isclose(2*(position-3)+lam,0)
    assert np.isclose(lam*(position-bound),0)
""",
    "optimizers": """
changed = np.array([3.,2.]); start = np.zeros(2)
answer = start-np.linalg.solve(np.diag(a),a*(start-changed))
assert np.allclose(answer,[3.,2.])
assert np.allclose(soft(np.array([-4.,.25]),2),[-2,0])
""",
    "information": """
conditional = entropy([.25,.75],base=2)
assert np.isclose(conditional,.8112781244591328)
assert np.isclose(1-conditional,.18872187554086717)
assert np.isclose(1-entropy([.5,.5],base=2),0)
""",
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    document = ROOT / "docs/foundation-depth-workshop.md"
    source = document.read_text(encoding="utf-8-sig")
    chunks = re.split(r"^<!-- foundation-case: ([a-z-]+) -->\s*\n", source, flags=re.M)
    records = []
    for key, body in zip(chunks[1::2], chunks[2::2]):
        code = re.findall(r"^```python\s*\n(.*?)^```\s*$", body, re.M | re.S)
        expected = re.findall(r"^```text\s*\n(.*?)^```\s*$", body, re.M | re.S)
        assert len(code) == len(expected) == 1, key
        assert "**Exercise.**" in body and "<strong>Worked solution</strong>" in body, key
        with tempfile.TemporaryDirectory(prefix="ml-foundation-") as work:
            path = Path(work) / "case.py"
            path.write_text(code[0]+"\n"+TRANSFER_CHECKS[key], encoding="utf-8")
            run = subprocess.run([sys.executable, str(path)], cwd=work, capture_output=True,
                                 text=True, encoding="utf-8", timeout=60)
        passed = run.returncode == 0 and run.stdout.strip() == expected[0].strip()
        records.append(dict(case=key, passed=passed, stdout=run.stdout, stderr=run.stderr,
                            expected=expected[0].strip(), changed_input_solution_checked=passed, code_sha256=hashlib.sha256(code[0].encode()).hexdigest()))
        print("PASS" if passed else "FAIL", key)
    assert len(records) == len(CASE_NAMES) and {r["case"] for r in records} == CASE_NAMES
    result = dict(document="docs/foundation-depth-workshop.md", source_sha256=hashlib.sha256(source.encode()).hexdigest(),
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
