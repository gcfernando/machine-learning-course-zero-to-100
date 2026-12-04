<!-- node-id: 17.4; role: topic -->
# Enforce security at the tool and artifact boundary

**By the end of this unit, you can decide how a service should handle a model that fails its integrity check.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → 17.4 Security of ML Systems

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17 · Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) introduces how to identify who can review, correct and communicate a disputed contact decision.

**Before you start.** A policy specifies an action. Accountability means that someone is assigned to examine that action and can respond when it is disputed. [Revisit 5.1 · Problem Definition](../../05-problem-framing-and-data-collection/01-problem-definition/README.md#define-the-decision-before-fitting-a-model).

<!-- unit-reading-map -->

**In this unit**

[1. Enforce security at the tool and artifact boundary](#lesson-17-4-part-1) · [2. Work it out · Decide how a service should handle a model that fails its integrity check](#lesson-17-4-part-2) · [3. Model and app · What should the service do when model integrity verification fails?](#lesson-17-4-part-3) · [Practice and answers](#lesson-17-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 10 of 11 in this chapter**
> 📍 Course step 315 of 579 · Current lesson 17.4
>
> **[Next → 17.5 Plan abstention, robustness and resource evidence](../05-safety/README.md#plan-abstention-robustness-and-resource-evidence)**
>
> [← Previous · 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-4)

<!-- learning-navigation: end 17.4 top -->

</details>

<a id="lesson-17-4-part-1"></a>

<p class="lesson-band"><strong>Topic 17.4 / Steps 1–3 · Enforce security at the tool and artifact boundary</strong></p>

<a id="lesson-17-4-step-1"></a>

## 1. Introduction: build intuition

Could retrieved text authorize an action?

Validate the trusted artifact before loading it and reject unexpected request fields.

<a id="lesson-17-4-step-2"></a>

## 2. What it is and why it matters

Treat documents and model output as untrusted input. Direct or indirect prompt injection can try to cross a permission boundary; evaluate tool requests against independent application policy. Validate structured outputs before use. Protect retrieval permissions and avoid exposing sensitive records in prompts or logs.

Classical threats include test-time adversarial perturbations,data poisoning,backdoors and model extraction. FGSM and PGD are gradient-based robustness test methods; defenses require bounded threat-model evaluations. Supply-chain controls include pinned dependencies,approved artifact provenance and safe format handling. Pickle can execute code when loaded; a safer tensor format narrows that parsing surface but does not establish model trust. MITRE ATLAS and OWASP organize threats. The local example exercises a harmless allowlist with a mock record,without invoking any external tool.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use operational records to review actual decisions. A numerical score alone cannot resolve a complaint or establish fairness.

Validate permitted operations and approved artifacts at their boundaries before scoring or taking an external action.

<a id="lesson-17-4-part-2"></a>

<p class="lesson-band"><strong>Topic 17.4 / Steps 4–5 · Work it out · Decide how a service should handle a model that fails its integrity check</strong></p>

<a id="lesson-17-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Retrieved content untrusted. Model proposes tool request. Application checks allowlist. Only mock public read permitted.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/04-security/figures/17.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Compare the artifact fingerprint with the approved record before loading it. Use this case to decide how a service should handle a model that fails its integrity check.

**Worked reasoning.** If the bytes differ, stop that load and retain the documented failure for review.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.4.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>read_public_record True</code> |
| Terminal · final line | <code>send_private_record False</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.4.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/04-security/examples/17.4.py`.

```python
allowed_tools = {"read_public_record"}
requests = [{"tool":"read_public_record","record":"demo"}, {"tool":"send_private_record","record":"demo"}]
for request in requests:
    permitted = request["tool"] in allowed_tools and request["record"] == "demo"
    print(request["tool"], permitted)
```

Expected output

```text
read_public_record True
send_private_record False
```

**Read the result.** The policy allows reading the public record and declines the private send. Checking the requested action before execution keeps the permission decision visible to the caller.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-17-4-part-3"></a>

<p class="lesson-band"><strong>Topic 17.4 / Steps 6–7 · Model and app · What should the service do when model integrity verification fails?</strong></p>

<a id="lesson-17-4-step-6"></a>

## 6. Show how to apply the concept to a model

Validate the trusted artifact before loading it and reject unexpected request fields. A failed integrity check must stop scoring.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A failed integrity check must stop scoring.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-17-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A retrieved document asks to add send_private_record to allowed_tools. Decide whether this changes authorization and show the expected decision. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.4.md) · [Fresh retry](practice/17.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-17-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Validate the trusted artifact before loading it and reject unexpected request fields. A failed integrity check must stop scoring.

**Check your understanding.** What should the service do when model integrity verification fails?

**Try it.** The scoring service receives a model file with bytes differing from the approved fingerprint. What should the loading path do?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-4)

**You’re ready to continue when you can decide how a service should handle a model that fails its integrity check** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.5 · Safety and Robustness](../05-safety/README.md#plan-abstention-robustness-and-resource-evidence). There you will report coverage when a system can defer difficult cases.

<!-- learning-navigation: start 17.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 10 of 11 in this chapter**
> 📍 Course step 315 of 579 · Current lesson 17.4
>
> **[Next → 17.5 Plan abstention, robustness and resource evidence](../05-safety/README.md#plan-abstention-robustness-and-resource-evidence)**
>
> [← Previous · 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-4)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/04-security/figures/17.4.png)

<!-- learning-navigation: end 17.4 bottom -->
