<!-- node-id: 38; role: chapter -->
# Research and Experimental Practice

**By the end of this unit, you can turn an exploratory improvement into a repeatable comparison.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 38.1 | Topic | [Read and Plan](01-read-and-plan/README.md#read-and-plan) |
| 38.2 | Topic | [Execute and Report](02-execute-and-report/README.md#execute-and-report) |
| 38.3 | Topic | [Advanced Electives](03-advanced-electives/README.md#advanced-electives) |

[Companion files, figures and worked solutions](../docs/companion-files/38.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Research and Experimental Practice](#lesson-38-part-1) · [2. Work it out · Turn an exploratory improvement into a repeatable comparison](#lesson-38-part-2) · [3. Model and app · What observation would count against the claim that the fitted call model improves predictions?](#lesson-38-part-3) · [Practice and answers](#lesson-38-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 1 of 9 in this chapter**
> 📍 Course step 549 of 579 · Current chapter overview 38
>
> **[Next → 38.1 Read and Plan](01-read-and-plan/README.md#read-and-plan)**
>
> [← Previous · 37.2.1 Classify grouped recordings and score a transcript](../37-audio-and-speech-ml/02-audio-tasks/01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 38 top -->

</details>

<a id="lesson-38-part-1"></a>

<p class="lesson-band"><strong>Chapter 38 / Steps 1–3 · Research and Experimental Practice</strong></p>

<a id="lesson-38-step-1"></a>

## 1. Introduction: build intuition

Someone claims a new rule is more accurate. Before looking at its score, write down what would count as evidence against that claim.

One analyst chooses a cutoff after inspecting the final outcomes. Another fixes it first. Which claim can the final cohort still test independently?

<a id="lesson-38-step-2"></a>

## 2. What it is and why it matters

An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

**Chapter guide and learning sequence**

> [!NOTE]
> Design an experiment another person could disagree with and rerun. Use fixed seeds, matched evaluation rows and an alternative explanation to make the claim testable.

- [38.1 Read and Plan](01-read-and-plan/README.md)
- [38.1.1 Turn a Claim Into a Replication Protocol](01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md)
- [38.2 Execute and Report](02-execute-and-report/README.md)
- [38.2.1 Run an Ablation and Write a Negative-Results Report](02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md)
- [38.3 Advanced Electives](03-advanced-electives/README.md)
- [38.3.1 Geospatial ML](03-advanced-electives/01-geospatial-ml.md)
- [38.3.2 Scientific ML](03-advanced-electives/02-scientific-ml.md)
- [38.3.3 Neuro-Symbolic ML](03-advanced-electives/03-neuro-symbolic-ml.md)

[Run the matched ablation and negative-result report](ablation.py).

![Each pair uses identical training and test rows. The added noise sensor increases average held-out mean squared error by about 0.020, with worse performance on four of eight seeds.](../assets/figures/38-research-and-experimental-practice/figures/ablation-by-seed.png)

Each pair uses identical training and test rows. The added noise sensor increases average held-out mean squared error by about 0.020, with worse performance on four of eight seeds. The plotted values come from [ablation.py](ablation.py).

## Sources and review

[Pineau et al., Improving Reproducibility in Machine Learning Research](https://www.jmlr.org/papers/v22/20-303.html).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-38-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Use a reproducible experiment to separate a promising observation from a test of a frozen claim.

Begin with a claim someone else could disprove.

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

<a id="lesson-38-part-2"></a>

<p class="lesson-band"><strong>Chapter 38 / Steps 4–5 · Work it out · Turn an exploratory improvement into a repeatable comparison</strong></p>

<a id="lesson-38-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

<a id="lesson-38-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write down the metric, baseline and direction of improvement before the next test. Use this case to turn an exploratory improvement into a repeatable comparison.

**Worked reasoning.** Fix the data split and repeat on evidence that did not select the original finding.

**Work it through on paper.** Only the previously fixed choice retains that independent check. Record the hypothesis, fitting cohort, metric and candidate before revealing final outcomes.

**Manual calculation or check.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

<a id="lesson-38-part-3"></a>

<p class="lesson-band"><strong>Chapter 38 / Steps 6–7 · Model and app · What observation would count against the claim that the fitted call model improves predictions?</strong></p>

<a id="lesson-38-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the constant and the logistic model using the same allowed training information. Apply each frozen procedure to the same final 96 calls so each difference concerns a common population.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-step-7"></a>

## 7. Show the complete client-application-to-model flow

The model's final probability error can be checked against a constant baseline.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="lesson-38-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Begin with a claim someone else could disprove. The model's final probability error can be checked against a constant baseline.

**Check your understanding.** What observation would count against the claim that the fitted call model improves predictions?

**Try it.** A candidate looks better than the baseline after several exploratory comparisons. How would you turn that observation into a confirmable claim?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-38)

**You’re ready to continue when you can turn an exploratory improvement into a repeatable comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.1 · Read and Plan](01-read-and-plan/README.md#read-and-plan). There you will list the conditions needed to interpret a replication attempt.

<!-- learning-navigation: start 38 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 1 of 9 in this chapter**
> 📍 Course step 549 of 579 · Current chapter overview 38
>
> **[Next → 38.1 Read and Plan](01-read-and-plan/README.md#read-and-plan)**
>
> [← Previous · 37.2.1 Classify grouped recordings and score a transcript](../37-audio-and-speech-ml/02-audio-tasks/01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 38 bottom -->
