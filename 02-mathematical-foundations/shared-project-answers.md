# Mathematical foundations · Shared-project answers

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

<a id="answer-2"></a>

## 2 · Mathematical Foundations

| Check your understanding | Practice |
|---|---|
| Why can the four-row constant guess and the fitted probability differ? | Name the four outcomes and check the squared error of a 0.5 guess on one yes and one no. |

The constant rule uses only the four displayed outcomes. The full model uses features and separate model-building cohorts. The outcomes are 1, 0, 0, 1. Both (0.5 − 1)² and (0.5 − 0)² equal 0.25.

[Return to this unit](README.md#mathematical-foundations)

<a id="answer-2-1"></a>

## 2.1 · Linear Algebra

| Check your understanding | Practice |
|---|---|
| Which part of the score can be nonzero even if every feature equals zero? | Give the three prepared inputs for 1/email, including the unit of the scaled count. |

The fixed intercept can be nonzero. The prepared vector is approximately [−0.983, 1, 0]. Subtracting a count and dividing by a count scale leaves the scaled value dimensionless.

[Return to this unit](01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements)

<a id="answer-2-1-1"></a>

## 2.1.1 · Vectors and Matrices

| Check your understanding | Practice |
|---|---|
| What does the second column total measure? | Write the matrix row for the fourth call and name one fact that this two-number row leaves out. |

The second column counts phone opportunities. The fourth row is [1, 0] for email. Its count of prior contacts and its eventual outcome are both absent from this channel-only row.

[Return to this unit](01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices)

<a id="answer-2-1-2"></a>

## 2.1.2 · Vector Spaces

| Check your understanding | Practice |
|---|---|
| Why does the projected value appear twice in the first two positions? | Use the email indicator instead. Give its projected vector for the same outcomes. |

Each phone row has indicator 1, so receives the same multiple. For email use [0, 0, 1, 1]. Its coefficient is also 1/2, giving [0, 0, 0.5, 0.5].

[Return to this unit](01-linear-algebra/02-vector-spaces-and-projections.md#vector-spaces-and-projections)

<a id="answer-2-1-3"></a>

## 2.1.3 · Matrix Decompositions

| Check your understanding | Practice |
|---|---|
| What does the equality of the two stretches tell you here? | If only the email column were kept, give the resulting single-number rows for phone and email and state one ambiguity. |

There is no dominant direction by singular value. Phone becomes 0 and email 1. With an encoder that also maps an unseen channel to zero, phone and an unseen name could then be confused.

[Return to this unit](01-linear-algebra/03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)

<a id="answer-2-1-4"></a>

## 2.1.4 · Linear Algebra in ML

| Check your understanding | Practice |
|---|---|
| Why can each channel’s coefficient be solved independently in this matrix? | Calculate the total squared residual across all four rows at the fitted miniature solution. |

The channel columns are disjoint, so each group contributes only to its own coefficient. Every residual has magnitude 0.5, giving 4 × 0.25 = 1 in total.

[Return to this unit](01-linear-algebra/04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)

<a id="answer-2-2"></a>

## 2.2 · Calculus

| Check your understanding | Practice |
|---|---|
| Why can we vary q by a tiny amount but cannot vary a recorded count by half a contact? | Calculate the four-call loss at q = 0 and compare it with q = 0.5. |

Probability is a continuous setting on [0, 1]; a count is a whole quantity. At q = 0 the two positive cases each incur loss 1 and the other two loss 0, giving a mean of 0.5. At q = 0.5 the mean is 0.25.

[Return to this unit](02-calculus/README.md#calculus-measure-how-a-small-change-matters)

<a id="answer-2-2-1"></a>

## 2.2.1 · Single-Variable Calculus

| Check your understanding | Practice |
|---|---|
| At q = 0.25, does a slope of −0.5 mean the loss equals −0.5? | Find the derivative at q = 0.75. Which small adjustment would initially reduce the loss? |

No. The loss is 0.3125 there. At q = 0.75 the slope is +0.5, so a small decrease in q reduces the loss.

[Return to this unit](02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values)

<a id="answer-2-2-2"></a>

## 2.2.2 · Multivariable Calculus

| Check your understanding | Practice |
|---|---|
| Which cross-derivative is zero in this two-dial exercise, and why? | At guesses [0.4,0.6], write the gradient and the direction toward smaller loss. |

Each change in one channel leaves the other channel’s slope unaffected. The gradient is [−0.1,+0.1]. Increase the first guess and decrease the second.

[Return to this unit](02-calculus/02-gradients-and-second-order-changes.md#gradients-and-second-order-changes)

<a id="answer-2-2-3"></a>

## 2.2.3 · Integral Calculus

| Check your understanding | Practice |
|---|---|
| Why is the area negative even though the loss is never negative? | Compute the signed change if you move back from 0.5 to 0.25. |

The loss decreases along the original interval, so end minus start is negative. Reversing the interval gives +0.0625.

[Return to this unit](02-calculus/03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts)

<a id="answer-2-2-4"></a>

## 2.2.4 · Matrix Calculus

| Check your understanding | Practice |
|---|---|
| Why does the derivative of the subtraction step equal 1 here? | For a no outcome at q = 0.25, give the residual and its contribution to the derivative before averaging. |

The observation is fixed and only q changes, so r=q−y changes one-for-one with q. For y=0 the residual is 0.25 and the contribution from squaring is 2 × 0.25 = 0.5.

[Return to this unit](02-calculus/04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation)

<a id="answer-2-2-5"></a>

## 2.2.5 · Verify a Derivative Numerically

| Check your understanding | Practice |
|---|---|
| What must stay identical between the plus-h and minus-h evaluations? | Repeat the manual calculation with the two losses interchanged. Explain the sign error. |

The rows, objective, other parameters and evaluation procedure must match. Reversing only the numerator yields +0.5, contradicting the fact that increasing q slightly reduces loss at 0.25.

[Return to this unit](02-calculus/05-verify-a-derivative-numerically.md#verify-a-derivative-numerically)

<a id="answer-2-3"></a>

## 2.3 · Optimization Foundations

| Check your understanding | Practice |
|---|---|
| Which object is varied in this exercise, the customer’s outcome or the constant guess? | Compare q=0.25 and q=0.75. Explain the tie using the data. |

Only q varies. The guesses are equally far from 0.5 and the slice has as many positives as negatives. Both yield mean error 0.3125.

[Return to this unit](03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective)

<a id="answer-2-3-1"></a>

## 2.3.1 · Optimization Problems

| Check your understanding | Practice |
|---|---|
| Which fact about a square proves the lower bound in the four-call example? | If q=1 is allowed for the one-positive case, give the minimizing q and loss. |

Every real square is at least zero. On the closed interval, q=1 is allowed and the loss is zero for this single positive example.

[Return to this unit](03-optimization/01-minima-convexity-and-existence.md#minima-convexity-and-existence)

<a id="answer-2-3-2"></a>

## 2.3.2 · Gradient-Based Methods

| Check your understanding | Practice |
|---|---|
| Why does subtracting the slope here increase q? | Starting from 0.375, apply the same learning rate once more and check that you move toward 0.5. |

The slope is negative, so subtracting it adds a positive quantity. The next slope is 2×0.375−1=−0.25 and the next q is 0.4375.

[Return to this unit](03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates)

<a id="answer-2-3-3"></a>

## 2.3.3 · Constrained Optimization

| Check your understanding | Practice |
|---|---|
| What makes the cap active in this case? | Raise the illustrative cap from 0.4 to 0.6. Give the new optimum and say whether the cap has a nonzero multiplier. |

The free optimum of 0.5 lies above 0.4, and the constrained solution equals the cap. A cap of 0.6 allows q=0.5, where the bound is inactive and its multiplier is zero.

[Return to this unit](03-optimization/03-constraints-and-multipliers.md#constraints-and-multipliers)

<a id="answer-2-3-4"></a>

## 2.3.4 · Coordinate, Proximal and Stopping Methods

| Check your understanding | Practice |
|---|---|
| Why is one sweep sufficient for the two unpenalized dials in this particular design? | Apply a soft threshold of 0.1 to +0.06 and −0.25. Keep the signs when an output is nonzero. |

The groups have disjoint indicators, so the two minimizations are independent. Shrinking 0.06 to zero stops there. Shrinking −0.25 by 0.1 yields −0.15.

[Return to this unit](03-optimization/04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)

<a id="answer-2-4"></a>

## 2.4 · Information Theory

| Check your understanding | Practice |
|---|---|
| What is the surprise of a certain event under its own distribution? | Calculate the surprise of a hypothetical event with probability 1/4 and compare with probability 1/2. |

A certain event has zero surprise. Since 2 raised to −2 is 1/4, the surprise is 2 bits compared with 1 bit for a half-probability event.

[Return to this unit](04-information-theory/README.md#information-as-surprise-and-uncertainty)

<a id="answer-2-4-1"></a>

## 2.4.1 · Compute Information From a Small Joint Table

| Check your understanding | Practice |
|---|---|
| What does the zero refer to: all future calls or the empirical four-call joint table? | Using just the two phone calls, calculate the observed chance of a positive and compare it with the original four-call share. |

It refers to the displayed empirical table. One of two phone calls was positive, giving 1/2, the same as two of four overall.

[Return to this unit](04-information-theory/01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)

<a id="answer-2-5"></a>

## 2.5 · Numerical Computing

| Check your understanding | Practice |
|---|---|
| Could two identical printed percentages correspond to different policy decisions? | Compare two constructed probabilities 0.09996 and 0.10004 at a threshold of 0.1, including their one-decimal percentage labels. |

Yes. Both round to 10.0% on screen. The first is below the threshold and the second is above it.

[Return to this unit](05-numerical-computing/README.md#numerical-computing-recognize-finite-precision)

<a id="answer-2-5-1"></a>

## 2.5.1 · Check Stability With a Reference Calculation

| Check your understanding | Practice |
|---|---|
| Why does the negative-score branch calculate exp(z) instead of exp(−z)? | For z=−1000, give the limiting probability and distinguish it from the exact mathematical value. |

It avoids forming an enormous exponential. The mathematical value is positive and extremely close to zero; the executed floating-point result rounds to 0.0. An exact zero returned at machine precision is not evidence that a real event is impossible.

[Return to this unit](05-numerical-computing/01-check-stability-against-a-reference.md#check-stability-against-a-reference)
