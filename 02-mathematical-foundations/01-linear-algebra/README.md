<!-- node-id: 2.1; role: topic -->
# Linear algebra: calculate with ordered measurements

**By the end of this unit, you can assemble an ordered input vector and trace how it contributes to a score.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → 2.1 Linear Algebra

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → 2.1 · Linear Algebra. [Full numbered map](../../docs/seven-step-coverage.md)

1. **2.1.1** [Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)
2. **2.1.2** [Vector spaces and projections](02-vector-spaces-and-projections.md#vector-spaces-and-projections)
3. **2.1.3** [Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps)
4. **2.1.4** [Solve a small prediction system](04-solve-a-small-prediction-system.md#solve-a-small-prediction-system)

**Build on the parent lesson.** [2 · Mathematical Foundations](../README.md#mathematical-foundations) introduces how to use a small table of outcomes to calculate the squared error of a probability guess.

**Before you start.** A row of numbers keeps its entries in an agreed order. A formula names the operations to perform on those entries. [Revisit 1.2.1 · NumPy](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column).

<!-- unit-reading-map -->

**In this unit**

[1. Linear algebra: calculate with ordered measurements](#lesson-2-1-part-1) · [2. Work it out · Assemble an ordered input vector and trace how it contributes to a score](#lesson-2-1-part-2) · [3. From the saved model to the browser](#lesson-2-1-part-3) · [Practice and answers](#lesson-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 2 of 21 in this chapter**
> 📍 Course step 27 of 579 · Current lesson 2.1
>
> **[Next → 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)**
>
> [← Previous · 2 Mathematical foundations](../README.md#mathematical-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-1)

<!-- learning-navigation: end 2.1 top -->

</details>

<a id="lesson-2-1-part-1"></a>

<p class="lesson-band"><strong>Topic 2.1 / Steps 1–3 · Linear algebra: calculate with ordered measurements</strong></p>

<a id="lesson-2-1-step-1"></a>

## 1. Introduction: build intuition

Imagine receiving three envelopes labeled count, email and phone. Each has a different weight in the score. You’ll match each feature to the right weight and reproduce one browser estimate.

<a id="lesson-2-1-step-2"></a>

## 2. What it is and why it matters

A vector is an ordered list of numbers. A dot product multiplies matching entries from two such lists and adds the products. An intercept is a fixed offset. The classifier score is that offset plus the feature-vector dot product with its learned weights.

<a id="lesson-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a small numerical case to check signs and units. A correct calculation on one case does not establish accuracy on new calls.

Use a dot product for a linear score on already prepared features. Multiplying raw channel strings is meaningless. Feature order and units must agree with the saved model before the multiplication.

<a id="lesson-2-1-part-2"></a>

<p class="lesson-band"><strong>Topic 2.1 / Steps 4–5 · Work it out · Assemble an ordered input vector and trace how it contributes to a score</strong></p>

<a id="lesson-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The first email row has count 1. Written as text in the CSV it still needs numerical conversion. The model learned a center of 2.625 contacts and a scale of about 1.6536 contacts. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write headings for the prepared count, email and phone. Use this case to assemble an ordered input vector and trace how it contributes to a score.

**Worked reasoning.** For one earlier contact by email the last two entries are 1 and 0. Calculate the count coordinate before multiplying entries by their matching weights.

Compute the prepared count as (1 − 2.625)/1.6536 ≈ −0.983. Append the email and phone indicators 1 and 0. Multiply the resulting vector entry by entry with the saved coefficients, then add the intercept. The executed score is −1.284351.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    request = inputs(rows[2])
    count = (request["prior_contacts"] - model["mean"]) / model["scale"]
    x = np.array([count] + [float(request["channel"] == name) for name in model["categories"]])
    score = float(x @ model["coefficients"] + model["intercept"])
    probability = sigmoid(score * model["calibration_coefficient"] + model["calibration_intercept"])
    assert abs(probability - predict(model, request)["probability_subscribed"]) < 1e-12
    print("2.1 score and probability:", round(score, 6), round(probability, 6))

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How much do two delivery bags weigh together? Bag A contains 2 kg of books and 3 kg of food. Bag B contains 1 kg of books and 4 kg of food. Add books to books and food to food. The combined description is [3, 7] kg. An ordered list of measurements is a vector. Its positions must keep the same meaning when you combine records. In a model, a row of features is such a list.

A scalar is one number, such as a price of 2 currency units per kg. Multiplying every entry by two changes [3, 7] to [6, 14]. A matrix arranges several vectors into rows and columns. Later lessons use matrices to express many predictions at once. Begin with names and units before compact notation.

![Bag A [2, 3] kg. Bag B [1, 4] kg. Add matching fields. Combined [3, 7] kg.](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/01-linear-algebra/examples/2.1.py`.

```python
a = [2, 3]
b = [1, 4]
combined = [a[0] + b[0], a[1] + b[1]]
print(combined)
print([2 * value for value in combined])
```

Expected output

```text
[3, 7]
[6, 14]
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Determinants.** A diagonal transformation with factors two and three multiplies rectangle area by six. Its determinant is 6. Replacing the second factor by zero collapses the rectangle to a line, and the determinant is zero.

**Traces.** The trace sums diagonal entries. For a 2-by-2 covariance matrix with diagonal variances four and nine, the trace is 13, the total coordinate variance. Off-diagonal covariance does not enter that sum.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>a</code> | <code>[2, 3]</code> |
| Line 2 · <code>b</code> | <code>[1, 4]</code> |
| Line 3 · <code>combined</code> | <code>[3, 7]</code> |
| Terminal · final line | <code>[6, 14]</code> |

</details>

<a id="lesson-2-1-part-3"></a>

<p class="lesson-band"><strong>Topic 2.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

The classifier score is an intermediate value. The separate calibrator uses its saved coefficient and intercept and converts its result to a probability. The chapter program obtains 0.330067 and checks it against the deployed scorer before rounding. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The client sends named fields for 1/email. The backend constructs the ordered vector and applies both score calculations. A negative intermediate score is valid and the browser correctly displays a positive 33.0%. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A vector is an ordered list of numbers.

**Check your understanding.** Which part of the score can be nonzero even if every feature equals zero?

**Try it.** Give the three prepared inputs for 1/email, including the unit of the scaled count.

[Check the shared-project answers](../shared-project-answers.md#answer-2-1)

<a id="quiz-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change bag B to [3, 2] kg. Produce the combined vector and its doubled values. Explain why adding the first bag's books to the second bag's food changes the question. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.1.md) · [Fresh retry](practice/2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.1.1 Vectors and matrices](01-vectors-and-matrices.md)
- [2.1.2 Vector spaces and projections](02-vector-spaces-and-projections.md)
- [2.1.3 Decompose a matrix into simpler maps](03-decompose-a-matrix-into-simpler-maps.md)
- [2.1.4 Solve a small prediction system](04-solve-a-small-prediction-system.md)

**You’re ready to continue when you can assemble an ordered input vector and trace how it contributes to a score** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.1.1 · Vectors and Matrices](01-vectors-and-matrices.md#vectors-and-matrices). There you will write one call as a matrix row and identify information omitted by the chosen columns.

<!-- learning-navigation: start 2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 2 of 21 in this chapter**
> 📍 Course step 27 of 579 · Current lesson 2.1
>
> **[Next → 2.1.1 Vectors and matrices](01-vectors-and-matrices.md#vectors-and-matrices)**
>
> [← Previous · 2 Mathematical foundations](../README.md#mathematical-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/01-linear-algebra/figures/2.1.png)

<!-- learning-navigation: end 2.1 bottom -->
