<!-- node-id: 17.1; role: topic -->
# Record who is accountable and how decisions can be challenged

**By the end of this unit, you can separate replaying a disputed score from resolving the caller’s complaint.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → 17.1 Ethics and Governance

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17 · Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) introduces how to identify who can review, correct and communicate a disputed contact decision.

**Before you start.** A policy specifies an action. Accountability means that someone is assigned to examine that action and can respond when it is disputed. [Revisit 5.1 · Problem Definition](../../05-problem-framing-and-data-collection/01-problem-definition/README.md#define-the-decision-before-fitting-a-model).

<!-- unit-reading-map -->

**In this unit**

[1. Record who is accountable and how decisions can be challenged](#lesson-17-1-part-1) · [2. Reconstruct the record behind one disputed decision](#lesson-17-1-part-2) · [3. Distinguish a reproducible prediction from a resolved appeal](#lesson-17-1-part-3) · [Practice and answers](#lesson-17-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 2 of 11 in this chapter**
> 📍 Course step 307 of 579 · Current lesson 17.1
>
> **[Next → 17.2 Compare harms using an explicit decision policy](../02-fairness/README.md#compare-harms-using-an-explicit-decision-policy)**
>
> [← Previous · 17 Responsible AI: fairness, privacy and security](../README.md#responsible-ai-fairness-privacy-and-security)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-1)

<!-- learning-navigation: end 17.1 top -->

</details>

<a id="lesson-17-1-part-1"></a>

<p class="lesson-band"><strong>Topic 17.1 / Steps 1–3 · Record who is accountable and how decisions can be challenged</strong></p>

<a id="lesson-17-1-step-1"></a>

## 1. Introduction: build intuition

An operator opens a recommendation for a phone call. The count was blank when the model ran. The customer later says it should have been zero. The operator can obtain the same score twice and still have no answer to the customer's question: who will check the source record? By the end you can trace the model decision and assign the separate work of resolving a dispute.

<a id="lesson-17-1-step-2"></a>

## 2. What it is and why it matters

Accountability means that someone has the information and authority to answer for a decision. A case record connects a particular decision to its owner, evidence and review status. An appeal is a request to reconsider it. These fields matter because an operator who can reproduce a calculation may lack the authority to correct the input or change the action.

For the shared demo, keep two questions distinct. “What score did this version return for those inputs?” is a scoring question. “Was the original count correct, and what should happen next?” needs the source record, a reviewer and a recorded resolution. A model card documents the model's intended use and limitations. A case record identifies what happened on one occasion.

<a id="lesson-17-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use operational records to review actual decisions. A numerical score alone cannot resolve a complaint or establish fairness.

Assign a responsible reviewer before using an automated recommendation in a process someone may challenge. Replaying a score cannot settle a dispute about the original input.

<a id="lesson-17-1-part-2"></a>

<p class="lesson-band"><strong>Topic 17.1 / Steps 4–5 · Reconstruct the record behind one disputed decision</strong></p>

<a id="lesson-17-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The first row has an unknown count. The second row records one earlier contact. Neither row tells us who owns a correction request, whether anyone has checked the source, or what the customer has been told. The eventual subscription flag answers a different question.

**Miniature example.**

![Automated case record. Named accountable owner. Appeal status open. Reviewer can correct the case.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/01-governance/figures/17.1.png)

Read the miniature from the decision to the owner and then to the open appeal. “Open” describes work still owed. It does not certify that the decision or input was correct.

<a id="lesson-17-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a blank phone count, preserve the original blank and the model version. Use this case to separate replaying a disputed score from resolving the caller’s complaint.

**Worked reasoning.** A replay can reproduce a score. A named reviewer still needs authority to decide whether the source record is wrong.

**Manual check.** In the fictional case below, tick off four fields: case identity, decision, owner and appeal status. All four are present. The value “operations” names the accountable team, and “open” means someone still has to verify the disputed input. If you delete the owner field, the presence check becomes false. If you leave its name in place but make its value empty, checking only field names will miss the problem.

| Moment | Evidence to keep | What the reviewer can establish |
|---|---|---|
| Original recommendation | Original raw count and channel, decision time, model version, returned action | Which calculation was shown to the operator |
| Dispute opened | Case ID, disputed field, owner and open status | Who should verify the source |
| Dispute resolved | Source finding, authorized action, time and communication | What was decided and whether the customer was informed |

This table describes an illustrative review procedure. The runnable scoring service returns a prediction. The small case-record program demonstrates the first two field checks separately.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>case</code> | <code>{&#x27;id&#x27;: &#x27;fictional-1&#x27;, &#x27;decision&#x27;: &#x27;review&#x27;, &#x27;owner&#x27;: &#x27;operations&#x27;, &#x27;appeal&#x27;: &#x27;open&#x27;}</code> |
| Terminal · final line | <code>operations open</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.1.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/01-governance/examples/17.1.py`.

```python
case = {"id":"fictional-1","decision":"review","owner":"operations","appeal":"open"}
required = {"id","decision","owner","appeal"}
print(required <= case.keys())
print(case["owner"], case["appeal"])
assert case["owner"] and case["appeal"]
```

Expected output

```text
True
operations open
```

**Read the result.** The printed owner and open status identify who still needs to act. A true completeness check only establishes that the expected accountability fields are present.

**Regulatory awareness.** Record what data the system uses, its purpose, retention period and decision audience. Route questions about applicable obligations to the responsible reviewer and document the answer for the deployment context.

**Computational sustainability.** A run drawing 0.2 kW on average for three hours uses 0.6 kWh. Compare energy per correctly processed case at the required quality. Carbon estimates additionally require a justified electricity-intensity factor.

<a id="lesson-17-1-part-3"></a>

<p class="lesson-band"><strong>Topic 17.1 / Steps 6–7 · Distinguish a reproducible prediction from a resolved appeal</strong></p>

<a id="lesson-17-1-step-6"></a>

## 6. Show how to apply the concept to a model

Training and approval determine which version may score an input. An accountability check happens after a decision: load the approved artifact for the recorded version and replay the recorded raw input. For one prior contact and email, the saved scorer returns about 0.330067. A match establishes reproducibility. Deciding whether “one prior contact” was correct requires the original event evidence and a responsible reviewer. [Run the reload check](../../projects/pre-call/course_cases.py)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Follow the first observed row. The operator leaves the count empty and chooses phone. The client sends null and the backend validates it. The saved preprocessing supplies the fitted median, the model scores the input and the client shows the result below. A reviewer needs the original blank as well as the version: substituting the filled value in the case record would hide what the operator actually supplied. The demo has no appeal endpoint. Its response is one item of evidence for the separate case-record exercise.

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

<a id="quiz-17-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Remove the owner from a copy. Which check fails and what substantive review remains beyond field presence? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.1.md) · [Fresh retry](practice/17.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-17-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A reviewer needs the decision time and model version to reconstruct what the client saw. Preserve the evidence needed for a challenge.

**Check your understanding.** How do time and model version enable accountability?

**Try it.** A caller disputes the contact count. The prediction response includes a model version, but the case record has no owner. What can you replay, and who can resolve the dispute?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-1)

**You’re ready to continue when you can separate replaying a disputed score from resolving the caller’s complaint** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.2 · Fairness and Bias](../02-fairness/README.md#compare-harms-using-an-explicit-decision-policy). There you will define the group, outcome and denominator before interpreting a fairness difference.

<!-- learning-navigation: start 17.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 2 of 11 in this chapter**
> 📍 Course step 307 of 579 · Current lesson 17.1
>
> **[Next → 17.2 Compare harms using an explicit decision policy](../02-fairness/README.md#compare-harms-using-an-explicit-decision-policy)**
>
> [← Previous · 17 Responsible AI: fairness, privacy and security](../README.md#responsible-ai-fairness-privacy-and-security)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-1)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/01-governance/figures/17.1.png)

<!-- learning-navigation: end 17.1 bottom -->
