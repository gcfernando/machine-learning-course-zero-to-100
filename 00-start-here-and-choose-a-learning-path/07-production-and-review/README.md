<!-- node-id: 0.7; role: topic -->
# Check a lesson before trusting its result

**By the end of this unit, you can design a comparison that isolates how the app handles a blank count.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [0 Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) → 0.7 Course Production and Review

**Learning map** · [0 · Orientation](../README.md) → 0.7 · Course Production and Review. [All planned units and step coverage](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [0 · Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) introduces how to build a pre-call request using only what the caller knows before contact.

**Before you start.** A row is one recorded opportunity to contact a customer. A count of zero means someone knows there were no earlier contacts. A blank means the count is unknown.

<!-- unit-reading-map -->

**In this unit**

[1. Check a lesson before trusting its result](#lesson-0-7-part-1) · [2. Work it out · Design a comparison that isolates how the app handles a blank count](#lesson-0-7-part-2) · [3. From the saved model to the browser](#lesson-0-7-part-3) · [Practice and answers](#lesson-0-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 0.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 8 of 8 in this chapter**
> 📍 Course step 8 of 579 · Current lesson 0.7
>
> **[Next → 1 Programming and tooling](../../01-prerequisites-programming-and-tooling/README.md#programming-and-tooling)**
>
> [← Previous · 0.6 Build a skill with a small example](../06-learn-from-zero/README.md#build-a-skill-with-a-small-example)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-7)

<!-- learning-navigation: end 0.7 top -->

</details>

<a id="lesson-0-7-part-1"></a>

<p class="lesson-band"><strong>Topic 0.7 / Steps 1–3 · Check a lesson before trusting its result</strong></p>

<a id="lesson-0-7-step-1"></a>

## 1. Introduction: build intuition

A reviewer sees 29.5% for a blank count and wonders whether the form quietly substituted zero. The same printed percentage can hide different calculations. You’ll learn to review a prediction by testing inputs that separate two explanations.

<a id="lesson-0-7-step-2"></a>

## 2. What it is and why it matters

A **probe** is a deliberately constructed input with a known property you can check. A **review** compares an independent expectation with what actually happens. Here you know the model’s saved middle count is 3. If a missing count takes that value, two otherwise identical requests, one blank and one with 3, must produce the same unrounded score.

<a id="lesson-0-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the call row to trace one example on paper. To decide whether a prediction rule works, you will need more rows with known outcomes.

Use a small probe when a change can be checked without knowing a future outcome. Compare exact response values for computation, formatted text for display and a separate held-out set for statistical performance. A pair of matching screenshots would be insufficient to tell apart two nearby probabilities rounded to one decimal place.

<a id="lesson-0-7-part-2"></a>

<p class="lesson-band"><strong>Topic 0.7 / Steps 4–5 · Work it out · Design a comparison that isolates how the app handles a blank count</strong></p>

<a id="lesson-0-7-step-4"></a>

## 4. Show the problem using the messy dataset

| CSV line | Call ID | Channel | Prior contacts (count) | Subscribed within 7 days (1 = yes, 0 = no) |
|---|---|---|---|---|
| 2 | call-0-00-0 | phone | blank | 1 |
| 8 | call-0-03-0 | email | 3 | 1 |

The blank comes from the first observed phone record. The original record with a known count of 3 uses email. Comparing these two original rows would also change the channel. To isolate one feature, construct a phone/3 probe and label it as such. These are actual rows from the fictional call table. [Source CSV](../../projects/pre-call/data/raw.csv)

<a id="lesson-0-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** What should stay fixed when comparing a blank with zero?

**Worked reasoning.** Keep the channel and model version fixed. Otherwise a score difference could come from either change.

Start with the first raw phone row. Make a copy of its request and set only the unknown count to the saved value 3. Predict both. Compare the entire returned objects before rounding. Then construct a zero-count phone probe to check that the test could distinguish a different treatment. Blank and 3 both give about 0.294899; zero gives about 0.348396.

**Miniature practice.** Four parcels and eight parcels give a total a reviewer can check without software.

![The shared fixture is four and eight parcels. The hand calculation, the image and the correct script all produce twelve parcels.](../../assets/figures/00-start-here-and-choose-a-learning-path/07-production-and-review/figures/example.png)

The shared fixture is four and eight parcels. The hand calculation, the image and the correct script all produce twelve parcels.

```python
print(4 + 8)
print(12 == 4 + 8)
```

Run the miniature from the course folder.

```text
python 00-start-here-and-choose-a-learning-path/07-production-and-review/examples/worked.py
```

Expected output

```text
12
True
```

[Complete miniature program](examples/worked.py)

**At the call table.** In [the complete orientation program](../../projects/pre-call/orientation.py), the corresponding Python check is `print(result == predict(model, dict(request, prior_contacts=int(model["median"]))))`. The program reads the CSV before the check. Run `python projects/pre-call/orientation.py` from the course root. [First-time setup](../../projects/pre-call/lesson.md)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 0.7.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>12</code> |
| Terminal · final line | <code>True</code> |

</details>

<a id="lesson-0-7-part-3"></a>

<p class="lesson-band"><strong>Topic 0.7 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-0-7-step-6"></a>

## 6. Show how to apply the concept to a model

Review has two independent parts. Re-running `evaluate.py` checks that the fitted preprocessing and model agree with the saved numerical artifact on a declared grid. Running the two-request probe checks the server’s interpretation of a missing value. Neither comparison proves that the model works on real customers. In the held-out synthetic group the simple baseline achieved a smaller average squared probability error. [Complete training, split, evaluation and frozen export](../../projects/pre-call/evaluate.py) · [Worked model comparison](../../projects/pre-call/lesson.md#training-and-evaluation)

<a id="lesson-0-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

![Browser sends a request. Validation precedes saved preprocessing and prediction. A response carries the result back to the display.](../../assets/figures/pre-call/request-flow.png)

In the shared flow, inspect the payload at box 2 and the full response at box 6. Blank phone and phone/3 both display 29.5%, whereas phone/0 displays 34.8%. An unavailable server triggers an error message. Compare the actual response before blaming the trained model for a display issue. A local demonstration with fictional data and no operational monitoring is suitable for learning. [Request and response, diagram and run commands](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser form](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="quiz-0-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A lesson declares three and seven parcels. Its image says ten and its program adds three and eight. Run the program as written, then write a correction report with the input contract, expected result, observed result and affected material to recheck. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Check the raw inputs before deciding which output to change.

</details>

[Worked answer](solutions/answer.md#miniature-practice-solution) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)

<a id="lesson-0-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A good probe changes one thing, states the expected relationship in advance and tests it before display rounding.

**Check your understanding.** Why is the real email/3 row a poor control for the real blank/phone row?

**Try it.** Describe a three-request review of blank handling, including the fields to hold fixed and the two comparisons you expect.

[Check your answers](solutions/answer.md)

**You’re ready to continue when you can design a comparison that isolates how the app handles a blank count** on the closing exercise and explain how you checked your answer.

**Next unit.** [1 · Prerequisites: Programming and Tooling](../../01-prerequisites-programming-and-tooling/README.md#programming-and-tooling). There you will separate the work Python does during training from the work it repeats for one incoming call.

<!-- learning-navigation: start 0.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 8 of 8 in this chapter**
> 📍 Course step 8 of 579 · Current lesson 0.7
>
> **[Next → 1 Programming and tooling](../../01-prerequisites-programming-and-tooling/README.md#programming-and-tooling)**
>
> [← Previous · 0.6 Build a skill with a small example](../06-learn-from-zero/README.md#build-a-skill-with-a-small-example)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-7)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/07-production-and-review/figures/example.png)

<!-- learning-navigation: end 0.7 bottom -->
