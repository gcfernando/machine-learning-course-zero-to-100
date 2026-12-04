<!-- node-id: 0.5; role: topic -->
# Match a picture with its calculation

**By the end of this unit, you can read a plotted call score and explain what determines its position.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [0 Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) → 0.5 Visuals and Python at Every Learning Level

**Learning map** · [0 · Orientation](../README.md) → 0.5 · Visuals and Python at Every Learning Level. [All planned units and step coverage](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [0 · Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) introduces how to build a pre-call request using only what the caller knows before contact.

**Before you start.** A row is one recorded opportunity to contact a customer. A count of zero means someone knows there were no earlier contacts. A blank means the count is unknown.

<!-- unit-reading-map -->

**In this unit**

[1. Match a picture with its calculation](#lesson-0-5-part-1) · [2. Work it out · Read a plotted call score and explain what determines its position](#lesson-0-5-part-2) · [3. From the saved model to the browser](#lesson-0-5-part-3) · [Practice and answers](#lesson-0-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 0.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 6 of 8 in this chapter**
> 📍 Course step 6 of 579 · Current lesson 0.5
>
> **[Next → 0.6 Build a skill with a small example](../06-learn-from-zero/README.md#build-a-skill-with-a-small-example)**
>
> [← Previous · 0.4 Keep evidence from each checkpoint](../04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-5)

<!-- learning-navigation: end 0.5 top -->

</details>

<a id="lesson-0-5-part-1"></a>

<p class="lesson-band"><strong>Topic 0.5 / Steps 1–3 · Match a picture with its calculation</strong></p>

<a id="lesson-0-5-step-1"></a>

## 1. Introduction: build intuition

Someone shows you two points on a chart and says the higher point means a customer had more prior contacts. Before accepting that reading, look at the axis labels. In this example the vertical positions simply name the calls. You’ll learn to check a visual against its numbers and code.

<a id="lesson-0-5-step-2"></a>

## 2. What it is and why it matters

A **plot** assigns a position or mark to a value. A horizontal axis running from 0 to 2 can measure earlier contacts, while a vertical axis can list distinct events. If we label two events with the same category and position, one mark can hide the other. Giving each event a labeled row keeps both visible.

<a id="lesson-0-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the call row to trace one example on paper. To decide whether a prediction rule works, you will need more rows with known outcomes.

Use a table to look up an exact cell and a plot to notice a pattern across records. For just one value the table often suffices. Here the plot is useful because two different outcomes line up over the same count. Two observations cannot determine how common that pattern is in a population.

<a id="lesson-0-5-part-2"></a>

<p class="lesson-band"><strong>Topic 0.5 / Steps 4–5 · Work it out · Read a plotted call score and explain what determines its position</strong></p>

<a id="lesson-0-5-step-4"></a>

## 4. Show the problem using the messy dataset

| CSV line | Call ID | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes, 0 = no) |
|---|---|---|---|---|
| 4 | call-0-01-0 | 1 | email | 0 |
| 5 | call-0-01-1 | 1 | email | 1 |

Both calls used email and have one recorded prior contact. One customer subscribed after the second opportunity. Distinct event IDs and different eventual outcomes explain why both marks belong on the chart. These are actual rows from the fictional call table. [Source CSV](../../projects/pre-call/data/raw.csv)

![Both email opportunities had one prior contact. One led to a subscription and one did not.](../../assets/figures/pre-call/two-calls.png)

Both email opportunities had one prior contact. One led to a subscription and one did not. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-0-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would moving a table row change that caller’s inputs?

**Worked reasoning.** Follow the ID to the plotted mark. Reordering two intact records changes their display order while preserving their individual scores.

Place each event on its own labeled line. Move one step right for its recorded count. Use a square for the first event and a circle for the second, and write the observed outcome beside each. Read down the vertical line at 1. In `outcome_chart`, the source customer determines which records are plotted. In the check below, equality compares the two input messages field by field.

**Miniature practice.** A miniature meter-reading example asks the same question about plotted gaps.

![Each dot marks one meter reading. The dots from 10 through 18 are close together. The next dot, at 40, is twenty-two units beyond 18.](../../assets/figures/00-start-here-and-choose-a-learning-path/05-visuals-and-python/figures/example.png)

Each dot marks one meter reading. The dots from 10 through 18 are close together. The next dot, at 40, is twenty-two units beyond 18.

```python
print(12 - 10)
print(40 - 18)
```

Run the miniature from the course folder.

```text
python 00-start-here-and-choose-a-learning-path/05-visuals-and-python/examples/worked.py
```

Expected output

```text
2
22
```

[Complete miniature program](examples/worked.py)

**At the call table.** In [the complete orientation program](../../projects/pre-call/orientation.py), the corresponding Python check is `print(inputs(pair[0]) == inputs(pair[1]), [r["subscribed_within_7d"] for r in pair])`. The program reads the CSV before the check. Run `python projects/pre-call/orientation.py` from the course root. [First-time setup](../../projects/pre-call/lesson.md)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 0.5.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>2</code> |
| Terminal · final line | <code>22</code> |

</details>

<a id="lesson-0-5-part-3"></a>

<p class="lesson-band"><strong>Topic 0.5 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-0-5-step-6"></a>

## 6. Show how to apply the concept to a model

A saved model using these two features must return the same estimate for these two requests. That observation checks consistency. A performance measure asks another question: how close are predictions to outcomes across held-out calls? Keep both calls, and keep the customer on one side of the training/test boundary. Changing a marker or a caption has no reason to change a score. [Complete training, split, evaluation and frozen export](../../projects/pre-call/evaluate.py) · [Worked model comparison](../../projects/pre-call/lesson.md#training-and-evaluation)

<a id="lesson-0-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Enter 1 and email. Compare the 33.0% displayed in the browser with the two observed outcomes drawn in the chart. The form sends neither an event ID nor an eventual answer. The server applies the same saved transformation and returns one estimate for this input pair. The chart labels refer to past outcomes; the app label refers to an estimate. [Request and response, diagram and run commands](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser form](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="quiz-0-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Draw marks for readings 11, 13, 15 and 39 on a labeled scale starting at zero. Calculate the last gap in a copy of the program. Describe one source check and one decision you can support now. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The final two values are fifteen and thirty-nine.

</details>

[Worked answer](solutions/answer.md#miniature-practice-solution) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)

<a id="lesson-0-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** You can now reconstruct two marks from the source rows and explain why they line up horizontally.

**Check your understanding.** Does the higher position of a square on this plot mean its contact count was greater?

**Try it.** Read the two values on the horizontal axis under the marks. Predict what happens to the scores if you swap the plotting order.

[Check your answers](solutions/answer.md)

**You’re ready to continue when you can read a plotted call score and explain what determines its position** on the closing exercise and explain how you checked your answer.

**Next unit.** [0.6 · How to Teach Someone Who Has Never Studied Math](../06-learn-from-zero/README.md#build-a-skill-with-a-small-example). There you will count subscriptions in a small set of calls and express the result as a share.

<!-- learning-navigation: start 0.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 6 of 8 in this chapter**
> 📍 Course step 6 of 579 · Current lesson 0.5
>
> **[Next → 0.6 Build a skill with a small example](../06-learn-from-zero/README.md#build-a-skill-with-a-small-example)**
>
> [← Previous · 0.4 Keep evidence from each checkpoint](../04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-5)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/05-visuals-and-python/figures/example.png)

<!-- learning-navigation: end 0.5 bottom -->
