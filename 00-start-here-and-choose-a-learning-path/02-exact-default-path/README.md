<!-- node-id: 0.2; role: topic -->
# Choose the next required step
<!-- learning-navigation: start 0.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 3 of 8 in this chapter**
> 📍 Course step 3 of 579 · Current lesson 0.2
>
> **[Next → 0.3 Pick a specialization after its bridge](../03-specialization-paths/README.md#pick-a-specialization-after-its-bridge)**
>
> [← Previous · 0.1 Find the page that teaches your next skill](../01-how-the-course-is-organized/README.md#find-the-page-that-teaches-your-next-skill)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-2)

<!-- learning-navigation: end 0.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

You can save a file, but you have never counted correct predictions. Where should you begin? You need ordinary reading skills for this orientation. Allow about 10 minutes for reading and 10 for practice. These are study estimates. The small script completes in under a second after Python starts on the build machine.

The main route follows Chapters 00–40 through the **Next** controls. The optional beginner sequence below shows a second way to group lessons by preparation. A **prerequisite** is something you need to be able to do before a lesson. A learner who can already demonstrate it can use the [entry diagnostic](../../32-getting-started-from-zero/04-entry-diagnostic/01-choose-a-starting-lesson.md). Record what you can actually do in your [progress log](../../32-getting-started-from-zero/04-entry-diagnostic/progress.csv).

After saving a file, check your Python setup, then compare counts and units before making a first prediction. These three steps explain the chapter-number jumps in the picture. The first prediction lesson lets you count the five results and describe a false alarm. The next lesson chooses a rule with training rows, freezes it and checks separate evaluation rows.

The optional six-phase route below groups the curriculum sections by preparation. A reference such as 7.1 means the topic introduction. When an advanced extension appears inside a required section, complete its beginner example first. Return to a missing skill when a quiz or error reveals it. At each phase boundary use the readiness checkpoint in 39.1 and repeat a fresh case. All numbered chapter headings have worked pages. The [course index](../../docs/course-route.md) lists the main Chapter 00–40 order, and the chapter directory links to review evidence.

## Optional beginner route · Six phases in teaching order

| Phase | Required teaching order | Evidence that the learner can continue |
|---|---|---|
| 1. Set up and make a first prediction | §§32.1.1, 32.2.1, 33.1.1, 32.3.1, 32.3.2; use §32.4.1 for placement | Find the folder, run a script, count correct predictions out of the total, and explain how a hand-written rule differs from one chosen using training rows. |
| 2. Read a table, formula, and program | §§33.2.1, 33.3.1, 1.1.1, 1.1.3, 1.2.1–1.2.3, 1.3.2, 1.3.3, 1.3.5. Begin with the file and array examples. | Read a row, column, graph, and simple expression; explain a loop and a function; load a table; recover from a file or interpreter error. |
| 3. Clean data without seeing the answers | §§4.1, 4.3, 4.4.1–4.4.2, 4.5.1, 5.1.1–5.1.5, 5.2.4, 5.2.6, 5.2.8, 9.1, 9.2.1–9.2.2, 9.3.2, 9.3.4, 9.3.5, 9.4.1–9.4.2, 6.1.1, 6.2.1, 6.3, 7.1.1–7.1.3, 7.2.1–7.2.2, 7.3.1, 7.3.1.1, 7.3.2–7.3.3, 7.4.1–7.4.3, 7.5.2–7.5.3, 8.1.1–8.1.2, 8.2.1–8.2.2, 8.7.1; complete Chapter 40 | Compare raw and cleaned rows, validate a join, lock the right split for the task, preserve a real unusual reading, and reuse the saved cleaning rules on new input. |
| 4. Fit, compare, and evaluate | §§2.1.1, 2.1.4, 3.1.1–3.1.2, 3.2, 3.3.1–3.3.6, 9.3.1, 9.3.6, 9.4.3, 10.1, 10.2.1, 10.2.6, 10.3.1, 10.7, 11.2.2, 12.1.1, 14.1.1–14.1.2, 14.4.2, 14.5.1, 7.6.1, 15.1.1–15.1.6, 15.2.1, 15.5, 15.6.1, 15.7, 15.8, 15.8.1; complete §39.3.1 | Compare a baseline, a model and a decision rule. Keep fitting, calibration, threshold selection and final evaluation on the right data. Check experiment records, explain which outcomes are visible, and account for a human review queue. |
| 5. Explain and check a neural model | §§16.1, 16.3, 16.6.1, 17.1, 17.2.1, 17.2.5, 17.3, 2.2.1–2.2.2, 2.2.5, 2.3.2, 18.1.1–18.1.5, 18.3.6 | Read a small fairness slice, explain what a model explanation can support, trace one neural update, and verify that a saved model still gives the same prediction. |
| 6. Serve and maintain a local model | §§25.1, 25.2, 25.4.1, 26.2.1, 26.3, 26.4, 26.4.1, 26.5.1, 27.1, 27.1.1, 27.2–27.3, 27.6, 27.7.1, 28.1.1–28.1.4, 28.3.1, 28.4; complete §39.3.2 | Run the local service, diagnose invalid input, check a schema change, reconcile a retried batch and its later labels, distinguish drift from a confirmed performance problem, and demonstrate rollback. |

[Complete prerequisite route](../../docs/learning-paths.md) · [Current chapter status](../../docs/chapters.md)


![The optional beginner path goes from saving a file through Python setup to meaningful quantities, crossing chapter numbers.](../../assets/figures/00-start-here-and-choose-a-learning-path/02-exact-default-path/figures/example.png)

The arrows illustrate the optional beginner path from saving a file through Python setup to meaningful quantities. Follow **Next** to continue the main route in chapter order.

## Run the matching example

Read the example now or return after [Python setup](../../32-getting-started-from-zero/02-python-setup/01-verify-and-run.md). Python is a program that follows the instructions saved in a file. This example needs Python 3 and its standard library. The course was checked with Python 3.12.10 on Windows. The supplied [worked.py](examples/worked.py) contains the following lines. If you type them yourself, save that file as plain text with the `.py` ending.

```python
print("32.1.1 Save a file")
print("32.2.1 Run Python")
print("33.1.1 Compare units")
```

Open a terminal in the course folder containing the main README.md. Enter this command there, then press Enter.

```text
python 00-start-here-and-choose-a-learning-path/02-exact-default-path/examples/worked.py
```

Expected output

```text
32.1.1 Save a file
32.2.1 Run Python
33.1.1 Compare units
```

The strings are the same three steps as the figure. Python executes the lines from top to bottom. Running these lines checks the printed route. Demonstrating the skills requires the linked lessons. If Python reports that the file cannot be found, check the current folder and the spelling of its path. If it reports SyntaxError, compare the quotation marks and round brackets with the supplied file. The shell's command prompt is supplied by the terminal. Type only the command above.

<a id="quiz-0-2"></a>

## Practical quiz

> [!TIP]
> A learner can save a program but cannot run it. Find the next Phase 1 section, open it and record one command it asks you to run. Explain why the prediction exercise follows setup. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Find 32.1.1 in the Phase 1 row and move one required step forward.

</details>

[Worked answer](solutions/answer.md) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)
<!-- learning-navigation: start 0.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 3 of 8 in this chapter**
> 📍 Course step 3 of 579 · Current lesson 0.2
>
> **[Next → 0.3 Pick a specialization after its bridge](../03-specialization-paths/README.md#pick-a-specialization-after-its-bridge)**
>
> [← Previous · 0.1 Find the page that teaches your next skill](../01-how-the-course-is-organized/README.md#find-the-page-that-teaches-your-next-skill)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-2)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/02-exact-default-path/figures/example.png)

<!-- learning-navigation: end 0.2 bottom -->
