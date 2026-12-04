<!-- node-id: 33.5; role: topic -->
# Check the logic behind a claim

**By the end of this unit, you can distinguish a supported example from a universal claim.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [33 Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) → 33.5 Reasoning and Proof

**Learning map** · [33 · A bridge into mathematics](../README.md#a-bridge-into-mathematics) → 33.5 · Reasoning and Proof. [Full numbered map](../../docs/seven-step-coverage.md)

1. **33.5.1** [State assumptions in a proof](01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof)

**Build on the parent lesson.** [33 · Elementary Mathematics for ML](../README.md#a-bridge-into-mathematics) introduces how to describe the same calls using a count and a fraction with named units.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Check the logic behind a claim](#lesson-33-5-part-1) · [2. Work it out · Distinguish a supported example from a universal claim](#lesson-33-5-part-2) · [3. From the saved model to the browser](#lesson-33-5-part-3) · [Practice and answers](#lesson-33-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 12 of 13 in this chapter**
> 📍 Course step 515 of 579 · Current lesson 33.5
>
> **[Next → 33.5.1 State assumptions in a proof](01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof)**
>
> [← Previous · 33.4.1 Read amplitude,frequency and phase](../04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-5)

<!-- learning-navigation: end 33.5 top -->

</details>

<a id="lesson-33-5-part-1"></a>

<p class="lesson-band"><strong>Topic 33.5 / Steps 1–3 · Check the logic behind a claim</strong></p>

<a id="lesson-33-5-step-1"></a>

## 1. Introduction: build intuition

Someone sees a prediction and says customers with the same inputs always have the same outcome. You can test that strong claim using just two email calls. You’ll learn why one counterexample can settle a universal claim.

<a id="lesson-33-5-step-2"></a>

## 2. What it is and why it matters

A universal claim says something holds in every case. A counterexample is one allowed case that contradicts it. Distinguish a claim about a fixed model’s returned number from a claim about what a customer eventually does.

<a id="lesson-33-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Look for counterexamples when a claim says always or never. Use representative held-out data when the claim is about typical performance. One exception can disprove a universal claim, but it does not estimate how frequent exceptions are.

<a id="lesson-33-5-part-2"></a>

<p class="lesson-band"><strong>Topic 33.5 / Steps 4–5 · Work it out · Distinguish a supported example from a universal claim</strong></p>

<a id="lesson-33-5-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The two email calls have identical permitted input values: one prior contact and email. Their observed outcomes are 0 and 1. No single deterministic function of those two inputs can give the correct binary answer for both. [Source CSV, original synthetic records](../../projects/pre-call/data/raw.csv)

<a id="lesson-33-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One repeated request gives the same estimate twice. Use this case to distinguish a supported example from a universal claim.

**Worked reasoning.** That supports the specific replay. It does not show that every model version or every possible request gives that number.

Write the three-field request for each event and compare the dictionaries. They match. Now compare their recorded targets: 0 differs from 1. This one pair contradicts the claim that identical inputs guarantee identical observed outcomes.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../../projects/pre-call/math_bridge.py) · [Run instructions](../../projects/pre-call/lesson.md)

    pair = rows[2:4]
    print("33.5 counterexample:", inputs(pair[0]) == inputs(pair[1]), labels[2:])

**Miniature worked example.** Use the following separate exercise to practice the underlying mathematics; then return to the call model in step 6.

[Chapter](../README.md) · [Home](../../README.md)

Does one successful example prove an all-input statement? The claim every positive integer has an even square is false because one squared is odd. A counterexample disproves a universal claim. Testing many examples can discover a failure but does not usually prove a theorem for infinitely many inputs.

An implication says if the premise holds,then the conclusion holds. Its converse can fail. Every multiple of four is even,but an even number such as six need not be a multiple of four. Distinguish sufficient from necessary conditions when interpreting a model assumption. A theorem about full column rank cannot justify an inverse when the data has duplicated columns.

![Universal claim:squares even. Test n=1. Square1 is odd. One counterexample disproves claim.](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.5.py), or save the following complete code at that path. Run `python 33-math-bridge/05-reasoning-proof/examples/33.5.py`.

```python
values = range(1,6)
counterexamples = [n for n in values if n*n % 2 != 0]
print(counterexamples)
print("converse counterexample",6%2==0,6%4==0)
```

Expected output

```text
[1, 3, 5]
converse counterexample True False
```

**Read the result.** One counterexample is enough to disprove a converse. Read the two Boolean results in order and name the implication that the counterexample actually tests.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 33.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>counterexamples</code> | <code>[1, 3, 5]</code> |
| Terminal · final line | <code>converse counterexample True False</code> |

</details>

<a id="lesson-33-5-part-3"></a>

<p class="lesson-band"><strong>Topic 33.5 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-5-step-6"></a>

## 6. Show how to apply the concept to a model

The model can still produce a consistent probability for both calls. The fitted scorer returns about 0.33007 for each. To assess the quality of such probabilities use the held-out Brier score, which reflects more than this one example. [Training split, model choice, evaluation and frozen export](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-33-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Send the requests one after the other. The browser displays 33.0% both times because the saved scorer sees the same inputs. That repeated display is compatible with the observed historical difference. [Sequence diagram and checked request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="lesson-33-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A universal claim says something holds in every case.

**Check your understanding.** Which universal claim do these two calls disprove?

**Try it.** Give a separate claim about the saved scorer that the pair supports, and state why this pair alone does not prove it for every request.

[Check the shared-project answers](../shared-project-answers.md#answer-33-5)

<a id="quiz-33-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Find a counterexample to every even positive integer is a multiple of four. Explain which implication still holds. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.5.md) · [Fresh retry](practice/33.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [33.5.1 State assumptions in a proof](01-state-assumptions-in-a-proof.md)

**You’re ready to continue when you can distinguish a supported example from a universal claim** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.5.1 · Check a Claim and State Its Assumptions](01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof). There you will state the assumptions under which two model predictions must agree.

<!-- learning-navigation: start 33.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 12 of 13 in this chapter**
> 📍 Course step 515 of 579 · Current lesson 33.5
>
> **[Next → 33.5.1 State assumptions in a proof](01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof)**
>
> [← Previous · 33.4.1 Read amplitude,frequency and phase](../04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-5)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.png)

<!-- learning-navigation: end 33.5 bottom -->
