"""Independent numerical cross-checks of the advanced workshop's model examples."""
from contextlib import redirect_stdout
import io
from itertools import product
from math import exp, isclose
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
body = (root/"docs/advanced-depth-workshop.md").read_text(encoding="utf-8-sig")
units = re.split(r"<!-- advanced-depth-case: ([\w-]+) -->", body)
examples = {}
for key, unit in zip(units[1::2], units[2::2]):
    program = re.search(r"^```python\n(.*?)\n```", unit, re.S|re.M)[1]
    examples[key] = {}
    with redirect_stdout(io.StringIO()):
        exec(compile(program,key,"exec"), examples[key])

# Compare exhaustive enumeration with the forward recursion for every binary
# observation sequence up to length four. Sum probabilities across outcomes too.
model = examples["hmm"]
for length in range(1,5):
    mass = 0.
    for observations in product("AB",repeat=length):
        state = {k:p*model["emission"][k][observations[0]] for k,p in model["initial"].items()}
        for symbol in observations[1:]:
            state = {k:sum(state[prior]*model["transition"][prior][k] for prior in state)*model["emission"][k][symbol] for k in state}
        observed,_,posterior = model["infer"](observations)
        assert isclose(sum(state.values()),observed)
        assert isclose(sum(posterior.values()),1.)
        mass += observed
    assert isclose(mass,1.)

# Numerical integration tests support the absolute-Jacobian correction,
# including decreasing transforms, independently of the displayed center value.
density = examples["normalizing-flow"]["flow_log_density"]
for a,b in [(2.,3.),(-.5,-1.),(3.,0.)]:
    h=.005*abs(a)
    low=b-8*abs(a)
    area=sum(exp(density(low+(i+.5)*h,a,b))*h for i in range(3200))
    assert isclose(area,1.,abs_tol=1e-10)

gen = examples["gan"]["gen_loss"]
for w,b,theta in [(.5,.2,-.8),(-1.2,.3,.5),(0.,1.,-.1)]:
    numerical=(gen(w,b,theta+1e-5)-gen(w,b,theta-1e-5))/2e-5
    target=(1/(1+exp(-(w*theta+b)))-1)*w
    assert isclose(numerical,target,abs_tol=1e-9)
print("PASS 30 sequence likelihoods, three integrated densities and three generator gradients")
