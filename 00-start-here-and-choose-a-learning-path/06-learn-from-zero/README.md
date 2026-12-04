<!-- node-id: 0.6; role: topic -->
# Build a skill with a small example

**By the end of this unit, you can count subscriptions in a small set of calls and express the result as a share.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [0 Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) → 0.6 How to Teach Someone Who Has Never Studied Math

**Learning map** · [0 · Orientation](../README.md) → 0.6 · How to Teach Someone Who Has Never Studied Math. [All planned units and step coverage](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [0 · Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) introduces how to build a pre-call request using only what the caller knows before contact.

**Before you start.** A row is one recorded opportunity to contact a customer. A count of zero means someone knows there were no earlier contacts. A blank means the count is unknown.

<!-- unit-reading-map -->

**In this unit**

[1. Build a skill with a small example](#lesson-0-6-part-1) · [2. Work it out · Count subscriptions in a small set of calls and express the result as a share](#lesson-0-6-part-2) · [3. From the saved model to the browser](#lesson-0-6-part-3) · [Practice and answers](#lesson-0-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 0.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 7 of 8 in this chapter**
> 📍 Course step 7 of 579 · Current lesson 0.6
>
> **[Next → 0.7 Check a lesson before trusting its result](../07-production-and-review/README.md#check-a-lesson-before-trusting-its-result)**
>
> [← Previous · 0.5 Match a picture with its calculation](../05-visuals-and-python/README.md#match-a-picture-with-its-calculation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-6)

<!-- learning-navigation: end 0.6 top -->

</details>

<a id="lesson-0-6-part-1"></a>

<p class="lesson-band"><strong>Topic 0.6 / Steps 1–3 · Build a skill with a small example</strong></p>

<a id="lesson-0-6-step-1"></a>

## 1. Introduction: build intuition

Put two slips of paper on the table, one for each email. Draw a tick on the slip whose outcome is 1. You have already done most of the work of calculating a percentage. By the end you can explain the result before touching a calculator.

<a id="lesson-0-6-step-2"></a>

## 2. What it is and why it matters

A **fraction** compares a part with a whole. Here the whole is two call opportunities and the part is the one followed by a subscription. One out of two is one half. A **percent** expresses the same share per hundred: half of 100 is 50. We write `100 × 1 / 2 = 50%`, where × means multiply and / means divide.

<a id="lesson-0-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the call row to trace one example on paper. To decide whether a prediction rule works, you will need more rows with known outcomes.

Use this calculation to describe a set of known outcomes. Name the set before quoting the percentage. Counting customers answers a different question because the same customer appears twice. If there are zero calls, there is no denominator and the percentage is undefined. If a call’s outcome is still pending, wait for the stated observation window.

<a id="lesson-0-6-part-2"></a>

<p class="lesson-band"><strong>Topic 0.6 / Steps 4–5 · Work it out · Count subscriptions in a small set of calls and express the result as a share</strong></p>

<a id="lesson-0-6-step-4"></a>

## 4. Show the problem using the messy dataset

| CSV line | Call ID | Customer ID | Subscribed within 7 days (1 = yes, 0 = no) |
|---|---|---|---|
| 4 | call-0-01-0 | customer-0-01 | 0 |
| 5 | call-0-01-1 | customer-0-01 | 1 |

Read 0 as an observed no and 1 as an observed yes. Both are known outcomes for historical calls. An empty cell in `prior_contacts` elsewhere in the table has a different meaning. Adding only rows with a yes and forgetting the no gives a misleading denominator. These are actual rows from the fictional call table. [Source CSV](../../projects/pre-call/data/raw.csv)

![Both email opportunities had one prior contact. One led to a subscription and one did not.](../../assets/figures/pre-call/two-calls.png)

Both email opportunities had one prior contact. One led to a subscription and one did not. [Rebuild the figure](../../projects/pre-call/lesson_figures.py)

<a id="lesson-0-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Draw one box for each of four calls and mark two boxes. Use this case to count subscriptions in a small set of calls and express the result as a share.

**Worked reasoning.** What fraction is marked? There are two marks among four boxes, so the recorded share is one half.

Lay out the slips again. Count both slips to get the denominator, then add their outcome values, 0 + 1 = 1. Divide 1 by 2, then multiply by 100. In the complete Python example, `sum` adds the outcomes and `len` counts the calls. It selects the same two identified records as the table.

**Miniature practice.** Two piles of coins give a small counting exercise before you count call outcomes.

![Count two coins in the first row and three in the second. Counting every coin once gives five.](../../assets/figures/00-start-here-and-choose-a-learning-path/06-learn-from-zero/figures/example.png)

Count two coins in the first row and three in the second. Counting every coin once gives five.

```python
print(2 + 3)
```

Run the miniature from the course folder.

```text
python 00-start-here-and-choose-a-learning-path/06-learn-from-zero/examples/worked.py
```

Expected output

```text
5
```

[Complete miniature program](examples/worked.py)

**At the call table.** In [the complete orientation program](../../projects/pre-call/orientation.py), the corresponding Python check is `print(100 * sum(r["subscribed_within_7d"] for r in pair) / len(pair))`. The program reads the CSV before the check. Run `python projects/pre-call/orientation.py` from the course root. [First-time setup](../../projects/pre-call/lesson.md)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 0.6.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>5</code> |

</details>

<a id="lesson-0-6-part-3"></a>

<p class="lesson-band"><strong>Topic 0.6 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-0-6-step-6"></a>

## 6. Show how to apply the concept to a model

The simple comparison model, called a **baseline**, uses this counting method on the training group: 28 positives among 96 calls gives about 29.2%. It sends that same probability for every future call. The fitted model uses both inputs and its separate calibration group. The two-row 50% is an observed fraction for a tiny slice, so there is no basis for installing it as a new model parameter. [Complete training, split, evaluation and frozen export](../../projects/pre-call/evaluate.py) · [Worked model comparison](../../projects/pre-call/lesson.md#training-and-evaluation)

<a id="lesson-0-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

The browser performs one arithmetic operation you can now check. For 1 and email the server sends `probability_subscribed` about 0.33007. Multiplying by 100 gives about 33.007 and rounding gives 33.0%. The displayed 33.0% and your historical two-call 50% answer different questions. Repeatedly clicking Estimate cannot produce a new observed subscription. [Request and response, diagram and run commands](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser form](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="quiz-0-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use three coins in one row and four in another. Draw them, count the total, run the changed program and explain what each input and the output measures. Then deliberately leave out one coin and describe how you would notice. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with three and count four more steps.

</details>

[Worked answer](solutions/answer.md#miniature-practice-solution) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)

<a id="lesson-0-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose a whole, count the part, then scale the fraction to a percentage. Keep the denominator with your result.

**Check your understanding.** What exactly does 50% describe in this exercise?

**Try it.** For the first four valid calls in the CSV, draw one mark per call, circle each positive outcome and compute the observed percentage.

[Check your answers](solutions/answer.md)

**You’re ready to continue when you can count subscriptions in a small set of calls and express the result as a share** on the closing exercise and explain how you checked your answer.

**Next unit.** [0.7 · Course Production and Review](../07-production-and-review/README.md#check-a-lesson-before-trusting-its-result). There you will design a comparison that isolates how the app handles a blank count.

<!-- learning-navigation: start 0.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 7 of 8 in this chapter**
> 📍 Course step 7 of 579 · Current lesson 0.6
>
> **[Next → 0.7 Check a lesson before trusting its result](../07-production-and-review/README.md#check-a-lesson-before-trusting-its-result)**
>
> [← Previous · 0.5 Match a picture with its calculation](../05-visuals-and-python/README.md#match-a-picture-with-its-calculation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-6)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/06-learn-from-zero/figures/example.png)

<!-- learning-navigation: end 0.6 bottom -->
