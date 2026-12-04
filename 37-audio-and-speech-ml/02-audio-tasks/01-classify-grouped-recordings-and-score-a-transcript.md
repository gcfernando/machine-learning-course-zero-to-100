<!-- node-id: 37.2.1; role: section -->
# Classify grouped recordings and score a transcript

**By the end of this unit, you can calculate a word error rate and keep related recordings together in evaluation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [37 Audio and Speech ML](../README.md#audio-and-speech-machine-learning) → [37.2 Audio and Speech Tasks](README.md#match-the-audio-task-to-its-outputs) → 37.2.1 Classify, Transcribe and Evaluate

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [37.2 · Audio and Speech Tasks](README.md#match-the-audio-task-to-its-outputs) introduces how to choose a speech or audio target that answers the user’s actual question.

**Before you start.** A waveform is a sequence of measured amplitudes. Sample rate counts those measurements per second. Frequency counts cycles per second, measured in hertz. [Revisit 33.4.1 · Read a Periodic Signal](../../33-math-bridge/04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase).

<!-- unit-reading-map -->

**In this unit**

[1. Classify grouped recordings and score a transcript](#lesson-37-2-1-part-1) · [2. Work it out · Calculate a word error rate and keep related recordings together in evaluation](#lesson-37-2-1-part-2) · [3. Model and app · Which audio group corresponds to customer identity in the new-customer evaluation?](#lesson-37-2-1-part-3) · [Practice and answers](#lesson-37-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 37.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 37 · 5 of 5 in this chapter**
> 📍 Course step 548 of 579 · Current lesson 37.2.1
>
> **[Next → 38 Research and Experimental Practice](../../38-research-and-experimental-practice/README.md#research-and-experimental-practice)**
>
> [← Previous · 37.2 Match the audio task to its outputs](README.md#match-the-audio-task-to-its-outputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-37-2-1)

<!-- learning-navigation: end 37.2.1 top -->

</details>

<a id="lesson-37-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 37.2.1 / Steps 1–3 · Classify grouped recordings and score a transcript</strong></p>

<a id="lesson-37-2-1-step-1"></a>

## 1. Introduction: build intuition

One substitution in five reference words gives 1/5, or 20%, when there are no other edits. Can the classifier generalize to a new recording source?

Keep one speaker's related recordings together if testing new-speaker generalization.

<a id="lesson-37-2-1-step-2"></a>

## 2. What it is and why it matters

The CPU lab generates two tone classes in six recording groups,extracts a peak-frequency feature,fits a classifier on four groups and evaluates two unseen groups. A fixed-seed noise condition tests the same frozen model separately. Clips derived from one recording remain together. These synthetic sources are not human speakers.

For transcription,normalize case and whitespace according to a declared policy and align word sequences. Word error rate is substitutions plus deletions plus insertions divided by reference word count. Reference pack the red box and hypothesis pack red box differ by one deletion,so WER1/4=.25. Insertions can make WER exceed one. Empty-reference handling needs a convention. The companion code performs dynamic-programming alignment;the text fixture is an evaluation example without claiming an ASR run. Real speech transcription and generation need permitted audio and task-specific verification.

**In the shared project.** A waveform is a sequence of measured amplitudes. A sampling rate gives the number of measurements per second. A transcript records speech as text. A duration alone contains none of those amplitudes or words.

<a id="lesson-37-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use signal calculations on actual samples with a known rate. A channel name or total duration cannot recover the sound.

Use group-disjoint recordings for classification and aligned reference words for transcription error.

<a id="lesson-37-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 37.2.1 / Steps 4–5 · Work it out · Calculate a word error rate and keep related recordings together in evaluation</strong></p>

<a id="lesson-37-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Reference pack the red box. Hypothesis pack red box. Delete the:1edit. WER1/4=.25.](../../assets/figures/37-audio-and-speech-ml/02-audio-tasks/figures/37.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-37-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One substitution in five reference words gives 1/5, or 20%, when there are no other edits. Use this case to calculate a word error rate and keep related recordings together in evaluation.

**Worked reasoning.** Keep recordings from a shared source together for an appropriate generalization test.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 37.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>reference</code> | <code>[&#x27;pack&#x27;, &#x27;the&#x27;, &#x27;red&#x27;, &#x27;box&#x27;]</code> |
| Line 2 · <code>hypothesis</code> | <code>[&#x27;pack&#x27;, &#x27;red&#x27;, &#x27;box&#x27;]</code> |
| Line 3 · <code>distance</code> | <code>[[0, 1, 2, 3]]</code> |
| Terminal · final line | <code>1 4 0.25</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/37.2.1.py), or save the following complete code at that path. Run `python 37-audio-and-speech-ml/02-audio-tasks/examples/37.2.1.py`.

```python
reference = "pack the red box".lower().split()
hypothesis = "pack red box".lower().split()
distance = [list(range(len(hypothesis)+1))]
for i, word in enumerate(reference,1):
    row = [i]
    for j, candidate in enumerate(hypothesis,1):
        row.append(min(distance[i-1][j]+1,row[j-1]+1,distance[i-1][j-1]+(word!=candidate)))
    distance.append(row)
print(distance[-1][-1],len(reference),distance[-1][-1]/len(reference))
```

Expected output

```text
1 4 0.25
```

**Read the result.** One edit across four reference words gives word error rate 1/4 = 0.25. Count edits after aligning the sequences and divide by the number of words in the reference.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-37-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 37.2.1 / Steps 6–7 · Model and app · Which audio group corresponds to customer identity in the new-customer evaluation?</strong></p>

<a id="lesson-37-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Keep one speaker's related recordings together if testing new-speaker generalization. Customer-group splitting demonstrates the corresponding boundary here.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-37-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Customer-group splitting demonstrates the corresponding boundary here.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-37-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use hypothesis pack the blue box. Identify the edit and WER. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/37.2.1.md) · [Fresh retry](practice/37.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Run the synthetic representation and grouped-classification lab](../evidence/audio_lab.py). From the course root run `python 37-audio-and-speech-ml/evidence/audio_lab.py`;inspect its [report](../evidence/audio-lab-report.json) and [figure](../../assets/figures/37-audio-and-speech-ml/evidence/audio-representations.png).

[Advanced practical application](../offline-recognition-lab.md). Decode a permitted speech recording locally andinspect word-level alignment errors.

<a id="lesson-37-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Keep one speaker's related recordings together if testing new-speaker generalization. Customer-group splitting demonstrates the corresponding boundary here.

**Check your understanding.** Which audio group corresponds to customer identity in the new-customer evaluation?

**Try it.** One word is substituted in a four-word reference transcript. What is the word error rate, and how should related recordings be split for a classification check?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-37-2-1)

**You’re ready to continue when you can calculate a word error rate and keep related recordings together in evaluation** on the closing exercise and explain how you checked your answer.

**Next unit.** [38 · Research and Experimental Practice](../../38-research-and-experimental-practice/README.md#research-and-experimental-practice). There you will turn an exploratory improvement into a repeatable comparison.

<!-- learning-navigation: start 37.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 37 · 5 of 5 in this chapter**
> 📍 Course step 548 of 579 · Current lesson 37.2.1
>
> **[Next → 38 Research and Experimental Practice](../../38-research-and-experimental-practice/README.md#research-and-experimental-practice)**
>
> [← Previous · 37.2 Match the audio task to its outputs](README.md#match-the-audio-task-to-its-outputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-37-2-1)
> 🔎 [Open full-size figure](../../assets/figures/37-audio-and-speech-ml/02-audio-tasks/figures/37.2.1.png)

<!-- learning-navigation: end 37.2.1 bottom -->
