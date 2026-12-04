<!-- node-id: 2.4.1; role: section -->
# Read information from a joint table
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → [2.4 Information Theory](README.md#information-as-surprise-and-uncertainty) → 2.4.1 Compute Information From a Small Joint Table

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → [2.4 · Information as surprise and uncertainty](README.md#information-as-surprise-and-uncertainty) → 2.4.1 · Compute Information From a Small Joint Table. [Full numbered map](../../docs/seven-step-coverage.md)

<!-- unit-reading-map -->

**In this unit**

[1. Read information from a joint table](#lesson-2-4-1-part-1) · [2. Work through the example](#lesson-2-4-1-part-2) · [3. Follow the prediction to the client](#lesson-2-4-1-part-3) · [Practice and answers](#lesson-2-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 19 of 21 in this chapter**
> 📍 Course step 44 of 579 · Current lesson 2.4.1
>
> **[Next → 2.5 Numerical computing: recognize finite precision](../05-numerical-computing/README.md#numerical-computing-recognize-finite-precision)**
>
> [← Previous · 2.4 Information as surprise and uncertainty](README.md#information-as-surprise-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-4-1)

<!-- learning-navigation: end 2.4.1 top -->

</details>

<a id="lesson-2-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 2.4.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-2-4-1-step-1"></a>

## 1. Introduction: build intuition

If someone tells you a call was email, have you learned anything about whether it led to a subscription? In this four-call sample you can answer by tallying pairs.

<a id="lesson-2-4-1-step-2"></a>

## 2. What it is and why it matters

A joint table counts combinations of two quantities. Mutual information compares each observed joint probability with the product of its two marginal probabilities. A marginal uses only one of the variables. If they match in every cell, observing one variable adds no information about the other in that distribution.

<a id="lesson-2-4-1-step-3"></a>

## 3. When and where to use it

Use joint tables for small categorical variables and inspect cell counts before interpreting the result. Sparse samples can hide relationships or suggest chance ones. The table cannot establish whether changing channel causes a subscription.

<a id="lesson-2-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 2.4.1 / Steps 4–5 · Work through the shared example</strong></p>

<a id="lesson-2-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

There is one call in each of four cells: phone/yes, phone/no, email/yes, email/no. Knowing the channel leaves one yes and one no in either group. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

Every joint cell has probability 1/4. Both its matching channel and outcome have marginal probability 1/2, whose product is also 1/4. The ratio is 1, its base-two logarithm is 0, and all four weighted contributions sum to 0 bits.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    pairs = Counter(zip(channels, y.tolist()))
    information = 0.0
    for (name, outcome), n in pairs.items():
        joint = n / len(y)
        independent = channels.count(name) / len(y) * counts[outcome] / len(y)
        information += joint * math.log2(joint / independent)
    print("2.4.1 mutual information in bits:", information)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Does knowing the route reveal a delay? Four outcomes have equal probability .25: two routes crossed with delay yes/no. The joint entropy is two bits. Each route leaves a fair yes/no decision, so conditional delay entropy is one bit. Delay's own entropy is one bit. Their mutual information and the route split's information gain are zero. Independence explains why the route adds no information in this fixture.

Jensen–Shannon divergence averages KL from each distribution to their equal mixture. It is symmetric and finite for discrete distributions sharing the mixture's support. In bits it ranges from zero to one. Compare p=[1,0] with q=[0,1]. Their mixture is [.5,.5]. Each KL to that mixture is one bit, so JS is one bit, even though KL(p||q) is infinite. Joint entropy sums over every table cell; conditional entropy averages group entropies using their marginal probabilities.

![Four joint cells each .25. Joint entropy 2 bits. Delay given route 1 bit. Information gain 0 bits.](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.4.1.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/04-information-theory/examples/2.4.1.py`.

```python
import math
H = lambda ps: -sum(p*math.log2(p) for p in ps if p)
joint = [[.25, .25], [.25, .25]]
route = [sum(row) for row in joint]
conditional = sum(r*H([v/r for v in row]) for r,row in zip(route,joint))
print(H([v for row in joint for v in row]), conditional, H([.5,.5])-conditional)
print("JS bits", H([.5,.5]) - .5*H([1.,0.]) - .5*H([0.,1.]))
```

Expected output

```text
2.0 1.0 0.0
JS bits 1.0
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Follow the worked program for 2.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>joint</code> | <code>[[0.25, 0.25], [0.25, 0.25]]</code> |
| Line 4 · <code>route</code> | <code>[0.5, 0.5]</code> |
| Line 5 · <code>conditional</code> | <code>1</code> |
| Terminal · final line | <code>JS bits 1.0</code> |

<a id="lesson-2-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 2.4.1 / Steps 6–7 · From the model to the application</strong></p>

<a id="lesson-2-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

This slice’s empirical mutual information supplies no case for dropping channel from an approved model trained on 96 calls and calibrated later. Assessing a feature requires a properly separated comparison on relevant data. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Continue sending the required channel field. Deleting it from a request on the basis of this tiny table would violate the API contract and return HTTP 400. A feature-removal experiment belongs in training and evaluation. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A joint table counts combinations of two quantities.

**Check your understanding.** What does the zero refer to: all future calls or the empirical four-call joint table?

**Try it.** Using just the two phone calls, calculate the observed chance of a positive and compare it with the original four-call share.

[Check the shared-project answers](../shared-project-answers.md#answer-2-4-1)

<a id="quiz-2-4-1"></a>

## Practical quiz

> [!TIP]
> Replace the joint table by [[.5,0],[0,.5]]. Compute joint entropy, conditional delay entropy and mutual information. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.4.1.md) · [Fresh retry](practice/2.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

Continue to [2.5 · Numerical computing: recognize finite precision](../05-numerical-computing/README.md#numerical-computing-recognize-finite-precision).

<!-- learning-navigation: start 2.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 19 of 21 in this chapter**
> 📍 Course step 44 of 579 · Current lesson 2.4.1
>
> **[Next → 2.5 Numerical computing: recognize finite precision](../05-numerical-computing/README.md#numerical-computing-recognize-finite-precision)**
>
> [← Previous · 2.4 Information as surprise and uncertainty](README.md#information-as-surprise-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-4-1)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.1.png)

<!-- learning-navigation: end 2.4.1 bottom -->
