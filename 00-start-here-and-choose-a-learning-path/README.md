<!-- node-id: 0; role: chapter -->
# Start here and choose a learning path

**By the end of this unit, you can build a pre-call request using only what the caller knows before contact.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

## Numbered learning map

1. **0.1** [Find the page that teaches your next skill](01-how-the-course-is-organized/README.md)
2. **0.2** [Choose the next required step](02-exact-default-path/README.md)
3. **0.3** [Pick a specialization after its bridge](03-specialization-paths/README.md)
4. **0.4** [Keep evidence from each checkpoint](04-checkpoints-and-projects/README.md)
5. **0.5** [Match a picture with its calculation](05-visuals-and-python/README.md)
6. **0.6** [Build a skill with a small example](06-learn-from-zero/README.md)
7. **0.7** [Check a lesson before trusting its result](07-production-and-review/README.md)

You can begin by reading a small table on paper. The chapter overview is unit 0. Its seven child topics use the same synthetic customer-contact project. [Course-wide map and step coverage](../docs/seven-step-coverage.md)

[Companion files, figures and worked solutions](../docs/companion-files/00.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A row is one recorded opportunity to contact a customer. A count of zero means someone knows there were no earlier contacts. A blank means the count is unknown.

<!-- unit-reading-map -->

**In this unit**

[1. Start here and choose a learning path](#lesson-0-part-1) · [2. Work it out · Build a pre-call request using only what the caller knows before contact](#lesson-0-part-2) · [3. From the saved model to the browser](#lesson-0-part-3) · [Practice and answers](#lesson-0-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 0 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 1 of 8 in this chapter**
> 📍 Course step 1 of 579 · Current chapter overview 0
>
> **[Next → 0.1 Find the page that teaches your next skill](01-how-the-course-is-organized/README.md#find-the-page-that-teaches-your-next-skill)**
>
> [← Previous · Course README](../README.md)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 0 top -->

</details>

<a id="lesson-0-part-1"></a>

<p class="lesson-band"><strong>Chapter 0 / Steps 1–3 · Start here and choose a learning path</strong></p>

<a id="lesson-0-step-1"></a>

## 1. Introduction: build intuition

Imagine an empty box on a form asking how many times a customer has been contacted. Would you type zero? Zero says someone knows there were no contacts. An empty box says the count is unknown. By the end of this chapter you can follow that difference all the way to a prediction on screen.

The contact-count box is empty. What would the form say if you typed zero?

<a id="lesson-0-step-2"></a>

## 2. What it is and why it matters

A **record** describes one event. A **feature** is a fact available when you make a prediction. A **target** is the answer you hope to predict. Here one record describes a chance to call or email a customer. We have two features, the count of earlier contacts and the planned channel. Our target is whether the customer subscribes within seven days. A **model** is a rule learned from examples. It estimates the chance of subscription before the contact starts.

<a id="lesson-0-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the call row to trace one example on paper. To decide whether a prediction rule works, you will need more rows with known outcomes.

Start here if a spreadsheet is familiar but the journey from a row to an app feels mysterious. You can trace the example on paper before installing Python. Use the main route to study the whole subject in order. Use the optional beginner route when an operation such as saving a script or reading a fraction gets in the way.

<a id="lesson-0-part-2"></a>

<p class="lesson-band"><strong>Chapter 0 / Steps 4–5 · Work it out · Build a pre-call request using only what the caller knows before contact</strong></p>

<a id="lesson-0-step-4"></a>

## 4. Show the problem using the messy dataset

| CSV line | Call ID | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes, 0 = no) |
|---|---|---|---|---|
| 2 | call-0-00-0 | blank | phone | 1 |
| 3 | call-0-00-1 | blank | phone | 0 |
| 4 | call-0-01-0 | 1 | email | 0 |

The first two calls leave the same count blank. Their eventual answers differ. Even an accurately copied row contains information the person making a new prediction cannot yet know. These are actual rows from the fictional call table. [Source CSV](../projects/pre-call/data/raw.csv)

<a id="lesson-0-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would an empty contact box tell you that nobody has called?

**Worked reasoning.** A blank leaves the history unknown. Send a missing count and the planned channel. The subscription answer arrives later.

**Work it through on paper.** A blank box travels as a missing value. Zero travels as a measured count. Keep the two requests separate even when every other field agrees.

Take the first row. Keep the planned channel, copy the blank count as `null` (the request format’s word for a missing value), and leave out the eventual subscription. Add the contract name so the server can recognize the message. The identifier stays in the source table for tracing. The after-value is a request with just three named fields.

**At the call table.** In [the complete orientation program](../projects/pre-call/orientation.py), the corresponding Python check is `print(inputs(rows[0]))`. The program reads the CSV before the check. Run `python projects/pre-call/orientation.py` from the course root. [First-time setup](../projects/pre-call/lesson.md)

    import csv
    from pathlib import Path

    with Path('projects/pre-call/data/raw.csv').open(newline='', encoding='utf-8') as source:
        first_call = next(csv.DictReader(source))
    print(first_call['channel'], repr(first_call['prior_contacts']))

From the course root this prints `phone ''`. The two quotes show an empty string. The complete program converts that string to a missing value.

<a id="lesson-0-part-3"></a>

<p class="lesson-band"><strong>Chapter 0 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-0-step-6"></a>

## 6. Show how to apply the concept to a model

Training means using past examples with known answers to choose a rule. Testing means trying the finished rule on separate examples. The project keeps four groups of 96 calls in calendar order. The first fits the model and chooses the middle observed training count, 3, to stand in for unknown counts. The second adjusts probability estimates, the third chooses when to act, and the fourth measures the result. Each customer belongs to one group. This keeps future records out of earlier decisions. [Complete training, split, evaluation and frozen export](../projects/pre-call/evaluate.py) · [Worked model comparison](../projects/pre-call/lesson.md#training-and-evaluation)

<a id="lesson-0-step-7"></a>

## 7. Show the complete client-application-to-model flow

![Browser sends a request. Validation precedes saved preprocessing and prediction. A response carries the result back to the display.](../assets/figures/pre-call/request-flow.png)

At box 1 leave the count blank and choose phone. The request carries `null`. The server validates the fields, applies the saved replacement 3, and estimates a probability, a number from 0 to 1. The browser shows **29.5%** after rounding. Type a negative count and the form asks for a correction. The local demo uses synthetic calls throughout. [Request and response, diagram and run commands](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser form](../projects/pre-call/index.html) · [FastAPI backend](../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../projects/pre-call/service.py)

<a id="lesson-0-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** You can now name the event, its two inputs and its eventual answer. You can follow an unknown count from the table to the screen.

## Chapter checkpoint

**Check your understanding.** Why would typing zero into the blank first row change its meaning?

**Try it.** Build the three-field request for call-0-01-0. Identify one field available later that you must leave out.

[Check your answers](solutions.md)

**You’re ready to continue when you can build a pre-call request using only what the caller knows before contact** on the closing exercise and explain how you checked your answer.

**Next unit.** [0.1 · How the Course Is Organized](01-how-the-course-is-organized/README.md#find-the-page-that-teaches-your-next-skill). There you will find one recorded outcome by its file, call ID and column.

<!-- learning-navigation: start 0 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 1 of 8 in this chapter**
> 📍 Course step 1 of 579 · Current chapter overview 0
>
> **[Next → 0.1 Find the page that teaches your next skill](01-how-the-course-is-organized/README.md#find-the-page-that-teaches-your-next-skill)**
>
> [← Previous · Course README](../README.md)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 0 bottom -->
