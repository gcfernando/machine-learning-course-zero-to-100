# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-31"></a>

## 31 · Practical Projects and Real-World Applications

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What evidence would let another learner challenge your project result? | A portfolio project needs a question another person can test. Use the frozen call predictor and baseline to demonstrate what the evidence supports. |
| Practice | What would make a subscription-prediction portfolio project reproducible for a learner who has never seen it? | Provide the question, synthetic data and generation rule, exact split, runnable fitting and serving commands, frozen artifact, reference request and expected output. |

**Project check.** The output includes `model_brier` = `0.215159`.

[Return to the lesson](README.md#practical-projects-and-real-world-applications)

<a id="answer-31-1"></a>

## 31.1 · Beginner Projects

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which small deliverables make a first project reproducible? | Start with counts, a constant baseline and one repeatable prediction. Four real rows from a synthetic file are enough for a first manual check. |
| Practice | Choose the smallest end-to-end demonstration for a first project using the shared calls. | Read one raw row, identify its two permitted inputs, send a valid request and explain the returned probability and decision. Compare with the saved model version. |

**Project check.** The output includes `share` = `0.5`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-beginner-projects/solutions/31-1.md).

[Return to the lesson](01-beginner-projects/README.md#beginner-projects)

<a id="answer-31-2"></a>

## 31.2 · Intermediate Projects

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could an intermediate project compare more models without spending its final test? | Extend the project with a training-only comparison while keeping later calibration, policy and final cohorts untouched. |
| Practice | What extra comparison turns a working first predictor into an intermediate model-selection project? | Fit a training-only baseline and a candidate, score the same held-out customers, and explain the metric difference and its limitations. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-intermediate-projects/solutions/31-2.md).

[Return to the lesson](02-intermediate-projects/README.md#intermediate-projects)

<a id="answer-31-3"></a>

## 31.3 · Advanced / Production Projects

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What must a production-oriented portfolio example show in addition to an estimate? | Show reproducible inputs, saved transformations and a visible failure path before calling a prototype ready for a production review. |
| Practice | The browser demo works on one laptop. What extra evidence would a production-oriented capstone need? | Define load and failure requirements, ownership, monitoring, access controls, release and rollback procedures, and demonstrate them under representative conditions. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-advanced-production-projects/solutions/31-3.md).

[Return to the lesson](03-advanced-production-projects/README.md#advanced-production-projects)

<a id="answer-31-4"></a>

## 31.4 · Real-World Application Areas

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which domain-specific assumptions matter when transferring this project? | Translating the project to a new application requires checking when that application's measurements arrive and what its outcomes mean. |
| Practice | A team wants to adapt the call app to predict late deliveries. Which definitions must change before reusing its pipeline? | Define the new observation, decision time, outcome window, permitted fields, units and costs. Preserve the leakage-safe workflow while fitting to the new task. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-real-world-application-areas/solutions/31-4.md).

[Return to the lesson](04-real-world-application-areas/README.md#real-world-application-areas)

<a id="answer-31-5"></a>

## 31.5 · Building a Portfolio and Professional Practice

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should a portfolio report if the constant baseline beats the trained model? | Report the negative result alongside the working interface. A baseline can be more accurate even when the trained project runs correctly. |
| Practice | Your portfolio shows a single favorable score. What accompanying evidence lets a reader judge the result? | Identify the baseline, evaluation cohort, metric, unsuccessful comparisons and known limitations, and provide instructions to reproduce the reported number. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-building-a-portfolio-and-professional-practice/solutions/31-5.md).

[Return to the lesson](05-building-a-portfolio-and-professional-practice/README.md#building-a-portfolio-and-professional-practice)

<a id="answer-31-5-1"></a>

## 31.5.1 · Document Portfolio Evidence

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can a reader reproduce the result illustrated by a particular screenshot? | A portfolio reader should be able to reproduce the specific version behind a screenshot and check it with a named input. |
| Practice | A reviewer can run your code but cannot identify which dataset generated the screenshot. Which missing artifacts would you add? | Link the data and model versions or fingerprints, exact input, run command and output. A screenshot alone cannot identify the experiment. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-building-a-portfolio-and-professional-practice/solutions/31-5-1.md).

[Return to the lesson](05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence)
