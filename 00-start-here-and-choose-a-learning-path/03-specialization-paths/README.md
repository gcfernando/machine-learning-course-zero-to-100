<!-- node-id: 0.3; role: topic -->
# Pick a specialization after its bridge

**By the end of this unit, you can choose a specialization by naming the evidence its task needs.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [0 Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) → 0.3 Specialization Paths

**Learning map** · [0 · Orientation](../README.md) → 0.3 · Specialization Paths. [All planned units and step coverage](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [0 · Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) introduces how to build a pre-call request using only what the caller knows before contact.

**Before you start.** A row is one recorded opportunity to contact a customer. A count of zero means someone knows there were no earlier contacts. A blank means the count is unknown.

<!-- unit-reading-map -->

**In this unit**

[1. Pick a specialization after its bridge](#lesson-0-3-part-1) · [2. Work it out · Choose a specialization by naming the evidence its task needs](#lesson-0-3-part-2) · [3. From the saved model to the browser](#lesson-0-3-part-3) · [Practice and answers](#lesson-0-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 0.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 4 of 8 in this chapter**
> 📍 Course step 4 of 579 · Current lesson 0.3
>
> **[Next → 0.4 Keep evidence from each checkpoint](../04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint)**
>
> [← Previous · 0.2 Choose the next required step](../02-exact-default-path/README.md#choose-the-next-required-step)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-3)

<!-- learning-navigation: end 0.3 top -->

</details>

<a id="lesson-0-3-part-1"></a>

<p class="lesson-band"><strong>Topic 0.3 / Steps 1–3 · Pick a specialization after its bridge</strong></p>

<a id="lesson-0-3-step-1"></a>

## 1. Introduction: build intuition

A learner wants to study speech because our table contains phone calls. Imagine opening the file expecting to hear a voice and finding only the word “phone”. By the end of this unit you can tell what question this dataset supports and what a new specialization would require.

<a id="lesson-0-3-step-2"></a>

## 2. What it is and why it matters

A **specialization** studies methods suited to a particular kind of evidence. A table holds named values. Audio holds a sequence of sound measurements over time. Text represents words or other symbols in sequence. A channel name describes how contact is planned. It contains neither a recording nor a transcript.

<a id="lesson-0-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the call row to trace one example on paper. To decide whether a prediction rule works, you will need more rows with known outcomes.

Start with a table-based model when the question is whether a customer might subscribe and the known facts are a count and a channel. Choose speech analysis for questions about a recording, or text search for finding relevant passages. Those branches require different data and preparation. The branch map below gives the prerequisite route for each interest.

| Interest | Starting bridge and route |
|---|---|
| Data science and experimentation | After Phase 4, use Chapters 3, 19, 34 and 35. After the corresponding modeling lessons, try partial pooling in 34.2.3, counts with many zeros in 10.2.7, ordered-class errors in 15.3.1, and conformal sets after intervals in 34.4. |
| ML engineering | After Phase 6, study the remaining Chapters 25–29. Measure a resource or recovery behavior before choosing infrastructure. |
| Text, images, audio, graphs or reinforcement learning | After Phase 5, choose Chapter 20, 21 or 37, section 18.7, or Chapter 24. Audio uses the sampling bridge in 33.4. |
| Search, recommendations and generative AI | Complete 20.2 and Chapter 36 before 23.3.3, and 22.5 before the recommendations project. Complete 18.5 before advanced generation. |
| Research | After Phase 4, take 33.5 and Chapter 38, add uncertainty from Chapter 34 and a domain with a reproducible question. |

<a id="lesson-0-3-part-2"></a>

<p class="lesson-band"><strong>Topic 0.3 / Steps 4–5 · Work it out · Choose a specialization by naming the evidence its task needs</strong></p>

<a id="lesson-0-3-step-4"></a>

## 4. Show the problem using the messy dataset

| CSV line | Call ID | Channel | Prior contacts (count) | Eventual duration (seconds) |
|---|---|---|---|---|
| 2 | call-0-00-0 | phone | blank | 120 |
| 4 | call-0-01-0 | email | 1 | 20 |

The phone row includes 120 seconds of eventual duration. Even that number contains no sound samples. It also arrives too late to make the pre-call prediction. The email row has a synthetic duration field too, a reminder to inspect how a teaching dataset was generated. These are actual rows from the fictional call table. [Source CSV](../../projects/pre-call/data/raw.csv)

<a id="lesson-0-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Could a channel name tell you what someone said?

**Worked reasoning.** A search over conversations needs the actual words and a way to identify their source.

List the evidence available before contact begins: a possibly unknown count and a channel name. Cross duration off your candidate inputs because its clock has not started yet. Cross a transcript off because none was collected. The remaining two named fields support a table-based task. You can explore the linked audio or retrieval branch separately with a suitable teaching fixture.

**Miniature practice.** Follow the text-retrieval branch used in the map above.

![The first box establishes evaluation skills. The second adds representations and retrieval. The third uses those skills in a project.](../../assets/figures/00-start-here-and-choose-a-learning-path/03-specialization-paths/figures/example.png)

The first box establishes evaluation skills. The second adds representations and retrieval. The third uses those skills in a project.

```python
print("First: Phase 4")
print("Then: 20.2 and Chapter 36")
print("Project: 23.3.3")
```

Run the miniature from the course folder.

```text
python 00-start-here-and-choose-a-learning-path/03-specialization-paths/examples/worked.py
```

Expected output

```text
First: Phase 4
Then: 20.2 and Chapter 36
Project: 23.3.3
```

[Complete miniature program](examples/worked.py)

**At the call table.** In [the complete orientation program](../../projects/pre-call/orientation.py), the corresponding Python check is `print(list(inputs(rows[2]))[1:])`. The program reads the CSV before the check. Run `python projects/pre-call/orientation.py` from the course root. [First-time setup](../../projects/pre-call/lesson.md)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 0.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>First: Phase 4</code> |
| Terminal · final line | <code>Project: 23.3.3</code> |

</details>

<a id="lesson-0-3-part-3"></a>

<p class="lesson-band"><strong>Topic 0.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-0-3-step-6"></a>

## 6. Show how to apply the concept to a model

The fitted model encodes email and phone as two indicator numbers, one for each channel seen in training. For email their ordered values are 1 and 0. For a new name both become zero. A speech model would require sound samples and an evaluation designed for audio. Simply replacing the model in this pipeline cannot supply them. [Complete training, split, evaluation and frozen export](../../projects/pre-call/evaluate.py) · [Worked model comparison](../../projects/pre-call/lesson.md#training-and-evaluation)

<a id="lesson-0-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use the probe `post` with 3 prior contacts to represent a new channel. The server accepts a short nonempty channel name, applies its original fixed encoding, and returns `unknown_channel: true`. The browser still shows 29.5% after rounding and adds “This channel was absent from training.” The warning explains a limitation of transferring the fitted model to a new category. [Request and response, diagram and run commands](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser form](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="quiz-0-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> You want to classify short sound clips and have completed Phase 4. Write the next core phase, the audio chapter and its mathematical bridge. Explain what you would do before downloading a large model. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The domain route begins after Phase 5. Look for audio in the table.

</details>

[Worked answer](solutions/answer.md#miniature-practice-solution) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)

<a id="lesson-0-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose a specialization by the evidence the task needs and the data available at decision time.

**Check your understanding.** Could `call_duration_seconds` supply the sound needed to classify speech?

**Try it.** Choose the appropriate branch for finding a paragraph in a collection of transcripts, and name one missing input in the pre-call CSV.

[Check your answers](solutions/answer.md)

**You’re ready to continue when you can choose a specialization by naming the evidence its task needs** on the closing exercise and explain how you checked your answer.

**Next unit.** [0.4 · Connected Checkpoints and Projects](../04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint). There you will use the audit to distinguish a repeated delivery from another call.

<!-- learning-navigation: start 0.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 4 of 8 in this chapter**
> 📍 Course step 4 of 579 · Current lesson 0.3
>
> **[Next → 0.4 Keep evidence from each checkpoint](../04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint)**
>
> [← Previous · 0.2 Choose the next required step](../02-exact-default-path/README.md#choose-the-next-required-step)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-3)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/03-specialization-paths/figures/example.png)

<!-- learning-navigation: end 0.3 bottom -->
