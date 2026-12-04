<!-- node-id: 33.5.1; role: section -->
# State assumptions in a proof

**By the end of this unit, you can state the assumptions under which two model predictions must agree.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → [33.5 Reasoning and Proof](README.md#check-the-logic-behind-a-claim) → 33.5.1 Check a Claim and State Its Assumptions

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → [33.5 · Check the logic behind a claim](README.md#check-the-logic-behind-a-claim) → 33.5.1 · Check a Claim and State Its Assumptions. [Full numbered map](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [33.5 · Reasoning and Proof](README.md#check-the-logic-behind-a-claim) introduces how to distinguish a supported example from a universal claim.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. State assumptions in a proof](#lesson-33-5-1-part-1) · [2. Work it out · State the assumptions under which two model predictions must agree](#lesson-33-5-1-part-2) · [3. From the saved model to the browser](#lesson-33-5-1-part-3) · [Practice and answers](#lesson-33-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 13 of 13 in this chapter**
> 📍 Course step 516 of 579 · Current lesson 33.5.1
>
> **[Next → 34 Probabilistic ML and Uncertainty](../../34-probabilistic-ml-and-uncertainty/README.md#probabilistic-ml-and-uncertainty)**
>
> [← Previous · 33.5 Check the logic behind a claim](README.md#check-the-logic-behind-a-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-5-1)

<!-- learning-navigation: end 33.5.1 top -->

</details>

<a id="lesson-33-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 33.5.1 / Steps 1–3 · State assumptions in a proof</strong></p>

<a id="lesson-33-5-1-step-1"></a>

## 1. Introduction: build intuition

A colleague asks whether tomorrow’s identical request must give today’s estimate. Before answering, ask what could change overnight. You’ll state the assumptions that make a short proof possible.

<a id="lesson-33-5-1-step-2"></a>

## 2. What it is and why it matters

An assumption is a condition a conclusion relies on. Here a deterministic calculation uses only its supplied inputs and fixed saved parameters. If both are the same, then following the same ordered arithmetic produces the same result in the same numerical runtime.

<a id="lesson-33-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use a proof for a property implied by the calculation. Use a test to check that the implementation actually follows it in selected cases. A model version change, a request-time refit or a different input invalidates an assumption and calls for another check.

<a id="lesson-33-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 33.5.1 / Steps 4–5 · Work it out · State the assumptions under which two model predictions must agree</strong></p>

<a id="lesson-33-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The two email rows have different call IDs and targets but the same permitted features. The claim concerns the prediction request, so equality of entire raw CSV rows is an unnecessarily strong assumption. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The same raw inputs, deterministic operations and identical saved parameters give the same result. Use this case to state the assumptions under which two model predictions must agree.

**Worked reasoning.** Changing the fitted scaler creates a new case to check.

Manually follow equal requests through validation, count scaling, category encoding, scoring, calibration and threshold comparison. Equal inputs at each deterministic step give equal outputs for the next. The program checks this implication on the email pair using the same loaded artifact.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    assert inputs(pair[0]) == inputs(pair[1])
    assert predict(model, inputs(pair[0])) == predict(model, inputs(pair[1]))
    print("33.5.1 equal input, same frozen artifact: equal response")

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Why is the sum of two even integers even? Write them as2a and2b for integers a,b. Their sum is2(a+b),and a+b is an integer. This directly proves the conclusion from the definition. Induction proves a sequence claim using a base case and a step from n to n+1. For the sum1+...+n=n(n+1)/2,start at n=1 and add n+1 to both sides to obtain the next formula.

Contradiction assumes a claim's negation and derives an impossibility. For example,if a real square were negative,it would conflict with the ordered-field fact that both a nonnegative number's square and a negative number's product with itself are nonnegative. State domains explicitly. In optimization,a stationary point can be a saddle;in linear regression,duplicated columns prevent unique coefficient identification even when predictions fit exactly.

![Base case S(1)=1. Assume S(n)=n(n+1)/2. Add n+1 to obtain S(n+1)=(n+1)(n+2)/2. The code checks n=1,2,5,10 and both sums give 1,3,15,55.](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.5.1.py), or save the following complete code at that path. Run `python 33-math-bridge/05-reasoning-proof/examples/33.5.1.py`.

```python
for n in [1,2,5,10]:
    expanded = sum(range(1,n+1))
    compact = n*(n+1)//2
    print(n,expanded,compact)
    assert expanded==compact
A = [[1,1],[2,2]]
print("duplicate columns",all(row[0]==row[1] for row in A))
```

Expected output

```text
1 1 1
2 3 3
5 15 15
10 55 55
duplicate columns True
```

**Read the result.** At n = 10 the explicit sum and the formula both give 55. Checking several values helps find errors. The inductive step explains why the claim extends to every positive integer.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 6 · <code>A</code> | <code>[[1, 1], [2, 2]]</code> |
| Terminal · final line | <code>duplicate columns True</code> |

</details>

<a id="lesson-33-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 33.5.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

Persisting preprocessing and parameters together preserves the inputs to this argument across requests. Checking an artifact digest provides evidence about which parameters were loaded. Proof of equal scores under these assumptions says nothing about whether the scores predict outcomes well. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The two equal requests return matching probabilities, actions and version strings. Compare the unrounded JSON, then check the display. Across different model versions or runtime implementations, first establish what form of equality or numerical tolerance is justified. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An assumption is a condition a conclusion relies on.

**Check your understanding.** Which assumption fails if the backend recomputes its missing-value median from incoming traffic?

**Try it.** Write a two-sentence argument for equal outputs and give one counter-scenario that requires a new comparison.

[Check the shared-project answers](../shared-project-answers.md#answer-33-5-1)

<a id="quiz-33-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Verify the sum formula at n=7,then explain what the induction step adds beyond that calculation. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.5.1.md) · [Fresh retry](practice/33.5.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

**You’re ready to continue when you can state the assumptions under which two model predictions must agree** on the closing exercise and explain how you checked your answer.

**Next unit.** [34 · Probabilistic ML and Uncertainty](../../34-probabilistic-ml-and-uncertainty/README.md#probabilistic-ml-and-uncertainty). There you will distinguish a probability for one outcome from a measure of uncertainty about a model.

<!-- learning-navigation: start 33.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 13 of 13 in this chapter**
> 📍 Course step 516 of 579 · Current lesson 33.5.1
>
> **[Next → 34 Probabilistic ML and Uncertainty](../../34-probabilistic-ml-and-uncertainty/README.md#probabilistic-ml-and-uncertainty)**
>
> [← Previous · 33.5 Check the logic behind a claim](README.md#check-the-logic-behind-a-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-5-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.1.png)

<!-- learning-navigation: end 33.5.1 bottom -->
