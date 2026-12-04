<!-- node-id: 0.4; role: topic -->
# Keep evidence from each checkpoint

**By the end of this unit, you can use the audit to distinguish a repeated delivery from another call.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [0 Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) → 0.4 Connected Checkpoints and Projects

**Learning map** · [0 · Orientation](../README.md) → 0.4 · Connected Checkpoints and Projects. [All planned units and step coverage](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [0 · Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) introduces how to build a pre-call request using only what the caller knows before contact.

**Before you start.** A row is one recorded opportunity to contact a customer. A count of zero means someone knows there were no earlier contacts. A blank means the count is unknown.

<!-- unit-reading-map -->

**In this unit**

[1. Keep evidence from each checkpoint](#lesson-0-4-part-1) · [2. Work it out · Use the audit to distinguish a repeated delivery from another call](#lesson-0-4-part-2) · [3. From the saved model to the browser](#lesson-0-4-part-3) · [Practice and answers](#lesson-0-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 0.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 5 of 8 in this chapter**
> 📍 Course step 5 of 579 · Current lesson 0.4
>
> **[Next → 0.5 Match a picture with its calculation](../05-visuals-and-python/README.md#match-a-picture-with-its-calculation)**
>
> [← Previous · 0.3 Pick a specialization after its bridge](../03-specialization-paths/README.md#pick-a-specialization-after-its-bridge)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-4)

<!-- learning-navigation: end 0.4 top -->

</details>

<a id="lesson-0-4-part-1"></a>

<p class="lesson-band"><strong>Topic 0.4 / Steps 1–3 · Keep evidence from each checkpoint</strong></p>

<a id="lesson-0-4-step-1"></a>

## 1. Introduction: build intuition

You open a file with 388 rows and a colleague gives you back 384. Four rows have gone somewhere. Before asking whether the model is any good, you need an account of those four. This unit teaches you how to leave enough evidence for someone else to check your work.

<a id="lesson-0-4-step-2"></a>

## 2. What it is and why it matters

A **checkpoint** is a test of a claim at a particular stage. For the cleaning checkpoint, every source record must have a disposition, meaning a recorded decision about where it went. The cleaner accepts a valid first occurrence, records an exact copy as a replay, and sets aside an invalid record for review. A count alone cannot show whether two records describe the same call.

<a id="lesson-0-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the call row to trace one example on paper. To decide whether a prediction rule works, you will need more rows with known outcomes.

Use a checkpoint after importing data and before training. Use a saved prediction and its version after fitting. A screenshot is helpful for reviewing the display, but it does not let a colleague count the raw rows or rerun the model. Save the input, rule, command, and observed result together.

| Checkpoint | Demonstration and location |
|---|---|
| START | Run and change the first prediction in 32.3.1; choose a rule in 32.3.2. |
| CLEAN | Account for every raw report and save the training rule in Chapter 40. |
| FIT | Compare a fitted model with a simple baseline and prove the split in 2.1.4, 9.4.3 and 10.1–10.3. |
| DECIDE | State the positive outcome, real class mix, action costs and chosen rule in 7.6.1, 15.1.5 and 39.3.1. |
| EXPLAIN | Scope an explanation and check an update in 16.6.1, 18.1.5 and 18.3.6. |
| SERVE | Run the two capstones in 39.3, diagnose schema errors, reload trusted artifacts, reconcile later outcomes and rehearse rollback. |

<a id="lesson-0-4-part-2"></a>

<p class="lesson-band"><strong>Topic 0.4 / Steps 4–5 · Work it out · Use the audit to distinguish a repeated delivery from another call</strong></p>

<a id="lesson-0-4-step-4"></a>

## 4. Show the problem using the messy dataset

| CSV line | Call ID | Prediction time (UTC) | Prior contacts (count) | Channel |
|---|---|---|---|---|
| 2 | call-0-00-0 | 2025-01-01T00:00:00+00:00 | blank | phone |
| 386 | call-0-00-0 | 2025-01-01T00:00:00+00:00 | blank | phone |
| 388 | malformed-1 | yesterday | blank | phone |
| 389 | malformed-2 | 2025-01-01T00:00:00+00:00 | -3 | phone |

The first call is replayed later with an identical payload. The `yesterday` date lacks the required unambiguous timestamp. The last row contains −3 earlier contacts. Retain the reasons for these decisions so a reader can distinguish a copied record from a bad count. These are actual rows from the fictional call table. [Source CSV](../../projects/pre-call/data/raw.csv)

![Of 388 raw rows, 384 were accepted, two repeated a call and two failed validation.](../../assets/figures/pre-call/intake.png)

Of 388 raw rows, 384 were accepted, two repeated a call and two failed validation. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-0-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** What if two lines have the same customer?

**Worked reasoning.** Compare their call IDs. Two opportunities may belong to one person. Repeated delivery of the same event deserves a separate audit entry.

For this four-row slice, mark the first row accepted, the second a replay and the final two for review. Count them by hand: 1 + 1 + 2 = 4. Across the complete input, the same procedure gives 384 + 2 + 2 = 388. In the program, `Counter` counts each disposition in the audit. Inspect the records behind a count if a total surprises you.

**Miniature practice.** A seven-record miniature lets you check the accounting rule with small numbers.

![Count every raw report once. Five accepted, one duplicate and one quarantined report account for all seven inputs.](../../assets/figures/00-start-here-and-choose-a-learning-path/04-checkpoints-and-projects/figures/example.png)

Count every raw report once. Five accepted, one duplicate and one quarantined report account for all seven inputs.

```python
print(5 + 1 + 1)
print(7 == 5 + 1 + 1)
```

Run the miniature from the course folder.

```text
python 00-start-here-and-choose-a-learning-path/04-checkpoints-and-projects/examples/worked.py
```

Expected output

```text
7
True
```

[Complete miniature program](examples/worked.py)

**At the call table.** In [the complete orientation program](../../projects/pre-call/orientation.py), the corresponding Python check is `print(dict(Counter(entry["status"] for entry in audit)))`. The program reads the CSV before the check. Run `python projects/pre-call/orientation.py` from the course root. [First-time setup](../../projects/pre-call/lesson.md)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 0.4.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>7</code> |
| Terminal · final line | <code>True</code> |

</details>

<a id="lesson-0-4-part-3"></a>

<p class="lesson-band"><strong>Topic 0.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-0-4-step-6"></a>

## 6. Show how to apply the concept to a model

The split starts with 384 accepted calls. Four groups of 96 account for all of them. The 96 fitting rows set the missing-value replacement, and the final 96 measure the frozen model. This checkpoint prevents a copied observation from silently adding weight in training. Row accounting alone cannot establish predictive accuracy. [Complete training, split, evaluation and frozen export](../../projects/pre-call/evaluate.py) · [Worked model comparison](../../projects/pre-call/lesson.md#training-and-evaluation)

<a id="lesson-0-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The offline audit and online validation share a practical question: can this number represent prior contacts? Send a constructed probe with −3 and phone directly to the endpoint. Validation returns HTTP 400 with a readable error before scoring. The browser prevents that submission locally. A rejected request creates no estimated chance or action. [Request and response, diagram and run commands](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser form](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="quiz-0-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A new file has nine reports, six accepted, two duplicate and one quarantined. Account for all reports by hand and in a copy of the code. List the minimum evidence you would keep to reproduce the cleaning decision. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Count the three output categories and compare their sum with nine.

</details>

[Worked answer](solutions/answer.md#miniature-practice-solution) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)

<a id="lesson-0-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A reproducible checkpoint accounts for every record and retains enough evidence to explain one decision.

**Check your understanding.** Why would recording only “four rows removed” make a later investigation harder?

**Try it.** Find both exact replays in the audit and give their source line numbers. Explain how you counted the header.

[Check your answers](solutions/answer.md)

**You’re ready to continue when you can use the audit to distinguish a repeated delivery from another call** on the closing exercise and explain how you checked your answer.

**Next unit.** [0.5 · Visuals and Python at Every Learning Level](../05-visuals-and-python/README.md#match-a-picture-with-its-calculation). There you will read a plotted call score and explain what determines its position.

<!-- learning-navigation: start 0.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 5 of 8 in this chapter**
> 📍 Course step 5 of 579 · Current lesson 0.4
>
> **[Next → 0.5 Match a picture with its calculation](../05-visuals-and-python/README.md#match-a-picture-with-its-calculation)**
>
> [← Previous · 0.3 Pick a specialization after its bridge](../03-specialization-paths/README.md#pick-a-specialization-after-its-bridge)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-4)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/04-checkpoints-and-projects/figures/example.png)

<!-- learning-navigation: end 0.4 bottom -->
