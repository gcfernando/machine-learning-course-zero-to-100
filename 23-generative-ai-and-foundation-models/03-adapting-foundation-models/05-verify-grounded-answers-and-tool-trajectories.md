<!-- node-id: 23.3.5; role: section -->
# Verify Grounded Answers and Tool Trajectories

**By the end of this unit, you can check that cited evidence actually supports the generated statement.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.3 Adapting Foundation Models](README.md#adapting-foundation-models) → 23.3.5 Verify Grounded Answers and Tool Trajectories

**Build on the parent lesson.** [23.3 · Adapting Foundation Models](README.md#adapting-foundation-models) introduces how to choose how to keep a generated explanation current when model facts change.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Verify Grounded Answers and Tool Trajectories](#lesson-23-3-5-part-1) · [2. Work it out · Check that cited evidence actually supports the generated statement](#lesson-23-3-5-part-2) · [3. Model and app · Why check a retrieved event as well as a proposed tool's arguments?](#lesson-23-3-5-part-3) · [Practice and answers](#lesson-23-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 12 of 19 in this chapter**
> 📍 Course step 395 of 579 · Current lesson 23.3.5
>
> **[Next → 23.3.6 Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol)**
>
> [← Previous · 23.3.4 Agents and Tool Use](04-agents-and-tool-use.md#agents-and-tool-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-5)

<!-- learning-navigation: end 23.3.5 top -->

</details>

<a id="lesson-23-3-5-part-1"></a>

<p class="lesson-band"><strong>Section 23.3.5 / Steps 1–3 · Verify Grounded Answers and Tool Trajectories</strong></p>

<a id="lesson-23-3-5-step-1"></a>

## 1. Introduction: build intuition

Open the cited record and locate the numerical field. Did the answer cite the evidence it actually used?

Check a claimed channel against the retrieved event and check the tool arguments separately.

<a id="lesson-23-3-5-step-2"></a>

## 2. What it is and why it matters

A store policy card has stable ID A and states that returns take seven days. The test checks a small structured answer for the right source and number. A matching citation alone cannot validate a wrong claim. Evaluate intermediate tool decisions as well as final text.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Verify the result of each material tool action and check that retrieved evidence supports the final claim.

<a id="lesson-23-3-5-part-2"></a>

<p class="lesson-band"><strong>Section 23.3.5 / Steps 4–5 · Work it out · Check that cited evidence actually supports the generated statement</strong></p>

<a id="lesson-23-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

**Miniature example.**

![answer = ['A', 7] gives True.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-5.png)

Follow the input into the calculation. For free text, evaluate claim support separately and route uncertain cases to a human reviewer.

<a id="lesson-23-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Open the cited record and locate the numerical field. Use this case to check that cited evidence actually supports the generated statement.

**Worked reasoning.** A correct filename with a value that does not appear there fails the evidence check.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>answer</code> | <code>[&#x27;A&#x27;, 7]</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-5.py`. [Open the script](examples/23-3-5.py).

```python
answer = ['A', 7]
print(answer==['A',7])
```

Expected output

```text
True
```

<details markdown="1"><summary>Shared project comparison · retrieval</summary>

**Hand check on the call records.** Build a lookup with call_id as its key. Looking up call-0-01-0 returns email. Looking up the customer's ID in a customer-to-events index yields both event IDs. An invented missing ID matches zero records.

From the course folder run `python projects/pre-call/course_cases.py retrieval`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (retrieval)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    by_event = {r["call_id"]: r for r in train}
    row = by_event["call-0-01-0"]
    print(row["channel"], [r["call_id"] for r in train if r["customer_id"] == row["customer_id"]])

</details>

<a id="lesson-23-3-5-part-3"></a>

<p class="lesson-band"><strong>Section 23.3.5 / Steps 6–7 · Model and app · Why check a retrieved event as well as a proposed tool&#x27;s arguments?</strong></p>

<a id="lesson-23-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

Check a claimed channel against the retrieved event and check the tool arguments separately. A fluent final sentence can still cite the wrong call.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A fluent final sentence can still cite the wrong call.

The form estimates a new event using two features. A historical lookup would require the event ID; identical features can refer to several events.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-23-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `answer` to `['A', 30]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-5.md) · [Fresh retry](practice/23-3-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Check a claimed channel against the retrieved event and check the tool arguments separately. A fluent final sentence can still cite the wrong call.

**Check your understanding.** Why check a retrieved event as well as a proposed tool's arguments?

**Try it.** A generated answer cites the right file but quotes a probability absent from it. What must a verification step check?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-3-5)

**You’re ready to continue when you can check that cited evidence actually supports the generated statement** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.3.6 · Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol). There you will verify a lesson tool’s inputs, authorization and result across an MCP interface.

<!-- learning-navigation: start 23.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 12 of 19 in this chapter**
> 📍 Course step 395 of 579 · Current lesson 23.3.5
>
> **[Next → 23.3.6 Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol)**
>
> [← Previous · 23.3.4 Agents and Tool Use](04-agents-and-tool-use.md#agents-and-tool-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-5)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-5.png)

<!-- learning-navigation: end 23.3.5 bottom -->
