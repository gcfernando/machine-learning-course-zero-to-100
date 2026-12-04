# 🧮 Foundation depth workshop

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** Which numerical check would reveal a basis or matrix factorization error? Use [the data in lesson 2](../02-mathematical-foundations/README.md#lesson-2-step-4) and [its worked reasoning](../02-mathematical-foundations/README.md#lesson-2-step-5) to make a prediction. After the lab, [trace the application response](../02-mathematical-foundations/README.md#lesson-2-step-7) and [try the lesson exercise](../02-mathematical-foundations/README.md#lesson-2-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

> [!NOTE]
> These worked cases extend the compact definitions in Chapters 02 and 14. Complete the [math bridge](../33-math-bridge/README.md), [linear algebra](../02-mathematical-foundations/01-linear-algebra/README.md) and [calculus](../02-mathematical-foundations/02-calculus/README.md) before the related case. Each program is self-contained and uses the course NumPy/SciPy environment. The microbatch case also needs the [CPU PyTorch setup](../18-deep-learning/README.md). All fixtures are original teaching examples.

Save a Python block to a personal file and run it using the core interpreter. Predict the displayed result first. For the exercise, change only its named inputs and explain the result before opening the solution. Run `python tools/check_foundation_depth.py` from the course root to verify all worked blocks against their shown outputs.

<a id="foundation-gram-schmidt"></a>

## Build and check an orthonormal basis

<!-- foundation-case: gram-schmidt -->

Two feature directions [1,1,0] and [1,0,1] are independent. Normalize the first direction to obtain q1. Remove q1's projection from the second direction, then normalize the remainder to obtain q2. The dot product q1·q2 should be zero. Their two-dimensional span does not fill three-dimensional space. A vector perpendicular to both is in the left null space of the column matrix. Reject a zero remainder before normalization because it indicates dependence.

```python
import numpy as np

def basis(columns):
    result = []
    for vector in np.array(columns, dtype=float).T:
        remainder = vector.copy()
        for direction in result:
            remainder -= direction * (direction @ remainder)
        length = np.linalg.norm(remainder)
        if length < 1e-12:
            raise ValueError("dependent columns")
        result.append(remainder / length)
    return np.column_stack(result)

A = np.array([[1., 1.], [1., 0.], [0., 1.]])
Q = basis(A)
assert np.allclose(Q.T @ Q, np.eye(2), atol=1e-12)
assert np.allclose(Q @ Q.T @ A, A)
normal = np.array([1., -1., -1.])
assert np.allclose(A.T @ normal, 0)
assert np.linalg.matrix_rank(A) == 2
print("basis dimension", Q.shape[1], "perpendicular", True)
```

Expected output

```text
basis dimension 2 perpendicular True
```

> [!TIP]
> **Exercise.** Replace the second column by [2,2,0]. Find the rank and a nonzero vector in the column null space. Should the routine return two basis directions?

<details><summary><strong>Worked solution</strong></summary>

The second column is twice the first, so rank is one. Coefficients [-2,1] map to the zero vector. Its second projection remainder is zero, so the routine raises `ValueError`. A one-direction basis spans this column space. A basis must be independent as well as spanning.

</details>

The simple algorithm makes the projections visible. Production solvers generally use more numerically stable QR methods for nearly dependent data. [NumPy QR interface](https://numpy.org/doc/2.2/reference/generated/numpy.linalg.qr.html)

<a id="foundation-factors"></a>

## Reconstruct LU, QR and Cholesky factors

<!-- foundation-case: factors -->

A factorization replaces a matrix by simpler maps whose product reconstructs it. SciPy's LU convention is A = P L U. Q has orthonormal columns in reduced QR, while R is upper triangular. Cholesky requires a Hermitian positive-definite input, which here is a real symmetric positive-definite matrix. Check symmetry explicitly because the routine uses one triangle. These decompositions support solves and residual checks.

```python
import numpy as np
from scipy.linalg import lu
A = np.array([[4., 2.], [2., 3.]])
P, L, U = lu(A)
Q, R = np.linalg.qr(A)
C = np.linalg.cholesky(A)
assert np.allclose(P @ L @ U, A)
assert np.allclose(Q @ R, A)
assert np.allclose(Q.T @ Q, np.eye(2))
assert np.allclose(A, A.T) and np.allclose(C @ C.T, A)
b = np.array([8., 7.])
first = np.linalg.solve(C, b)
x = np.linalg.solve(C.T, first)
assert np.allclose(A @ x, b)
print("LU QR Cholesky reconstruction", True)
print("solution", np.round(x, 6).tolist())
```

Expected output

```text
LU QR Cholesky reconstruction True
solution [1.25, 1.5]
```

> [!TIP]
> **Exercise.** Keep A fixed and change b to [6,5]. Calculate the solution and residual. Next replace A by [[1,2],[2,1]]. Which factorization's stated positive-definite requirement fails?

<details><summary><strong>Worked solution</strong></summary>

The solution is [1,1], with residual [0,0]. The replacement has eigenvalues three and minus one. Cholesky's positive-definite requirement fails. LU and QR can still factor this nonsingular matrix. A successful factorization must satisfy its own assumptions and reconstruction contract.

</details>

The LU permutation ordering and the Cholesky triangle convention are documented by their libraries. [SciPy LU](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.lu.html) · [NumPy Cholesky](https://numpy.org/doc/2.2/reference/generated/numpy.linalg.cholesky.html)

<a id="foundation-spectral"></a>

## Relate rank, a pseudoinverse and spectral diagnostics

<!-- foundation-case: spectral -->

For A = [[1,1],[2,2]], the columns are identical. Its determinant is zero, rank is one and [1,-1] is in its null space. The equations Aβ=[2,4] have many solutions. The Moore–Penrose pseudoinverse chooses [1,1], the exact solution with minimum Euclidean norm. Determinants apply to square matrices, while singular values and rank apply to rectangular ones too. The trace of a square matrix equals the sum of its eigenvalues with multiplicity.

```python
import numpy as np
A = np.array([[1., 1.], [2., 2.]])
y = np.array([2., 4.])
beta = np.linalg.pinv(A) @ y
assert np.linalg.matrix_rank(A) == 1
assert np.allclose(A @ np.array([1., -1.]), 0)
assert np.allclose(A @ beta, y) and np.allclose(beta, [1, 1])
assert np.isclose(np.linalg.det(A), 0)
assert np.isclose(np.trace(A), np.linalg.eigvals(A).sum())
S = np.array([[2., 0.], [0., 0.]])
assert np.all(np.linalg.eigvalsh(S) >= 0)
print("rank", np.linalg.matrix_rank(A), "minimum norm", np.round(beta, 6).tolist())
print("semidefinite", True, "definite", False)
```

Expected output

```text
rank 1 minimum norm [1.0, 1.0]
semidefinite True definite False
```

> [!TIP]
> **Exercise.** Change y to [6,12]. Give the minimum-norm coefficients and another exact solution. For S, give a nonzero vector with zero quadratic form.

<details><summary><strong>Worked solution</strong></summary>

The coefficients must sum to six. The minimum-norm choice is [3,3]. Another exact solution is [6,0], whose squared norm 36 exceeds 18. Vector [0,1] gives zero for vᵀSv, establishing that S is semidefinite and fails strict positive definiteness.

</details>

Choose a pseudoinverse cutoff with the scale and measurement precision in mind; numerical rank is tolerance-dependent. [NumPy pseudoinverse](https://numpy.org/doc/2.2/reference/generated/numpy.linalg.pinv.html)

<a id="foundation-derivatives"></a>

## Check a Jacobian, a directional derivative and a reverse pass

<!-- foundation-case: derivatives -->

For f(a,b) = [a+b, ab], each row of the Jacobian contains one output's partial derivatives. At (2,3) the Jacobian is [[1,1],[3,2]]. For scalar loss L = (ab−1)², the intermediate z = ab receives derivative 2(z−1). Multiplying by the local derivatives dz/da=b and dz/db=a gives gradient [30,20]. Its dot product with a unit direction gives that direction's first-order sensitivity. Centered finite differences independently check these derivatives at a suitable step size.

```python
import numpy as np
point = np.array([2., 3.])
def outputs(x):
    return np.array([x[0] + x[1], x[0] * x[1]])
def loss(x):
    return (x[0]*x[1] - 1)**2
h = 1e-5
steps = np.eye(2) * h
J = np.column_stack([(outputs(point+s)-outputs(point-s))/(2*h) for s in steps])
finite = np.array([(loss(point+s)-loss(point-s))/(2*h) for s in steps])
z = point[0] * point[1]
reverse = 2*(z-1)*np.array([point[1], point[0]])
direction = np.array([0., 1.])
assert np.allclose(J, [[1, 1], [3, 2]])
assert np.allclose(finite, reverse, atol=1e-7)
assert np.isclose(reverse @ direction, 20)
print("Jacobian", np.round(J, 6).tolist())
print("gradient", reverse.tolist(), "directional", float(reverse @ direction))
```

Expected output

```text
Jacobian [[1.0, 1.0], [3.0, 2.0]]
gradient [30.0, 20.0] directional 20.0
```

> [!TIP]
> **Exercise.** Use point (1,2). Calculate J, L's gradient and its derivative in the first-coordinate direction. Explain why reverse mode multiplies by both the upstream derivative and the local derivative.

<details><summary><strong>Worked solution</strong></summary>

J is [[1,1],[2,1]]. z is two, so the upstream derivative is two. Multiplying it by [2,1] gives gradient [4,2]. The first-coordinate directional derivative is four. Omitting either derivative breaks the chain rule. Tiny finite-difference steps can increase cancellation error, so try nearby step sizes and a declared tolerance.

</details>

The derivative arithmetic is fully expanded here. The original [matrix calculus lesson](../02-mathematical-foundations/02-calculus/04-matrix-calculus-and-automatic-differentiation.md) links the independent automatic-differentiation implementation.

<a id="foundation-kkt"></a>

## Verify an active inequality and its dual bound

<!-- foundation-case: kkt -->

Minimize (x−3)² with x≤1. The feasible point closest to three is x=1 with cost four. Write L(x,λ)=(x−3)²+λ(x−1), λ≥0. Minimizing over x gives x=3−λ/2 and dual function g(λ)=2λ−λ²/4. The maximizing λ is four, with g(4)=4. At that pair, feasibility, nonnegative multiplier, zero stationarity residual and complementary slackness all hold. Equality of primal cost and dual bound certifies this convex fixture.

```python
import numpy as np
from scipy.optimize import minimize
result = minimize(lambda v: (v[0]-3)**2, np.array([0.]),
                  jac=lambda v: np.array([2*(v[0]-3)]),
                  bounds=[(None, 1.)], method="L-BFGS-B")
x, multiplier = float(result.x[0]), 4.
primal = (x-3)**2
dual = 2*multiplier-multiplier**2/4
assert result.success and np.isclose(x, 1)
assert x <= 1+1e-12 and multiplier >= 0
assert np.isclose(2*(x-3)+multiplier, 0)
assert np.isclose(multiplier*(x-1), 0)
assert np.isclose(primal, dual)
print("x", round(x, 6), "multiplier", multiplier, "duality gap", round(primal-dual, 12))
```

Expected output

```text
x 1.0 multiplier 4.0 duality gap 0.0
```

> [!TIP]
> **Exercise.** Replace the constraint by x≤4. Find the primal minimizer and multiplier. Explain why the bound is inactive. Then use x≤2 and calculate its cost and multiplier.

<details><summary><strong>Worked solution</strong></summary>

For x≤4, x=3 is feasible with cost zero and λ=0. The slack is −1, so complementary slackness requires the zero multiplier. For x≤2, the optimum is two, cost one and λ=2. Stationarity gives 2(2−3)+2=0. Both examples satisfy the convex assumptions; KKT claims for arbitrary nonconvex problems need additional qualifications.

</details>

The scalar derivation above supplies the certificate. For the general convex framework see the source's sections on dual functions and optimality conditions. [Boyd and Vandenberghe, Convex Optimization, Chapter 5](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf)

<a id="foundation-optimizers"></a>

## Compare curvature, coordinate and proximal steps

<!-- foundation-case: optimizers -->

For f(w)=½Σ aⱼ(wⱼ−bⱼ)², the gradient is a·(w−b) and Hessian is diagonal a. Newton solves the curvature system for its step and reaches b in one exact update. A gradient method uses a shared step size and its stability depends on the largest curvature. Coordinate descent exactly minimizes one coordinate at a time for this separable fixture. BFGS estimates curvature from successive updates. An L1 penalty introduces a corner; its proximal update applies soft thresholding.

```python
import numpy as np
from scipy.optimize import minimize
a = np.array([1., 4.]); b = np.array([2., -1.]); w = np.zeros(2)
def value(x): return float(.5*np.sum(a*(x-b)**2))
def gradient(x): return a*(x-b)
newton = w - np.linalg.solve(np.diag(a), gradient(w))
coordinate = w.copy()
for j in range(2):
    coordinate[j] -= gradient(coordinate)[j]/a[j]
bfgs = minimize(value, w, jac=gradient, method="BFGS", options={"gtol": 1e-9})
assert np.allclose(newton, b) and np.allclose(coordinate, b)
assert bfgs.success and np.linalg.norm(gradient(bfgs.x)) < 1e-8
soft = lambda v, strength: np.sign(v)*np.maximum(np.abs(v)-strength, 0)
prox = soft(np.array([3., -.5]), 1.)
assert np.allclose(prox, [2, 0])
print("Newton and coordinate", newton.tolist())
print("BFGS residual small", True, "proximal", (prox+0.).tolist())
```

Expected output

```text
Newton and coordinate [2.0, -1.0]
BFGS residual small True proximal [2.0, 0.0]
```

> [!TIP]
> **Exercise.** Change b to [3,2] and derive the Newton answer from zero. Soft-threshold [−4,.25] at strength two. Explain why an iteration budget alone does not establish convergence.

<details><summary><strong>Worked solution</strong></summary>

The Newton answer is [3,2]. Soft thresholding gives [−2,0]. A maximum iteration count only ends computation. Check the gradient or gradient mapping, constraint residuals and numerical finiteness against tolerances. This positive quadratic has a unique minimum; such one-step behavior does not carry to a general nonlinear objective.

</details>

The BFGS interface and the supplied Jacobian contract are checked against the library API. [SciPy minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html)

<a id="foundation-information"></a>

## Use information gain to evaluate a representation

<!-- foundation-case: information -->

A binary label is equally likely zero or one, so its entropy is one bit. A perfect binary representation copies the label and leaves zero conditional entropy. A constant representation leaves one bit. Mutual information is their difference. In a generative categorical model, predicting the correct distribution minimizes expected cross-entropy, while assigning zero probability to an event that can happen yields infinite KL divergence. The calculation uses declared distributions and has no fitting or held-out accuracy claim.

```python
import numpy as np
from scipy.stats import entropy
p = np.array([.5, .5])
H = float(entropy(p, base=2))
conditional_copy = .5*entropy([1,0], base=2)+.5*entropy([0,1], base=2)
conditional_constant = entropy(p, base=2)
assert np.isclose(H-conditional_copy, 1)
assert np.isclose(H-conditional_constant, 0)
wrong = np.array([.75, .25])
kl = float(entropy(p, wrong, base=2))
cross = -float(np.sum(p*np.log2(wrong)))
assert np.isclose(cross, H+kl)
assert np.isinf(entropy(p, [1,0], base=2))
print("MI copy constant", round(H-conditional_copy, 6), round(H-conditional_constant, 6))
print("entropy cross KL", round(H, 6), round(cross, 6), round(kl, 6))
```

Expected output

```text
MI copy constant 1.0 0.0
entropy cross KL 1.0 1.207519 0.207519
```

> [!TIP]
> **Exercise.** A representation flips the fair label with probability .25, independently each time. Calculate conditional entropy and mutual information in bits. What happens when its flip probability becomes .5?

<details><summary><strong>Worked solution</strong></summary>

The conditional binary entropy is −.25 log₂(.25)−.75 log₂(.75), approximately .811278 bits. Mutual information is 1−.811278=.188722 bits. At flip probability .5 the representation is independent of the label, so conditional entropy is one and mutual information zero. Transfer to a downstream task still requires a valid evaluation design.

</details>

Specify `base=2` because the default uses natural logarithms. The routine normalizes its arguments, so validate source distributions when normalization could conceal an input error. [SciPy entropy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html)

<a id="foundation-credible"></a>

## Calculate a posterior interval with its probability statement

<!-- foundation-case: credible -->

Choose a Beta(1,1) prior before observing three successes and one failure. The posterior is Beta(4,2). Its mean is 4/6, while the central 95% credible interval is between its 2.5th and 97.5th percentiles. Under this probability model, that interval contains 95% of posterior mass for the fixed unknown rate. A posterior interval describes uncertainty conditional on data, prior and likelihood assumptions.

```python
import numpy as np
from scipy.stats import beta
posterior = beta(4, 2)
low, high = posterior.ppf([.025, .975])
mass = posterior.cdf(high)-posterior.cdf(low)
assert 0 < low < posterior.mean() < high < 1
assert np.isclose(mass, .95, atol=1e-12)
print("posterior mean", round(float(posterior.mean()), 6))
print("central posterior mass", round(float(mass), 6))
```

Expected output

```text
posterior mean 0.666667
central posterior mass 0.95
```

> [!TIP]
> **Exercise.** Start with Beta(2,2), then observe zero successes and four failures. State the posterior and mean. Replace the central 95% interval by a central 80% interval and specify both percentile arguments. Verify its posterior mass.

<details><summary><strong>Worked solution</strong></summary>

The posterior is Beta(2,6), with mean one quarter. Use percentiles .10 and .90 to leave .10 probability in each tail. Subtracting the CDF at the returned endpoints gives .80. It is an interval for the unknown rate under the model. A future count needs a predictive distribution that also includes outcome variability.

</details>

The distribution's shape, CDF and inverse-CDF interfaces are checked against the pinned library reference. [SciPy 1.15.1 beta](https://docs.scipy.org/doc/scipy-1.15.1/reference/generated/scipy.stats.beta.html)

<a id="foundation-variational"></a>

## Fit a mean-field approximation to a correlated Gaussian

<!-- foundation-case: variational -->

Variational inference chooses a tractable distribution family and optimizes its distance to a target density. Here the target is a known two-dimensional zero-mean normal with marginal variances one and correlation .8. Restrict q to independent normal coordinates with positive variances. We can evaluate KL(q || p) exactly and compare numerical optimization with an analytic answer. The restricted optimum has mean zero and both variances 1 - 0.8**2 = 0.36. Independence prevents reproducing the correlation, so the optimized divergence stays positive.

The objective is half of trace(P_inverse @ Q) + m.T @ P_inverse @ m - d + log(det(P)/det(Q)). P is target covariance, Q the diagonal approximating covariance and m the mean difference. Log variances keep Q positive during optimization. This closed-form fixture exposes how a restricted family can underestimate marginal variance. [Blei, Kucukelbir and McAuliffe, review abstract and scope](https://arxiv.org/abs/1601.00670)

```python
import numpy as np
from scipy.optimize import minimize

def approximate(correlation):
    P = np.array([[1., correlation], [correlation, 1.]])
    precision = np.linalg.inv(P)
    def kl(parameters):
        mean = parameters[:2]
        variance = np.exp(parameters[2:])
        return .5*(np.sum(np.diag(precision)*variance)
                   + mean @ precision @ mean - 2
                   + np.linalg.slogdet(P)[1] - np.log(variance).sum())
    result = minimize(kl, [1., -1., 0., 0.], method="BFGS", tol=1e-8)
    assert np.isfinite(result.fun)
    assert np.linalg.norm(result.jac) < 1e-5
    return result.x[:2], np.exp(result.x[2:]), float(result.fun)

mean, variance, divergence = approximate(.8)
assert np.allclose(mean, 0, atol=1e-6)
assert np.allclose(variance, [.36, .36], atol=1e-6)
assert np.isclose(divergence, -.5*np.log(1-.8**2), atol=1e-9)
print("mean near zero", True, "variances", np.round(variance, 6).tolist())
print("KL nats", round(divergence, 6))
```

Expected output

```text
mean near zero True variances [0.36, 0.36]
KL nats 0.510826
```

> [!TIP]
> **Exercise.** Change correlation to zero, then to .6. Predict the two variance values and optimized KL in each case. Explain whether a small numerical optimization residual proves that the family represents the target distribution adequately.

<details><summary><strong>Worked solution</strong></summary>

At zero correlation the target is in the family, giving variances [1,1] and KL zero. At correlation .6 the variances are [.64,.64] and KL is -0.5 * log(0.64), approximately .223144 nats. A small residual establishes a stationary numerical solution of this objective within this family. The positive divergence and lost correlation quantify a remaining approximation limitation. Larger models additionally require checking convergence and the influence of the selected family.

</details>

<a id="foundation-smoothing"></a>

## Reduce declared noise while checking signal delay

<!-- foundation-case: smoothing -->

A synthetic sensor observes a constant true value ten with alternating added errors -2,+2,-2,+2. Averaging the current and previous reading cancels that specific alternating component after the first observation. The same causal two-reading filter delays a real step from ten to twenty. Its first updated value is fifteen. Inspect both effects before choosing a smoothing policy. Only current and past readings are available for this online calculation.

```python
import numpy as np

def smooth(values):
    return np.array([np.mean(values[max(0,i-1):i+1]) for i in range(len(values))])

observed = np.array([8., 12., 8., 12.])
filtered = smooth(observed)
assert np.allclose(filtered[1:], 10)
raw_mse = np.mean((observed[1:]-10)**2)
filtered_mse = np.mean((filtered[1:]-10)**2)
step = smooth(np.array([10., 10., 20., 20.]))
assert np.allclose(step, [10, 10, 15, 20])
print("noise MSE raw filtered", float(raw_mse), float(filtered_mse))
print("step response", step.tolist())
```

Expected output

```text
noise MSE raw filtered 4.0 0.0
step response [10.0, 10.0, 15.0, 20.0]
```

> [!TIP]
> **Exercise.** Change the synthetic noisy observations to [6,14,6,14], with the same known truth ten. Calculate the raw and filtered MSE after the first reading. A real fault changes the true value from ten to thirty. What does the filter report on its first changed reading, and why must the raw reading remain available?

<details><summary><strong>Worked solution</strong></summary>

Raw MSE is sixteen and filtered MSE is zero for this particular alternating noise. At the real step the first filtered value is twenty. Smoothing changes detection delay and can conceal a fault's full magnitude. Preserve original values and choose a policy using valid development examples of the events that matter. Different noise correlations can produce different error reductions.

</details>

The fixture's known truth and added noise are explicitly generated for arithmetic validation. An actual source needs a measurement model and evaluation of the resulting delay.

<a id="foundation-accumulation"></a>

## Accumulate uneven microbatches with the correct denominator

<!-- foundation-case: accumulation -->

A full-batch mean loss gives every observation equal weight. To reproduce its gradient using microbatches, multiply each microbatch mean by its row count divided by the full count, call backward for each and apply one optimizer step. With inputs one,two,three and targets twice each input, the zero-initialized scalar weight has gradient -56/3. A step at rate .1 reaches 1.866667. Equal weighting of two unequal microbatch means changes the objective.

```python
import torch

def update(chunks):
    weight = torch.tensor(0., dtype=torch.float64, requires_grad=True)
    all_x = torch.tensor([1.,2.,3.], dtype=torch.float64)
    for indices in chunks:
        x = all_x[indices]
        loss = torch.mean((weight*x-2*x)**2)
        (loss*len(indices)/len(all_x)).backward()
    gradient = weight.grad.item()
    with torch.no_grad():
        weight -= .1*weight.grad
    return gradient, weight.item()

full = update([[0,1,2]])
micro = update([[0,1],[2]])
assert abs(full[0]+56/3) < 1e-12
assert all(abs(a-b) < 1e-12 for a,b in zip(full,micro))
print("same full and accumulated update", True)
print("gradient weight", [round(x,6) for x in micro])
```

Expected output

```text
same full and accumulated update True
gradient weight [-18.666667, 1.866667]
```

> [!TIP]
> **Exercise.** Use microbatch index sets [0] and [1,2]. Predict the correctly accumulated result. Calculate the gradient and next weight if you instead average the two microbatch means equally. Explain why taking an optimizer step after every microbatch is a different procedure.

<details><summary><strong>Worked solution</strong></summary>

Correct row-count weighting preserves gradient -56/3 and weight 1.866667. The single-row gradient is -4 and the two-row mean gradient is -26. Their equal average is -15, producing weight 1.5. Separate optimizer steps additionally evaluate later gradients at changed parameter values and may advance optimizer state. Zero gradients before a new accumulation group and retain them within the group. Stochastic layers and batch-dependent operations can prevent complete equivalence in more complex networks.

</details>

PyTorch adds contributions to leaf gradients, which makes the accumulation explicit. [PyTorch autograd fundamentals](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)

[Subject inventory](subject-inventory.md) · [Original transfer workshop](subject-transfer-workshop.md) · [Chapter directory](chapters.md)


## Connection to the shared call project

Start with four flags and a constant guess of 0.25. Calculate the loss for a subscribed event and an unsubscribed event before checking the update to 0.375.

From the course folder, run `python projects/pre-call/course_cases.py loss`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
