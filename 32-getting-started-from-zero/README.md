<!-- node-id: 32; role: chapter -->
# Getting started from zero

**By the end of this unit, you can run a supplied prediction and explain what the displayed number means.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 32.1 | Topic | [Find a saved program](01-files-and-folders/README.md#find-a-saved-program) |
| 32.2 | Topic | [Check that your interpreter runs](02-python-setup/README.md#check-that-your-interpreter-runs) |
| 32.3 | Topic | [Choose an action from an item count](03-first-prediction/README.md#choose-an-action-from-an-item-count) |
| 32.4 | Topic | [Plan a useful second attempt](04-entry-diagnostic/README.md#plan-a-useful-second-attempt) |

[Companion files, figures and worked solutions](../docs/companion-files/32.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A file holds saved information. Its path identifies its folder and name. An editor changes text, and a terminal is a window for typing commands.

<!-- unit-reading-map -->

**In this unit**

[1. Getting started from zero](#lesson-32-part-1) · [2. Work it out · Run a supplied prediction and explain what the displayed number means](#lesson-32-part-2) · [3. Model and app · How does a saved program participate when you submit two numbers or names in a form?](#lesson-32-part-3) · [Practice and answers](#lesson-32-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 32 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 1 of 10 in this chapter**
> 📍 Course step 494 of 579 · Current chapter overview 32
>
> **[Next → 32.1 Find a saved program](01-files-and-folders/README.md#find-a-saved-program)**
>
> [← Previous · 31.5.1 Document Portfolio Evidence](../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 32 top -->

</details>

<a id="lesson-32-part-1"></a>

<p class="lesson-band"><strong>Chapter 32 / Steps 1–3 · Getting started from zero</strong></p>

<a id="lesson-32-step-1"></a>

## 1. Introduction: build intuition

You have the course folder open and a browser ready. Start by locating the file containing the instructions the computer will actually run.

You want to send one input through the project for the first time. What would you enter for a known count of one and planned email?

<a id="lesson-32-step-2"></a>

## 2. What it is and why it matters

A file stores information under a name. A folder groups files. A Python interpreter reads and executes a Python program. A terminal is where you type a command to start it.

**Chapter guide and learning sequence**

[Course home](../README.md)

Start with reading and counting skills. You will find a saved file, run Python, make a manual prediction, and choose a rule using examples. Work through the pages below in order. Allow about 20 minutes for setup, 25 for reading, and 30 for practice. Compute time is under one second for each starter script on the build machine.

1. [Files and folders](01-files-and-folders/README.md)
2. [Python setup](02-python-setup/README.md)
3. [Count parcels and compare time units](../33-math-bridge/01-arithmetic/README.md)
4. [First prediction](03-first-prediction/README.md)
5. [Learn a rule](03-first-prediction/02-learn-a-rule.md)

Finish by explaining why order D is a false alarm and why training and evaluation rows have different jobs. Run the two scripts without copying a worked quiz answer. If this is difficult, repeat the corresponding section and fresh retry. Record the lesson ID, attempt date, result, confusion, and next review date in your own study notes. Revisit the quiz after one day and again after one week.

Use the [entry diagnostic](04-entry-diagnostic/README.md) to plan a later review.


[Current gap audit](evidence/gap-audit.md) ? [Executable audit](verify.py)

<a id="lesson-32-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Start with a visible result that you can reproduce. Study the application internals later when you need to explain where its score comes from.

Begin with a known example when paths, terminals and the difference between code and output are new.

Imagine entering a count in a form for the first time.

Run input checks ahead of the stored imputer and encoder. Reject impossible values before they can be given a plausible-looking probability.

<a id="lesson-32-part-2"></a>

<p class="lesson-band"><strong>Chapter 32 / Steps 4–5 · Work it out · Run a supplied prediction and explain what the displayed number means</strong></p>

<a id="lesson-32-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

<a id="lesson-32-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Open the local demonstration and use a known count and channel. Use this case to run a supplied prediction and explain what the displayed number means.

**Worked reasoning.** If it displays 33%, read that as an estimated chance for the stated event, not a promise about this caller.

**Work it through on paper.** Enter 1 in the count field and email in the channel field. The model version in the response identifies the saved rule. You can compare the returned probability with the percentage on the screen.

**Manual calculation or check.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

<a id="lesson-32-part-3"></a>

<p class="lesson-band"><strong>Chapter 32 / Steps 6–7 · Model and app · How does a saved program participate when you submit two numbers or names in a form?</strong></p>

<a id="lesson-32-step-6"></a>

## 6. Show how to apply the concept to a model

Running the saved demonstration can establish that the pieces are connected. Judging the quality of its estimates needs calls with known outcomes.

<details markdown="1"><summary>How the saved training procedure works</summary>

Run input checks ahead of the stored imputer and encoder. Reject impossible values before they can be given a plausible-looking probability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

</details>

<a id="lesson-32-step-7"></a>

## 7. Show the complete client-application-to-model flow

On the form, choose email and one earlier contact. The browser sends those fields. The server checks them, applies the saved preparation, scores the call and returns a probability. The browser displays 33.0%.

<details markdown="1"><summary>Inspect the request, response and backend files</summary>

Follow the saved file that turns the submitted values into a response.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 1,
      "channel": "email"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.3300667101918393,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

</details>

<a id="lesson-32-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Imagine entering a count in a form for the first time. Follow the saved file that turns the submitted values into a response.

**Check your understanding.** How does a saved program participate when you submit two numbers or names in a form?

**Try it.** How would you check a pre-call prediction without writing a model from scratch?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-32)

**You’re ready to continue when you can run a supplied prediction and explain what the displayed number means** on the closing exercise and explain how you checked your answer.

**Next unit.** [32.1 · Files, Folders and the Working Directory](01-files-and-folders/README.md#find-a-saved-program). There you will identify a saved program by its folder and filename.

<!-- learning-navigation: start 32 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 1 of 10 in this chapter**
> 📍 Course step 494 of 579 · Current chapter overview 32
>
> **[Next → 32.1 Find a saved program](01-files-and-folders/README.md#find-a-saved-program)**
>
> [← Previous · 31.5.1 Document Portfolio Evidence](../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 32 bottom -->
