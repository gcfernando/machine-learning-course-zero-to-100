<!-- node-id: 2.4; role: topic -->
# Information as surprise and uncertainty

**By the end of this unit, you can compare the information carried by likely and unlikely events.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [2 Mathematical Foundations](../README.md#mathematical-foundations) → 2.4 Information Theory

**Learning map** · [2 · Mathematical foundations](../README.md#mathematical-foundations) → 2.4 · Information Theory. [Full numbered map](../../docs/seven-step-coverage.md)

1. **2.4.1** [Read information from a joint table](01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)

**Build on the parent lesson.** [2 · Mathematical Foundations](../README.md#mathematical-foundations) introduces how to use a small table of outcomes to calculate the squared error of a probability guess.

**Before you start.** Probability measures a share of possible outcomes. One bit of information distinguishes two equally likely possibilities. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Information as surprise and uncertainty](#lesson-2-4-part-1) · [2. Work it out · Compare the information carried by likely and unlikely events](#lesson-2-4-part-2) · [3. From the saved model to the browser](#lesson-2-4-part-3) · [Practice and answers](#lesson-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 02 · 18 of 21 in this chapter**
> 📍 Course step 43 of 579 · Current lesson 2.4
>
> **[Next → 2.4.1 Read information from a joint table](01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)**
>
> [← Previous · 2.3.4 Coordinate and proximal updates; when to stop](../03-optimization/04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-2-4)

<!-- learning-navigation: end 2.4 top -->

</details>

<a id="lesson-2-4-part-1"></a>

<p class="lesson-band"><strong>Topic 2.4 / Steps 1–3 · Information as surprise and uncertainty</strong></p>

<a id="lesson-2-4-step-1"></a>

## 1. Introduction: build intuition

Before turning over a call card, how surprised would you be to see a subscription? A rare event conveys more surprise than an event you already knew would happen.

<a id="lesson-2-4-step-2"></a>

## 2. What it is and why it matters

For an event with positive probability p, surprise in bits is −log₂(p). A base-two logarithm tells which power of two gives its argument. For p=1/2, log₂(1/2)=−1, so the surprise is 1 bit. Entropy is the average surprise weighted by event probabilities.

<a id="lesson-2-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use information calculations when uncertainty itself is the question. Use an action-cost measure when deciding whom to contact.

Use entropy to describe uncertainty in a distribution of outcomes. Use a probability-error metric to evaluate a particular predictor. A balanced tiny sample has high empirical binary entropy but gives limited evidence about a population.

<a id="lesson-2-4-part-2"></a>

<p class="lesson-band"><strong>Topic 2.4 / Steps 4–5 · Work it out · Compare the information carried by likely and unlikely events</strong></p>

<a id="lesson-2-4-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The first four outcomes split evenly into two yes and two no. Their empirical probabilities are both 1/2. Missing contact counts do not make those historical outcomes unknown. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One fair coin toss selects one of two equally likely outcomes. Use this case to compare the information carried by likely and unlikely events.

**Worked reasoning.** Two fair tosses select one of four. Naming one particular two-toss outcome takes two yes-or-no choices.

Each observed outcome has surprise 1 bit, so the weighted average is 0.5×1 + 0.5×1 = 1 bit. For a certain event p=1, surprise is zero. When computing entropy, a zero-probability category contributes zero by a limit; do not evaluate log₂(0) directly.

Run `python projects/pre-call/foundations.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/foundations.py) · [Run instructions](../../projects/pre-call/lesson.md)

    counts = Counter(y.tolist())
    entropy = -sum((n / len(y)) * math.log2(n / len(y)) for n in counts.values())
    print("2.4 outcome entropy in bits:", entropy)

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

How surprising is a fair coin result? Each side has probability one half. Its surprise in bits is minus log base two of one half, which equals one. Entropy is average surprise under a distribution. A certain outcome has entropy zero. A fair coin has entropy one bit. Cross-entropy averages surprise using a proposed distribution for the outcomes. If a fair coin is assigned probabilities [.75,.25], cross-entropy exceeds one bit.

KL divergence is cross-entropy minus the true entropy. It is nonnegative, direction-dependent and infinite if the proposed distribution assigns zero probability to a possible event. A term with true probability zero contributes zero by convention. Mutual information measures how much knowing one variable reduces uncertainty about another. A tree split's information gain is the parent's entropy minus the weighted average entropy after splitting. Specify logarithm units and the distribution used for averaging.

![True coin [.5,.5]. Proposed coin [.75,.25]. Entropy 1 bit. Cross-entropy 1.207519 bits.](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1`. Open the [supplied script](examples/2.4.py), or save the following complete code at that path. Run `python 02-mathematical-foundations/04-information-theory/examples/2.4.py`.

```python
import math
p = [.5, .5]
q = [.75, .25]
entropy = -sum(v*math.log2(v) for v in p if v)
cross = -sum(a*math.log2(b) for a,b in zip(p,q) if a)
print(round(entropy, 6), round(cross, 6), round(cross-entropy, 6))
```

Expected output

```text
1.0 1.207519 0.207519
```

An `import` loads the named tools. `np.array` stores an ordered numerical array. `@` multiplies matrices or takes a vector dot product. `**` raises a value to a power. `assert` checks a condition and stops if it fails. `round` and `np.round` shorten displayed decimals. Read returned values in the same order as the documented function result.

Inspect the intermediate values before interpreting a disagreement. A missing NumPy or SciPy import means the command's Python environment needs the installation above. If the file cannot be found, return to the course root before rerunning. Numerical checks use float64. Small last-digit differences can arise between library builds.

**Applications in generative modeling.** For one observed token, assigning probability 1/2 costs one bit of negative log probability. Assigning 1/4 costs two bits. Averaging this loss over held-out tokens rewards models that assign higher probability to the actual observations.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>p</code> | <code>[0.5, 0.5]</code> |
| Line 3 · <code>q</code> | <code>[0.75, 0.25]</code> |
| Line 5 · <code>cross</code> | <code>1.20752</code> |
| Terminal · final line | <code>1.0 1.207519 0.207519</code> |

</details>

<a id="lesson-2-4-part-3"></a>

<p class="lesson-band"><strong>Topic 2.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

One bit describes this slice’s observed class balance. It is not the classifier’s error. An estimator can produce the same probability for two calls even though each eventually contributes a different observed label. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The browser returns an estimated probability, not bits. To discuss the surprise of a particular observed outcome you need both its eventual value and an assigned probability. The learner can do that offline without changing the app. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** For an event with positive probability p, surprise in bits is −log₂(p).

**Check your understanding.** What is the surprise of a certain event under its own distribution?

**Try it.** Calculate the surprise of a hypothetical event with probability 1/4 and compare with probability 1/2.

[Check the shared-project answers](../shared-project-answers.md#answer-2-4)

<a id="quiz-2-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Set q=[.5,.5] for the same p. Calculate cross-entropy and KL divergence. Explain the equality. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/2.4.md) · [Fresh retry](practice/2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [2.4.1 Read information from a joint table](01-read-information-from-a-joint-table.md)

**You’re ready to continue when you can compare the information carried by likely and unlikely events** on the closing exercise and explain how you checked your answer.

**Next unit.** [2.4.1 · Compute Information From a Small Joint Table](01-read-information-from-a-joint-table.md#read-information-from-a-joint-table). There you will compute a conditional probability by restricting a joint table to the relevant rows.

<!-- learning-navigation: start 2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 02 · 18 of 21 in this chapter**
> 📍 Course step 43 of 579 · Current lesson 2.4
>
> **[Next → 2.4.1 Read information from a joint table](01-read-information-from-a-joint-table.md#read-information-from-a-joint-table)**
>
> [← Previous · 2.3.4 Coordinate and proximal updates; when to stop](../03-optimization/04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-02) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-2-4)
> 🔎 [Open full-size figure](../../assets/figures/02-mathematical-foundations/04-information-theory/figures/2.4.png)

<!-- learning-navigation: end 2.4 bottom -->
