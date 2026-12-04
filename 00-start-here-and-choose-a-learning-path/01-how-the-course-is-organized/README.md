<!-- node-id: 0.1; role: topic -->
# Find the page that teaches your next skill

**By the end of this unit, you can find one recorded outcome by its file, call ID and column.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [0 Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) → 0.1 How the Course Is Organized

**Learning map** · [0 · Orientation](../README.md) → 0.1 · How the Course Is Organized. [All planned units and step coverage](../../docs/seven-step-coverage.md)

**Build on the parent lesson.** [0 · Start Here and Choose a Learning Path](../README.md#start-here-and-choose-a-learning-path) introduces how to build a pre-call request using only what the caller knows before contact.

**Before you start.** A row is one recorded opportunity to contact a customer. A count of zero means someone knows there were no earlier contacts. A blank means the count is unknown.

<!-- unit-reading-map -->

**In this unit**

[1. Find the page that teaches your next skill](#lesson-0-1-part-1) · [2. Work it out · Find one recorded outcome by its file, call ID and column](#lesson-0-1-part-2) · [3. From the saved model to the browser](#lesson-0-1-part-3) · [Practice and answers](#lesson-0-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 0.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 2 of 8 in this chapter**
> 📍 Course step 2 of 579 · Current lesson 0.1
>
> **[Next → 0.2 Choose the next required step](../02-exact-default-path/README.md#choose-the-next-required-step)**
>
> [← Previous · 0 Start here and choose a learning path](../README.md#start-here-and-choose-a-learning-path)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-1)

<!-- learning-navigation: end 0.1 top -->

</details>

<a id="lesson-0-1-part-1"></a>

<p class="lesson-band"><strong>Topic 0.1 / Steps 1–3 · Find the page that teaches your next skill</strong></p>

<a id="lesson-0-1-step-1"></a>

## 1. Introduction: build intuition

A classmate asks where the 1 beside the first phone call came from. You can point to the lesson that explains the question, the record that contains the answer, or the file that runs a prediction. Learning to choose the right one saves a lot of searching.

<a id="lesson-0-1-step-2"></a>

## 2. What it is and why it matters

A chapter covers a broad subject. A topic narrows the question, and a section takes one operation apart. Some topics and sections contain a smaller unit on the same page. Its numbered ID and heading still identify it. A folder groups files. Its README is the page to open first. A path gives directions from one folder to a file. Here the raw table lives at `projects/pre-call/data/raw.csv`.

<a id="lesson-0-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the call row to trace one example on paper. To decide whether a prediction rule works, you will need more rows with known outcomes.

Use the numbered map when you know what you want to understand. Use a file path when you need the exact record or program. A list of chapter titles can help you choose a subject, but it cannot tell you what happened to this particular customer. For that you need a row and a column.

<a id="lesson-0-1-part-2"></a>

<p class="lesson-band"><strong>Topic 0.1 / Steps 4–5 · Work it out · Find one recorded outcome by its file, call ID and column</strong></p>

<a id="lesson-0-1-step-4"></a>

## 4. Show the problem using the messy dataset

| CSV line | Call ID | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes, 0 = no) |
|---|---|---|---|---|
| 2 | call-0-00-0 | blank | phone | 1 |
| 3 | call-0-00-1 | blank | phone | 0 |

Looking up only “phone” finds both calls. The final digit of the call identifier tells these two records apart. On the first record the 1 is in the outcome column. The blank count is in a different column. These are actual rows from the fictional call table. [Source CSV](../../projects/pre-call/data/raw.csv)

<a id="lesson-0-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Could “phone” identify one call?

**Worked reasoning.** Many rows say phone. Match the call ID first and read the outcome in that row.

Read across the header before reading down the numbers. Find `call-0-00-0`, follow it to `subscribed_within_7d`, and read 1 as yes. Now follow it to `prior_contacts` and read the empty cell as unknown. Write your source as “raw.csv, call-0-00-0, subscribed_within_7d”. A classmate can repeat this lookup even if the table has been sorted.

**Miniature practice.** Follow one chapter, topic and section before locating the pre-call program.

![Read from the top box to the bottom. Each step opens a more specific page in the same chapter.](../../assets/figures/00-start-here-and-choose-a-learning-path/01-how-the-course-is-organized/figures/example.png)

Read from the top box to the bottom. Each step opens a more specific page in the same chapter.

```python
print("Chapter 32")
print("Topic 32.1")
print("Section 32.1.1")
```

Run the miniature from the course folder.

```text
python 00-start-here-and-choose-a-learning-path/01-how-the-course-is-organized/examples/worked.py
```

Expected output

```text
Chapter 32
Topic 32.1
Section 32.1.1
```

[Complete miniature program](examples/worked.py)

**At the call table.** In [the complete orientation program](../../projects/pre-call/orientation.py), the corresponding Python check is `print(rows[0]["subscribed_within_7d"])`. The program reads the CSV before the check. Run `python projects/pre-call/orientation.py` from the course root. [First-time setup](../../projects/pre-call/lesson.md)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 0.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>Chapter 32</code> |
| Terminal · final line | <code>Section 32.1.1</code> |

</details>

<a id="lesson-0-1-part-3"></a>

<p class="lesson-band"><strong>Topic 0.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-0-1-step-6"></a>

## 6. Show how to apply the concept to a model

Different files answer different questions about the same call. `contract.py` identifies valid records before the split. `evaluate.py` selects the two input columns and trains on the first group. `service.py` reads saved parameters and calculates a new estimate. Look up the column selection before concluding that every column in the CSV feeds the model. [Complete training, split, evaluation and frozen export](../../projects/pre-call/evaluate.py) · [Worked model comparison](../../projects/pre-call/lesson.md#training-and-evaluation)

<a id="lesson-0-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

![Browser sends a request. Validation precedes saved preprocessing and prediction. A response carries the result back to the display.](../../assets/figures/pre-call/request-flow.png)

Use the diagram as an index. The blank first contact count originates in the CSV, becomes `null` in the request from `index.html`, and becomes 3 inside `service.predict`. The response displays 29.5%. If the number drawn on the page is wrong, compare the response and the display formatting before inspecting training. [Request and response, diagram and run commands](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser form](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../../projects/pre-call/service.py)

<a id="quiz-0-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Open Chapter 32, find its Python setup topic, and open the section that verifies the interpreter. Write its lesson ID and a relative path from the course folder. Return here through the chapter link. Explain which page gives the smaller action. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The chapter index lists setup after files and folders. A section ID has one more number than its topic.

</details>

[Worked answer](solutions/answer.md#miniature-practice-solution) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)

<a id="lesson-0-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A curriculum ID locates an explanation. A path, record identifier and field name locate evidence.

**Check your understanding.** Which reference identifies the first customer’s eventual answer more precisely, “phone” or a call ID plus a column?

**Try it.** Find the outcome for call-0-00-1. Name the source file and the two columns you used.

[Check your answers](solutions/answer.md)

**You’re ready to continue when you can find one recorded outcome by its file, call ID and column** on the closing exercise and explain how you checked your answer.

**Next unit.** [0.2 · Exact Default Path for Absolute Beginners](../02-exact-default-path/README.md#choose-the-next-required-step). There you will choose a preparation lesson for the first operation you cannot yet perform.

<!-- learning-navigation: start 0.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 2 of 8 in this chapter**
> 📍 Course step 2 of 579 · Current lesson 0.1
>
> **[Next → 0.2 Choose the next required step](../02-exact-default-path/README.md#choose-the-next-required-step)**
>
> [← Previous · 0 Start here and choose a learning path](../README.md#start-here-and-choose-a-learning-path)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-1)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/01-how-the-course-is-organized/figures/example.png)

<!-- learning-navigation: end 0.1 bottom -->
