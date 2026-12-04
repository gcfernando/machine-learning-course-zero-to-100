# 🗺️ Optional learning paths

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Course / Learning map</strong></p>

> [!TIP]
> **Optional path for a first project**
> **[Open the first beginner-path lesson · Open and save a course project](../32-getting-started-from-zero/01-files-and-folders/01-open-and-save.md#open-and-save-a-course-project)**
> The lesson shows you where to save your first Python file.
>
> - [Resume a beginner phase or saved lesson](beginner-route.md)
> - [📚 Follow Chapter 00 → Chapter 40](course-route.md)

## 0.2 Optional beginner path

The [main route](course-route.md) visits Chapters 00–40 in number order. The [six-phase optional beginner path](beginner-route.md) groups lessons by project skills and includes preparation links. While using that path, return to its list to select the next item. The **Next** control on a lesson always continues the main route. In the table below, a number such as §7.1 means the introduction to that topic.

| Phase | Required teaching order | Evidence that the learner can continue |
|---|---|---|
| 1. Set up and make a first prediction | §§32.1.1, 32.2.1, 33.1.1, 32.3.1, 32.3.2; use §32.4.1 for placement | Find the folder, run a script, count correct predictions out of the total, and explain how a hand-written rule differs from one chosen using training rows. |
| 2. Read a table, formula, and program | §§33.2.1, 33.3.1, 1.1.1, 1.1.3, 1.2.1–1.2.3, 1.3.2, 1.3.3, 1.3.5. Begin with the file and array examples. | Read a row, column, graph, and simple expression; explain a loop and a function; load a table; recover from a file or interpreter error. |
| 3. Clean data without seeing the answers | §§4.1, 4.3, 4.4.1–4.4.2, 4.5.1, 5.1.1–5.1.5, 5.2.4, 5.2.6, 5.2.8, 9.1, 9.2.1–9.2.2, 9.3.2, 9.3.4, 9.3.5, 9.4.1–9.4.2, 6.1.1, 6.2.1, 6.3, 7.1.1–7.1.3, 7.2.1–7.2.2, 7.3.1, 7.3.1.1, 7.3.2–7.3.3, 7.4.1–7.4.3, 7.5.2–7.5.3, 8.1.1–8.1.2, 8.2.1–8.2.2, 8.7.1; complete Chapter 40 | Compare raw and cleaned rows, validate a join, lock the right split for the task, preserve a real unusual reading, and reuse the saved cleaning rules on new input. |
| 4. Fit, compare, and evaluate | §§2.1.1, 2.1.4, 3.1.1–3.1.2, 3.2, 3.3.1–3.3.6, 9.3.1, 9.3.6, 9.4.3, 10.1, 10.2.1, 10.2.6, 10.3.1, 10.7, 11.2.2, 12.1.1, 14.1.1–14.1.2, 14.4.2, 14.5.1, 7.6.1, 15.1.1–15.1.6, 15.2.1, 15.5, 15.6.1, 15.7, 15.8, 15.8.1; complete §39.3.1 | Compare a baseline, a model and a decision rule. Keep fitting, calibration, threshold selection and final evaluation on the right data. Check experiment records, explain which outcomes are visible, and account for a human review queue. |
| 5. Explain and check a neural model | §§16.1, 16.3, 16.6.1, 17.1, 17.2.1, 17.2.5, 17.3, 2.2.1–2.2.2, 2.2.5, 2.3.2, 18.1.1–18.1.5, 18.3.6 | Read a small fairness slice, explain what a model explanation can support, trace one neural update, and verify that a saved model still gives the same prediction. |
| 6. Serve and maintain a local model | §§25.1, 25.2, 25.4.1, 26.2.1, 26.3, 26.4, 26.4.1, 26.5.1, 27.1, 27.1.1, 27.2–27.3, 27.6, 27.7.1, 28.1.1–28.1.4, 28.3.1, 28.4; complete §39.3.2 | Run the local service, diagnose invalid input, check a schema change, reconcile a retried batch and its later labels, distinguish drift from a confirmed performance problem, and demonstrate rollback. |

Use §39.1 at the end of each phase. A required safety or validity check must pass even if the total exercise score is high. A learner with experience may demonstrate the earlier outcome instead of rereading it. No learner needs prior algebra, calculus, or Python to start Phase 1. Teach only the arithmetic and notation needed at the point of use before asking for formal reasoning.

## 0.3 Specialization Paths

🔎 Choose a track after the indicated phase. Use the [chapter directory](chapters.md) to open the chapters named below.

- **Data science and experimentation.** After Phase 4, take Chapters 3, 19, 34, and 35 at the desired depth. Compare experiments, forecasts, predictive ranges, and time-to-event decisions. For specialization work, compare split conformal intervals with classification sets in §34.4 and complete the partial-pooling exercise in §34.2.3. After the corresponding modeling lessons, try counts with many zeros in §10.2.7 and ordered-class errors in §15.3.1.
- **ML engineering and systems.** After Phase 6, take the remaining systems and production lessons in Chapters 25–29. Measure throughput, latency, memory, or recovery before choosing infrastructure.
- **Deep learning and domain ML.** Finish Phase 5, then choose Chapter 20 (text), 21 (vision), 37 (audio, with §33.4), §18.7 (graphs), or Chapter 24 (reinforcement learning).
- **Search, recommendations, and generative AI.** Take §20.2 and Chapter 36 before §23.3.3, and §22.5 before the recommendations project. Finish core attention in §18.5 before advanced generation.
- **Research.** Take §33.5 and Chapter 38 after Phase 4. Add uncertainty in Chapter 34 and one domain to support a reproducible study.


## Connection to the shared call project

Choose a specialization after inspecting which field types it needs. Text, audio and image miniatures supply measurements absent from the shared event table.

From the course folder, run `python projects/pre-call/course_cases.py metadata`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
