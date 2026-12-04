# 🧠 Machine Learning Zero to 100

<link rel="stylesheet" href="assets/lesson-pages.css">

<p class="lesson-band"><strong>Course / Numbered learning map</strong></p>

## Numbered learning map

**Read the offline workbook.** Open `_workbook/index.html` in a browser to read the lessons, visit a folder, inspect a figure or open a complete runnable file. Each nested unit has its own reading page. From the course folder, use the following commands to recreate the workbook with Python 3.12. Keep the generated folder beside the original course files so its links continue to work.

    python -m pip install Markdown==3.9
    python tools/build_workbook.py

**How to study one unit.** Read the opening goal and try the small case in step 5 before looking at the worked reasoning or terminal output. Trace the same idea into the model and the browser. The closing “Try it” checks the stated goal; its answer opens separately. Use the readiness sentence to decide whether to move on. The additional assessed quiz gives you another case. [Find a lesson by its seven steps and first-read difficulty](docs/seven-step-coverage.md) · [Browse companion files by folder](docs/companion-files/README.md)

**Evidence key.** *Observed rows* come from the synthetic CSV. A *manual calculation* shows the arithmetic. An *executed result* comes from running the program. A *probe* is a deliberately constructed input whose outcome is unknown.

1. [Start with Chapter 00](00-start-here-and-choose-a-learning-path/README.md). Follow one fictional call from a missing count in a CSV to a probability in a browser.
2. [Continue with Chapter 01](01-prerequisites-programming-and-tooling/README.md). Learn the Python, tables, plots and tools that make the same calculation reproducible.
3. [Read the mathematics bridge](33-math-bridge/README.md) for counting, units and symbols, then [open Chapter 02](02-mathematical-foundations/README.md) to work through the mathematics behind a prediction.
4. [Follow the complete numbered map](docs/seven-step-coverage.md). All 579 units across Chapters 00–40 have seven teaching steps, a worked example, a learning check and separate answers. Follow the dotted numbers to move from a topic to its sections and subsections.

Use the [shared project guide](projects/pre-call/lesson.md) to run the synthetic call dataset, fit the model and try a prediction in the browser. The [experiment index](projects/pre-call/lesson.md#experiments-across-the-course) connects the lessons to 25 runnable checks on the same calls.

## 🛤️ Main route · Chapter 00 → Chapter 40

> [!TIP]
> **[▶ Start the course at Chapter 00](00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path)**
>
> Follow **Next** at the top or bottom of each page. It opens the next lesson in chapter order. After the last lesson of a chapter, it opens the next chapter’s overview.

<!-- checkpoint09-jumps:start -->

🗺️ [Find a chapter on this page](#contents-chapter-map) · 📋 [Browse every lesson](#contents-course-index) · 🧭 [Optional learning paths](#contents-suggested-routes)

<!-- checkpoint09-jumps:end -->

<!-- checkpoint09-map:start -->

<a id="contents-chapter-map"></a>

## 🗺️ Chapter map

Prefer one lesson per line? [Open the separate course index](docs/course-route.md).

Choose a chapter to jump to its contents on this page. Select a lesson title in its table to open the teaching page.

- 🧭 Foundations · [00 Orientation](#contents-chapter-00) · [01 Python and tools](#contents-chapter-01) · [02 Math foundations](#contents-chapter-02) · [03 Probability and statistics](#contents-chapter-03) · [04 ML fundamentals](#contents-chapter-04)
- 🧹 Data preparation · [05 Problem framing](#contents-chapter-05) · [06 Data exploration](#contents-chapter-06) · [07 Data cleaning](#contents-chapter-07) · [08 Features](#contents-chapter-08) · [09 Data splitting](#contents-chapter-09)
- 🧪 Models and evaluation · [10 Supervised learning](#contents-chapter-10) · [11 Ensembles](#contents-chapter-11) · [12 Unsupervised learning](#contents-chapter-12) · [13 Learning with few labels](#contents-chapter-13) · [14 Training and optimization](#contents-chapter-14) · [15 Model evaluation](#contents-chapter-15) · [16 Interpretability](#contents-chapter-16) · [17 Responsible AI](#contents-chapter-17)
- 🧠 Deep learning and domain models · [18 Deep learning](#contents-chapter-18) · [19 Time series](#contents-chapter-19) · [20 NLP](#contents-chapter-20) · [21 Computer vision](#contents-chapter-21) · [22 Recommendations](#contents-chapter-22) · [23 Generative AI](#contents-chapter-23) · [24 Reinforcement learning](#contents-chapter-24)
- 🛠️ Systems and production · [25 System design](#contents-chapter-25) · [26 MLOps](#contents-chapter-26) · [27 Deployment](#contents-chapter-27) · [28 Monitoring](#contents-chapter-28) · [29 Distributed ML](#contents-chapter-29)
- 📚 Practice and beginner bridges · [30 Practice datasets](#contents-chapter-30) · [31 Practical projects](#contents-chapter-31) · [32 Getting started](#contents-chapter-32) · [33 Math bridge](#contents-chapter-33)
- 🔎 Specializations and research · [34 Uncertainty](#contents-chapter-34) · [35 Survival analysis](#contents-chapter-35) · [36 Search and retrieval](#contents-chapter-36) · [37 Audio and speech](#contents-chapter-37) · [38 Research practice](#contents-chapter-38)
- 🏁 Assessments and capstones · [39 Assessments](#contents-chapter-39) · [40 First dataset](#contents-chapter-40)

<a id="contents-suggested-routes"></a>

<!-- checkpoint09-map:end -->

## 🧭 Suggested routes · Choose a path for your goal

The [optional beginner route](docs/beginner-route.md) groups lessons by the skills you need first. The [specialization paths](docs/learning-paths.md#03-specialization-paths) help you choose a subject. These paths list their own study order. Use the complete course index to return to a saved lesson on the main route.

### 🌱 First time using Python?

The [first file-saving lesson](32-getting-started-from-zero/01-files-and-folders/01-open-and-save.md#open-and-save-a-course-project) and [Python setup lesson](32-getting-started-from-zero/02-python-setup/01-verify-and-run.md#verify-the-interpreter-and-run-a-script) give extra preparation when you need it.

![Lesson 1 saves print("I can run Python") in the editor. Lesson 2 runs the saved file and displays I can run Python in the terminal.](assets/figures/docs/figures/first-run.png)

## 📖 Read, practise, and continue

The [reading guide](docs/reading-guide.md) explains the page colors, navigation controls, and full-size figures.

| What to do | How to do it |
|---|---|
| Open the course | Extract the whole ZIP, then preview this README. In VS Code on Windows or Linux, press **Ctrl+Shift+V**. |
| Begin in chapter order | Select **Start the course at Chapter 00**. Read the overview, then select **Next**. |
| Work through a lesson | Read its explanation and figure, run the example when your environment is ready, and attempt the practical quiz. |
| Check your work | Open the worked answer, then try the fresh retry when you need more practice. Follow its named return link to the lesson. |
| Continue | Select the bold **Next** action. Top and bottom controls lead to the same destination. |
| Pause and return | Record the lesson ID and course step shown in the navigation. Reopen that ID from the [complete index](docs/course-route.md). |

## 🔎 Find something specific

| I want to… | Open |
|---|---|
| See chapters by subject | [Chapter directory](docs/chapters.md) |
| Look up a term | [Glossary](docs/glossary.md) |
| Practise a skill | [Practice and retries](practice.md) |
| Apply a model | [Model evaluation lab](projects/pre-call/model.md) · [Model operations lab](projects/operations/README.md) |
| Review sources or contribute | [Sources](docs/sources.md) · [Report a correction](CONTRIBUTING.md) · [Repository guides and policies](documentation.md) |

## 🧪 Course evidence

The course includes all 41 chapters and worked pages for all 577 numbered curriculum headings. The [verification guide](docs/verify.md) explains how to rerun checks on Windows and Linux. Read the [content review](docs/checkpoint-05-review.md) together with its stated review limits.

[▶ Start at Chapter 00](00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path) · [📍 Complete course index](docs/course-route.md)

<!-- checkpoint09-contents:start -->

<a id="contents-course-index"></a>

## 📋 Complete course contents

> [!NOTE]
> Each row is one step on the main route. Its linked title appears in the column for that teaching level. Empty cells indicate that the row has no new entry at that level.
>
> On a narrow screen, scroll a table sideways if your Markdown reader supports it. The [complete course index](docs/course-route.md) also lists each lesson on its own line.

📖 Chapter overview · 📘 Topic · 🔹 Subtopic · 📝 Section · 🔸 Subsection

<a id="contents-chapter-00"></a>

### 📘 Chapter 00 · Start here and choose a learning path

8 steps · course steps 1–8

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 00 · Start here and choose a learning path](00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path) | | | | |
| | [📘 0.1 · Find the page that teaches your next skill](00-start-here-and-choose-a-learning-path/01-how-the-course-is-organized/README.md#find-the-page-that-teaches-your-next-skill) | | | |
| | [📘 0.2 · Choose the next required step](00-start-here-and-choose-a-learning-path/02-exact-default-path/README.md#choose-the-next-required-step) | | | |
| | [📘 0.3 · Pick a specialization after its bridge](00-start-here-and-choose-a-learning-path/03-specialization-paths/README.md#pick-a-specialization-after-its-bridge) | | | |
| | [📘 0.4 · Keep evidence from each checkpoint](00-start-here-and-choose-a-learning-path/04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint) | | | |
| | [📘 0.5 · Match a picture with its calculation](00-start-here-and-choose-a-learning-path/05-visuals-and-python/README.md#match-a-picture-with-its-calculation) | | | |
| | [📘 0.6 · Build a skill with a small example](00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example) | | | |
| | [📘 0.7 · Check a lesson before trusting its result](00-start-here-and-choose-a-learning-path/07-production-and-review/README.md#check-a-lesson-before-trusting-its-result) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-01"></a>

### 📘 Chapter 01 · Programming and tooling

17 steps · course steps 9–25

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 01 · Programming and tooling](01-prerequisites-programming-and-tooling/README.md#programming-and-tooling) | | | | |
| | [📘 1.1 · Python for machine learning](01-prerequisites-programming-and-tooling/01-python-for-machine-learning/README.md#python-for-machine-learning) | | | |
| | | | [📝 1.1.1 · Language fundamentals](01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) | |
| | | | [📝 1.1.2 · Make repeated numerical work measurable](01-prerequisites-programming-and-tooling/01-python-for-machine-learning/02-efficient-numerical-code.md#make-repeated-numerical-work-measurable) | |
| | | | [📝 1.1.3 · Trace, debug and test a Python program](01-prerequisites-programming-and-tooling/01-python-for-machine-learning/03-trace-debug-test.md#trace-debug-and-test-a-python-program) | |
| | [📘 1.2 · Choose a tool for a small table](01-prerequisites-programming-and-tooling/02-core-scientific-libraries/README.md#choose-a-tool-for-a-small-table) | | | |
| | | | [📝 1.2.1 · Read an array by row and column](01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) | |
| | | | [📝 1.2.2 · Select rows from a named table](01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) | |
| | | | [📝 1.2.3 · Save a labeled parcel plot](01-prerequisites-programming-and-tooling/02-core-scientific-libraries/03-visualization-libraries.md#save-a-labeled-parcel-plot) | |
| | | | [📝 1.2.4 · Choose a library around a checked interface](01-prerequisites-programming-and-tooling/02-core-scientific-libraries/04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface) | |
| | | | [📝 1.2.5 · Trace shape, ownership and memory](01-prerequisites-programming-and-tooling/02-core-scientific-libraries/05-array-and-table-operations.md#trace-shape-ownership-and-memory) | |
| | [📘 1.3 · Move a record between representations](01-prerequisites-programming-and-tooling/03-supporting-tools/README.md#move-a-record-between-representations) | | | |
| | | | [📝 1.3.1 · Record the environment that runs your code](01-prerequisites-programming-and-tooling/03-supporting-tools/01-development-environment.md#record-the-environment-that-runs-your-code) | |
| | | | [📝 1.3.2 · Inspect a saved revision](01-prerequisites-programming-and-tooling/03-supporting-tools/02-version-control.md#inspect-a-saved-revision) | |
| | | | [📝 1.3.3 · Ask a small database for totals](01-prerequisites-programming-and-tooling/03-supporting-tools/03-data-access.md#ask-a-small-database-for-totals) | |
| | | | [📝 1.3.4 · Estimate a computation before choosing hardware](01-prerequisites-programming-and-tooling/03-supporting-tools/04-compute-environments.md#estimate-a-computation-before-choosing-hardware) | |
| | | | [📝 1.3.5 · Check a CSV and JSON round trip](01-prerequisites-programming-and-tooling/03-supporting-tools/05-read-exchange-and-serialize.md#check-a-csv-and-json-round-trip) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-02"></a>

### 📘 Chapter 02 · Mathematical foundations

21 steps · course steps 26–46

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 02 · Mathematical foundations](02-mathematical-foundations/README.md#mathematical-foundations) | | | | |
| | [📘 2.1 · Linear algebra: calculate with ordered measurements](02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements) | | | |
| | | | [📝 2.1.1 · Vectors and matrices](02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices) | |
| | | | [📝 2.1.2 · Vector spaces and projections](02-mathematical-foundations/01-linear-algebra/02-vector-spaces-and-projections.md#vector-spaces-and-projections) | |
| | | | [📝 2.1.3 · Decompose a matrix into simpler maps](02-mathematical-foundations/01-linear-algebra/03-decompose-a-matrix-into-simpler-maps.md#decompose-a-matrix-into-simpler-maps) | |
| | | | [📝 2.1.4 · Solve a small prediction system](02-mathematical-foundations/01-linear-algebra/04-solve-a-small-prediction-system.md#solve-a-small-prediction-system) | |
| | [📘 2.2 · Calculus: measure how a small change matters](02-mathematical-foundations/02-calculus/README.md#calculus-measure-how-a-small-change-matters) | | | |
| | | | [📝 2.2.1 · Derivatives from nearby values](02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) | |
| | | | [📝 2.2.2 · Gradients and second-order changes](02-mathematical-foundations/02-calculus/02-gradients-and-second-order-changes.md#gradients-and-second-order-changes) | |
| | | | [📝 2.2.3 · Integrals as accumulated amounts](02-mathematical-foundations/02-calculus/03-integrals-as-accumulated-amounts.md#integrals-as-accumulated-amounts) | |
| | | | [📝 2.2.4 · Matrix calculus and automatic differentiation](02-mathematical-foundations/02-calculus/04-matrix-calculus-and-automatic-differentiation.md#matrix-calculus-and-automatic-differentiation) | |
| | | | [📝 2.2.5 · Verify a derivative numerically](02-mathematical-foundations/02-calculus/05-verify-a-derivative-numerically.md#verify-a-derivative-numerically) | |
| | [📘 2.3 · Optimization: choose a setting by a declared objective](02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective) | | | |
| | | | [📝 2.3.1 · Minima, convexity and existence](02-mathematical-foundations/03-optimization/01-minima-convexity-and-existence.md#minima-convexity-and-existence) | |
| | | | [📝 2.3.2 · Gradient steps and learning rates](02-mathematical-foundations/03-optimization/02-gradient-steps-and-learning-rates.md#gradient-steps-and-learning-rates) | |
| | | | [📝 2.3.3 · Constraints and multipliers](02-mathematical-foundations/03-optimization/03-constraints-and-multipliers.md#constraints-and-multipliers) | |
| | | | [📝 2.3.4 · Coordinate and proximal updates; when to stop](02-mathematical-foundations/03-optimization/04-coordinate-and-proximal-updates-when-to-stop.md#coordinate-and-proximal-updates-when-to-stop) | |
| | [📘 2.4 · Information as surprise and uncertainty](02-mathematical-foundations/04-information-theory/README.md#information-as-surprise-and-uncertainty) | | | |
| | | | [📝 2.4.1 · Read information from a joint table](02-mathematical-foundations/04-information-theory/01-read-information-from-a-joint-table.md#read-information-from-a-joint-table) | |
| | [📘 2.5 · Numerical computing: recognize finite precision](02-mathematical-foundations/05-numerical-computing/README.md#numerical-computing-recognize-finite-precision) | | | |
| | | | [📝 2.5.1 · Check stability against a reference](02-mathematical-foundations/05-numerical-computing/01-check-stability-against-a-reference.md#check-stability-against-a-reference) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-03"></a>

### 📘 Chapter 03 · Probability and statistics

18 steps · course steps 47–64

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 03 · Probability and statistics](03-probability-and-statistics/README.md#probability-and-statistics) | | | | |
| | [📘 3.1 · Count possible outcomes](03-probability-and-statistics/01-probability-theory/README.md#count-possible-outcomes) | | | |
| | | | [📝 3.1.1 · Reverse a conditional probability](03-probability-and-statistics/01-probability-theory/01-fundamentals.md#reverse-a-conditional-probability) | |
| | | | [📝 3.1.2 · Read a distribution as a table](03-probability-and-statistics/01-probability-theory/02-random-variables.md#read-a-distribution-as-a-table) | |
| | | | [📝 3.1.3 · Choose a count model](03-probability-and-statistics/01-probability-theory/03-common-probability-distributions.md#choose-a-count-model) | |
| | | | [📝 3.1.4 · Compare individual outcomes with sample means](03-probability-and-statistics/01-probability-theory/04-limit-theorems.md#compare-individual-outcomes-with-sample-means) | |
| | | | [📝 3.1.5 · Average within and across routes](03-probability-and-statistics/01-probability-theory/05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes) | |
| | [📘 3.2 · Choose a summary that fits the question](03-probability-and-statistics/02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question) | | | |
| | [📘 3.3 · Infer from a sample](03-probability-and-statistics/03-inferential-statistics/README.md#infer-from-a-sample) | | | |
| | | | [📝 3.3.1 · Correct an uneven sample](03-probability-and-statistics/03-inferential-statistics/01-sampling-and-estimation.md#correct-an-uneven-sample) | |
| | | | [📝 3.3.2 · Check how surprising a result is](03-probability-and-statistics/03-inferential-statistics/02-hypothesis-testing.md#check-how-surprising-a-result-is) | |
| | | | [📝 3.3.3 · Measure benefit and a guardrail](03-probability-and-statistics/03-inferential-statistics/03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail) | |
| | | | [📝 3.3.4 · Check what interval coverage means](03-probability-and-statistics/03-inferential-statistics/04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means) | |
| | | | [📝 3.3.5 · Choose the randomization unit](03-probability-and-statistics/03-inferential-statistics/05-design-a-randomized-experiment.md#choose-the-randomization-unit) | |
| | | | [📝 3.3.6 · Find where experiment records disappear](03-probability-and-statistics/03-inferential-statistics/06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear) | |
| | [📘 3.4 · Update an uncertain success rate](03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate) | | | |
| | [📘 3.5 · Compare like with like](03-probability-and-statistics/05-causal-inference-optional-advanced/README.md#compare-like-with-like) | | | |
| | | | [📝 3.5.1 · Check identification before fitting](03-probability-and-statistics/05-causal-inference-optional-advanced/01-identification-estimation-and-sensitivity.md#check-identification-before-fitting) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-04"></a>

### 📘 Chapter 04 · Machine learning fundamentals

12 steps · course steps 65–76

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 04 · Machine learning fundamentals](04-machine-learning-fundamentals/README.md#machine-learning-fundamentals) | | | | |
| | [📘 4.1 · Decide whether examples should choose the rule](04-machine-learning-fundamentals/01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule) | | | |
| | [📘 4.2 · Match the learning setting to the available feedback](04-machine-learning-fundamentals/02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback) | | | |
| | [📘 4.3 · Choose what form the prediction must take](04-machine-learning-fundamentals/03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take) | | | |
| | [📘 4.4 · Separate choosing a model from checking it](04-machine-learning-fundamentals/04-core-concepts/README.md#separate-choosing-a-model-from-checking-it) | | | |
| | | | [📝 4.4.1 · Name inputs, labels and the candidate family](04-machine-learning-fundamentals/04-core-concepts/01-formal-setup.md#name-inputs-labels-and-the-candidate-family) | |
| | | | [📝 4.4.2 · Compare training success with new cases](04-machine-learning-fundamentals/04-core-concepts/02-generalization.md#compare-training-success-with-new-cases) | |
| | | | [📝 4.4.3 · State the assumptions behind a successful learner](04-machine-learning-fundamentals/04-core-concepts/03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner) | |
| | | | [📝 4.4.4 · Compare fixed parameters with stored examples](04-machine-learning-fundamentals/04-core-concepts/04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples) | |
| | | | [📝 4.4.5 · Choose an action using expected loss](04-machine-learning-fundamentals/04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss) | |
| | [📘 4.5 · Put the evaluation boundary into the workflow](04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) | | | |
| | | | [📝 4.5.1 · Write a decision brief before fitting](04-machine-learning-fundamentals/05-lifecycle/01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-05"></a>

### 📘 Chapter 05 · Problem framing and data collection

16 steps · course steps 77–92

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 05 · Problem framing and data collection](05-problem-framing-and-data-collection/README.md#problem-framing-and-data-collection) | | | | |
| | [📘 5.1 · Define the decision before fitting a model](05-problem-framing-and-data-collection/01-problem-definition/README.md#define-the-decision-before-fitting-a-model) | | | |
| | | | [📝 5.1.1 · Understand the use case and its baseline](05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) | |
| | | | [📝 5.1.2 · Choose a task, target and observation unit](05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit) | |
| | | | [📝 5.1.3 · Connect model errors to decision costs](05-problem-framing-and-data-collection/01-problem-definition/03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs) | |
| | | | [📝 5.1.4 · Make constraints measurable](05-problem-framing-and-data-collection/01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable) | |
| | | | [📝 5.1.5 · Draw the prediction and label timeline](05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline) | |
| | [📘 5.2 · Collect data for a declared observation](05-problem-framing-and-data-collection/02-data-collection/README.md#collect-data-for-a-declared-observation) | | | |
| | | | [📝 5.2.1 · Identify source formats and acquisition limits](05-problem-framing-and-data-collection/02-data-collection/01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits) | |
| | | | [📝 5.2.2 · Keep version, metadata and lineage](05-problem-framing-and-data-collection/02-data-collection/02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage) | |
| | | | [📝 5.2.3 · Write annotation rules before collecting labels](05-problem-framing-and-data-collection/02-data-collection/03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels) | |
| | | | [📝 5.2.4 · Audit quality beyond missing cells](05-problem-framing-and-data-collection/02-data-collection/04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells) | |
| | | | [📝 5.2.5 · Minimize data and control its use](05-problem-framing-and-data-collection/02-data-collection/05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use) | |
| | | | [📝 5.2.6 · Build a dataset as it existed at prediction time](05-problem-framing-and-data-collection/02-data-collection/06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time) | |
| | | | [📝 5.2.7 · Audit label validity and acquisition coverage](05-problem-framing-and-data-collection/02-data-collection/07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage) | |
| | | | [📝 5.2.8 · Join tables while keeping one row per order](05-problem-framing-and-data-collection/02-data-collection/08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-06"></a>

### 📘 Chapter 06 · Exploratory data analysis

10 steps · course steps 93–102

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 06 · Exploratory data analysis](06-exploratory-data-analysis-eda/README.md#exploratory-data-analysis) | | | | |
| | [📘 6.1 · Ask questions of the training records](06-exploratory-data-analysis-eda/01-goals-of-eda/README.md#ask-questions-of-the-training-records) | | | |
| | | | [📝 6.1.1 · Profile a permitted fitting cohort](06-exploratory-data-analysis-eda/01-goals-of-eda/01-profile-development-data.md#profile-a-permitted-fitting-cohort) | |
| | [📘 6.2 · Give each field a meaning before converting it](06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it) | | | |
| | | | [📝 6.2.1 · Choose a plot that matches the kind of value](06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value) | |
| | | | [📝 6.2.2 · Match a data issue to a checked action](06-exploratory-data-analysis-eda/02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action) | |
| | [📘 6.3 · Inspect one distribution at a time](06-exploratory-data-analysis-eda/03-univariate-analysis/README.md#inspect-one-distribution-at-a-time) | | | |
| | [📘 6.4 · Describe association without claiming its cause](06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause) | | | |
| | [📘 6.5 · Respect order, space and representation](06-exploratory-data-analysis-eda/05-specialized-eda/README.md#respect-order-space-and-representation) | | | |
| | [📘 6.6 · Turn a profile into a reproducible question log](06-exploratory-data-analysis-eda/06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-07"></a>

### 📘 Chapter 07 · Data cleaning and preprocessing

33 steps · course steps 103–135

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 07 · Data cleaning and preprocessing](07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing) | | | | |
| | [📘 7.1 · Was the shelf empty or unmeasured?](07-data-cleaning-and-preprocessing/01-handling-missing-values/README.md#was-the-shelf-empty-or-unmeasured) | | | |
| | | | [📝 7.1.1 · Which tokens carry missing information?](07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information) | |
| | | | [📝 7.1.2 · Why might values be absent?](07-data-cleaning-and-preprocessing/01-handling-missing-values/02-understanding-missingness-mechanisms.md#why-might-values-be-absent) | |
| | | | [📝 7.1.3 · Choose a rule you can reuse tomorrow](07-data-cleaning-and-preprocessing/01-handling-missing-values/03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) | |
| | | | | [🔸 7.1.3.1 · Count what complete-case deletion removes](07-data-cleaning-and-preprocessing/01-handling-missing-values/03-handling-strategies.md#count-what-complete-case-deletion-removes) |
| | | | | [🔸 7.1.3.2 · Fill a gap without looking into the future](07-data-cleaning-and-preprocessing/01-handling-missing-values/03-handling-strategies.md#fill-a-gap-without-looking-into-the-future) |
| | | | | [🔸 7.1.3.3 · Borrow information from a similar observation](07-data-cleaning-and-preprocessing/01-handling-missing-values/03-handling-strategies.md#borrow-information-from-a-similar-observation) |
| | | | | [🔸 7.1.3.4 · Distinguish observed and filled values](07-data-cleaning-and-preprocessing/01-handling-missing-values/03-handling-strategies.md#distinguish-observed-and-filled-values) |
| | [📘 7.2 · Define one observation before deduplicating](07-data-cleaning-and-preprocessing/02-removing-duplicates/README.md#define-one-observation-before-deduplicating) | | | |
| | | | [📝 7.2.1 · Prove replay safety](07-data-cleaning-and-preprocessing/02-removing-duplicates/01-exact-duplicates.md#prove-replay-safety) | |
| | | | [📝 7.2.2 · Use a similarity match as a review candidate](07-data-cleaning-and-preprocessing/02-removing-duplicates/02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate) | |
| | [📘 7.3 · Normalize units before comparing values](07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values) | | | |
| | | | [📝 7.3.1 · Decode a date from the supplier's contract](07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract) | |
| | | | | [🔸 7.3.1.1 · Protect identifiers and literal codes](07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/01-standardizing-formats.md#protect-identifiers-and-literal-codes) |
| | | | [📝 7.3.2 · Constrain a spelling repair](07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair) | |
| | | | [📝 7.3.3 · Check values together](07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/03-validating-data.md#check-values-together) | |
| | [📘 7.4 · Handling outliers](07-data-cleaning-and-preprocessing/04-handling-outliers/README.md#handling-outliers) | | | |
| | | | [📝 7.4.1 · Detection methods](07-data-cleaning-and-preprocessing/04-handling-outliers/01-detection-methods.md#detection-methods) | |
| | | | | [🔸 7.4.1.1 · Visual methods](07-data-cleaning-and-preprocessing/04-handling-outliers/01-detection-methods.md#visual-methods) |
| | | | | [🔸 7.4.1.2 · Statistical methods](07-data-cleaning-and-preprocessing/04-handling-outliers/01-detection-methods.md#statistical-methods) |
| | | | | [🔸 7.4.1.3 · Model-based methods](07-data-cleaning-and-preprocessing/04-handling-outliers/01-detection-methods.md#model-based-methods) |
| | | | [📝 7.4.2 · Handling strategies](07-data-cleaning-and-preprocessing/04-handling-outliers/02-handling-strategies.md#handling-strategies) | |
| | | | [📝 7.4.3 · Choose a robust response to an extreme value](07-data-cleaning-and-preprocessing/04-handling-outliers/03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value) | |
| | [📘 7.5 · Give each field a contract](07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/README.md#give-each-field-a-contract) | | | |
| | | | [📝 7.5.1 · Preserve meaning when cleaning text](07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/01-text-data-cleaning.md#preserve-meaning-when-cleaning-text) | |
| | | | [📝 7.5.2 · Do not turn every nonempty string into true](07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/02-boolean-data.md#do-not-turn-every-nonempty-string-into-true) | |
| | | | [📝 7.5.3 · Put two clock readings on one timeline](07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/03-date-and-time-data.md#put-two-clock-readings-on-one-timeline) | |
| | | | [📝 7.5.4 · Preserve an integer identifier exactly](07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/04-large-numbers.md#preserve-an-integer-identifier-exactly) | |
| | | | [📝 7.5.5 · Check a media asset against its label](07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/05-image-audio-and-video-data.md#check-a-media-asset-against-its-label) | |
| | | | [📝 7.5.6 · Validate coordinates and links](07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links) | |
| | [📘 7.6 · Count the rare class before resampling](07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling) | | | |
| | | | [📝 7.6.1 · Check the probability behind a high alert count](07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-08"></a>

### 📘 Chapter 08 · Feature engineering and feature selection

31 steps · course steps 136–166

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 08 · Feature engineering and feature selection](08-feature-engineering-and-feature-selection/README.md#feature-engineering-and-feature-selection) | | | | |
| | [📘 8.1 · Turn category names into model inputs](08-feature-engineering-and-feature-selection/01-categorical-encoding/README.md#turn-category-names-into-model-inputs) | | | |
| | | | [📝 8.1.1 · Give an unordered category its own column](08-feature-engineering-and-feature-selection/01-categorical-encoding/01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column) | |
| | | | [📝 8.1.2 · Encode a true order explicitly](08-feature-engineering-and-feature-selection/01-categorical-encoding/02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly) | |
| | | | [📝 8.1.3 · Keep target information out of a row’s encoding](08-feature-engineering-and-feature-selection/01-categorical-encoding/03-keep-target-information-out-of-a-row-s-encoding.md#keep-target-information-out-of-a-rows-encoding) | |
| | | | [📝 8.1.4 · Control a growing category vocabulary](08-feature-engineering-and-feature-selection/01-categorical-encoding/04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary) | |
| | [📘 8.2 · Choose a scale in the fitting partition](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/README.md#choose-a-scale-in-the-fitting-partition) | | | |
| | | | [📝 8.2.1 · Test min-max scaling beyond its fitted endpoints](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints) | |
| | | | [📝 8.2.2 · Reuse the training mean and spread](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread) | |
| | | | [📝 8.2.3 · State the logarithm base and its domain](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain) | |
| | | | [📝 8.2.4 · Measure robust scaling with an explicit quartile rule](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule) | |
| | | | [📝 8.2.5 · Fit a power transform inside training](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training) | |
| | | | [📝 8.2.6 · Inspect rank mapping and boundary behavior](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior) | |
| | | | [📝 8.2.7 · Distinguish column scaling from row normalization](08-feature-engineering-and-feature-selection/02-scaling-and-transformation/07-distinguish-column-scaling-from-row-normalization.md#distinguish-column-scaling-from-row-normalization) | |
| | [📘 8.3 · Build a feature that exists at prediction time](08-feature-engineering-and-feature-selection/03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time) | | | |
| | | | [📝 8.3.1 · Declare bin edges and boundary inclusion](08-feature-engineering-and-feature-selection/03-feature-construction/01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion) | |
| | | | [📝 8.3.2 · Inspect polynomial terms and interactions](08-feature-engineering-and-feature-selection/03-feature-construction/02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions) | |
| | | | [📝 8.3.3 · Give domain features units and a cutoff](08-feature-engineering-and-feature-selection/03-feature-construction/03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff) | |
| | | | [📝 8.3.4 · Bound automated feature generation](08-feature-engineering-and-feature-selection/03-feature-construction/04-bound-automated-feature-generation.md#bound-automated-feature-generation) | |
| | | | [📝 8.3.5 · Check spline boundaries and historical windows](08-feature-engineering-and-feature-selection/03-feature-construction/05-check-spline-boundaries-and-historical-windows.md#check-spline-boundaries-and-historical-windows) | |
| | [📘 8.4 · Select a transformation for the task contract](08-feature-engineering-and-feature-selection/04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract) | | | |
| | [📘 8.5 · Keep a feature only for a stated reason](08-feature-engineering-and-feature-selection/05-feature-selection/README.md#keep-a-feature-only-for-a-stated-reason) | | | |
| | | | [📝 8.5.1 · Match a filter statistic to its inputs](08-feature-engineering-and-feature-selection/05-feature-selection/01-match-a-filter-statistic-to-its-inputs.md#match-a-filter-statistic-to-its-inputs) | |
| | | | [📝 8.5.2 · Compare feature subsets within development](08-feature-engineering-and-feature-selection/05-feature-selection/02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development) | |
| | | | [📝 8.5.3 · Inspect selection inside model fitting](08-feature-engineering-and-feature-selection/05-feature-selection/03-inspect-selection-inside-model-fitting.md#inspect-selection-inside-model-fitting) | |
| | | | [📝 8.5.4 · Measure importance on a held-out development set](08-feature-engineering-and-feature-selection/05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set) | |
| | | | [📝 8.5.5 · Read a feature comparison with its units](08-feature-engineering-and-feature-selection/05-feature-selection/05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units) | |
| | | | [📝 8.5.6 · Measure how a selected feature changes across folds](08-feature-engineering-and-feature-selection/05-feature-selection/06-measure-how-a-selected-feature-changes-across-folds.md#measure-how-a-selected-feature-changes-across-folds) | |
| | [📘 8.6 · Reduce dimensions without using future outcomes](08-feature-engineering-and-feature-selection/06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes) | | | |
| | [📘 8.7 · Keep preprocessing and prediction together](08-feature-engineering-and-feature-selection/07-pipelines/README.md#keep-preprocessing-and-prediction-together) | | | |
| | | | [📝 8.7.1 · Trace feature names, unknowns and schema at inference](08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-09"></a>

### 📘 Chapter 09 · Split data for the question you will answer

17 steps · course steps 167–183

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 09 · Split data for the question you will answer](09-data-splitting-validation-strategy-and-data-leakage/README.md#split-data-for-the-question-you-will-answer) | | | | |
| | [📘 9.1 · Give every split a declared job](09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) | | | |
| | [📘 9.2 · Create a holdout from the intended population](09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/README.md#create-a-holdout-from-the-intended-population) | | | |
| | | | [📝 9.2.1 · Choose split sizes for evidence precision](09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision) | |
| | | | [📝 9.2.2 · Stratify when class proportions matter](09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter) | |
| | [📘 9.3 · Rotate development folds while preserving the contract](09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract) | | | |
| | | | [📝 9.3.1 · Compare standard cross-validation schemes](09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes) | |
| | | | [📝 9.3.2 · Respect group and time structure](09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) | |
| | | | [📝 9.3.3 · Keep candidate selection inside nested validation](09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation) | |
| | | | [📝 9.3.4 · Choose the partition for your deployment claim](09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim) | |
| | | | [📝 9.3.5 · Distinguish future existing and new customers](09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers) | |
| | | | [📝 9.3.6 · Weight evaluation for the intended population](09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population) | |
| | [📘 9.4 · Recognize an unfair look at the answer](09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer) | | | |
| | | | [📝 9.4.1 · Trace leakage through data and identities](09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities) | |
| | | | [📝 9.4.2 · Fit every learned transformation on training only](09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only) | |
| | | | [📝 9.4.3 · Reserve calibration, policy and final cohorts](09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts) | |
| | [📘 9.5 · Evaluate the distribution you intend to serve](09-data-splitting-validation-strategy-and-data-leakage/05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-10"></a>

### 📘 Chapter 10 · Supervised learning

23 steps · course steps 184–206

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 10 · Supervised learning](10-supervised-learning/README.md#supervised-learning) | | | | |
| | [📘 10.1 · Regression baseline](10-supervised-learning/01-baselines/README.md#regression-baseline) | | | |
| | [📘 10.2 · A fitted line on measured inputs](10-supervised-learning/02-linear-models-for-regression/README.md#a-fitted-line-on-measured-inputs) | | | |
| | | | [📝 10.2.1 · Fit linear regression with a stable solver](10-supervised-learning/02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver) | |
| | | | [📝 10.2.2 · Expand a polynomial feature inside the pipeline](10-supervised-learning/02-linear-models-for-regression/02-expand-a-polynomial-feature-inside-the-pipeline.md#expand-a-polynomial-feature-inside-the-pipeline) | |
| | | | [📝 10.2.3 · Shrink a coefficient using training-fold evidence](10-supervised-learning/02-linear-models-for-regression/03-shrink-a-coefficient-using-training-fold-evidence.md#shrink-a-coefficient-using-training-fold-evidence) | |
| | | | [📝 10.2.4 · Reduce sensitivity to one large residual](10-supervised-learning/02-linear-models-for-regression/04-reduce-sensitivity-to-one-large-residual.md#reduce-sensitivity-to-one-large-residual) | |
| | | | [📝 10.2.5 · Distinguish count responses from multiple outputs](10-supervised-learning/02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#distinguish-count-responses-from-multiple-outputs) | |
| | | | [📝 10.2.6 · Return a transformed target to currency units](10-supervised-learning/02-linear-models-for-regression/06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units) | |
| | | | [📝 10.2.7 · Combine occurrence and positive count size](10-supervised-learning/02-linear-models-for-regression/07-combine-occurrence-and-positive-count-size.md#combine-occurrence-and-positive-count-size) | |
| | [📘 10.3 · Predict an event before choosing an action](10-supervised-learning/03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action) | | | |
| | | | [📝 10.3.1 · Trace logistic probability and its cutoff](10-supervised-learning/03-linear-models-for-classification/01-trace-logistic-probability-and-its-cutoff.md#trace-logistic-probability-and-its-cutoff) | |
| | | | [📝 10.3.2 · Compare a margin score with a probability](10-supervised-learning/03-linear-models-for-classification/02-compare-a-margin-score-with-a-probability.md#compare-a-margin-score-with-a-probability) | |
| | [📘 10.4 · Use stored examples as the prediction rule](10-supervised-learning/04-instance-based-learning/README.md#use-stored-examples-as-the-prediction-rule) | | | |
| | | | [📝 10.4.1 · Inspect the nearest neighbors before trusting a prediction](10-supervised-learning/04-instance-based-learning/01-inspect-the-nearest-neighbors-before-trusting-a-prediction.md#inspect-the-nearest-neighbors-before-trusting-a-prediction) | |
| | [📘 10.5 · Use a probability model for the observed features](10-supervised-learning/05-probabilistic-models/README.md#use-a-probability-model-for-the-observed-features) | | | |
| | | | [📝 10.5.1 · Inspect the conditional-independence assumption](10-supervised-learning/05-probabilistic-models/01-inspect-the-conditional-independence-assumption.md#inspect-the-conditional-independence-assumption) | |
| | | | [📝 10.5.2 · Compare a shared covariance with separate class covariance](10-supervised-learning/05-probabilistic-models/02-compare-a-shared-covariance-with-separate-class-covariance.md#compare-a-shared-covariance-with-separate-class-covariance) | |
| | [📘 10.6 · Fit a margin on a scaled feature](10-supervised-learning/06-support-vector-machines-svm/README.md#fit-a-margin-on-a-scaled-feature) | | | |
| | [📘 10.7 · Read a root split and its leaves](10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves) | | | |
| | [📘 10.8 · Choose whether labels can occur together](10-supervised-learning/08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together) | | | |
| | | | [📝 10.8.1 · Declare the shape and cost of structured answers](10-supervised-learning/08-multi-class-and-multi-label-strategies/01-declare-the-shape-and-cost-of-structured-answers.md#declare-the-shape-and-cost-of-structured-answers) | |
| | [📘 10.9 · Choose from evidence and constraints](10-supervised-learning/09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-11"></a>

### 📘 Chapter 11 · Ensemble Learning

12 steps · course steps 207–218

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 11 · Ensemble Learning](11-ensemble-learning/README.md#ensemble-learning) | | | | |
| | [📘 11.1 · Ensemble Principles](11-ensemble-learning/01-ensemble-principles/README.md#ensemble-principles) | | | |
| | [📘 11.2 · Bagging](11-ensemble-learning/02-bagging/README.md#bagging) | | | |
| | | | [📝 11.2.1 · Bootstrap Aggregating](11-ensemble-learning/02-bagging/01-bootstrap-aggregating.md#bootstrap-aggregating) | |
| | | | [📝 11.2.2 · Random Forest](11-ensemble-learning/02-bagging/02-random-forest.md#random-forest) | |
| | [📘 11.3 · Boosting](11-ensemble-learning/03-boosting/README.md#boosting) | | | |
| | | | [📝 11.3.1 · AdaBoost](11-ensemble-learning/03-boosting/01-adaboost.md#adaboost) | |
| | | | [📝 11.3.2 · Gradient Boosting Machines (GBM)](11-ensemble-learning/03-boosting/02-gradient-boosting-machines-gbm.md#gradient-boosting-machines-gbm) | |
| | | | [📝 11.3.3 · Modern Gradient Boosting Libraries](11-ensemble-learning/03-boosting/03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries) | |
| | [📘 11.4 · Stacking and Blending](11-ensemble-learning/04-stacking-and-blending/README.md#stacking-and-blending) | | | |
| | | | [📝 11.4.1 · Build and Verify an Out-of-Fold Stack](11-ensemble-learning/04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack) | |
| | [📘 11.5 · Practical Considerations](11-ensemble-learning/05-practical-considerations/README.md#practical-considerations) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-12"></a>

### 📘 Chapter 12 · Unsupervised learning

23 steps · course steps 219–241

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 12 · Unsupervised learning](12-unsupervised-learning/README.md#unsupervised-learning) | | | | |
| | [📘 12.1 · Look for groups without outcome labels](12-unsupervised-learning/01-clustering/README.md#look-for-groups-without-outcome-labels) | | | |
| | | | [📝 12.1.1 · Trace a K-Means assignment and center update](12-unsupervised-learning/01-clustering/01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update) | |
| | | | [📝 12.1.2 · Inspect how a hierarchy joins nearby groups](12-unsupervised-learning/01-clustering/02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups) | |
| | | | [📝 12.1.3 · Keep density noise distinct from a new-data decision](12-unsupervised-learning/01-clustering/03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision) | |
| | | | [📝 12.1.4 · Read soft assignments from a mixture](12-unsupervised-learning/01-clustering/04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture) | |
| | | | [📝 12.1.5 · Choose a clustering geometry before interpreting it](12-unsupervised-learning/01-clustering/05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it) | |
| | | | [📝 12.1.6 · Measure separation and agreement without confusing them](12-unsupervised-learning/01-clustering/06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them) | |
| | | | [📝 12.1.7 · Hand-trace a responsibility and inspect stability](12-unsupervised-learning/01-clustering/07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability) | |
| | [📘 12.2 · Separate compression from grouping](12-unsupervised-learning/02-dimensionality-reduction/README.md#separate-compression-from-grouping) | | | |
| | | | [📝 12.2.1 · Inspect a fitted linear decomposition](12-unsupervised-learning/02-dimensionality-reduction/01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition) | |
| | | | [📝 12.2.2 · Treat a neighborhood embedding as a visualization](12-unsupervised-learning/02-dimensionality-reduction/02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization) | |
| | | | [📝 12.2.3 · Train a small reconstruction network](12-unsupervised-learning/02-dimensionality-reduction/03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network) | |
| | | | [📝 12.2.4 · Identify the labels used by discriminant analysis](12-unsupervised-learning/02-dimensionality-reduction/04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis) | |
| | | | [📝 12.2.5 · Compare a random projection with a fitted variance direction](12-unsupervised-learning/02-dimensionality-reduction/05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction) | |
| | [📘 12.3 · Investigate an unusual observation before acting](12-unsupervised-learning/03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting) | | | |
| | | | [📝 12.3.1 · Use a covariance-aware distance with its assumptions](12-unsupervised-learning/03-anomaly-detection/01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions) | |
| | | | [📝 12.3.2 · Compare anomaly models under a novelty contract](12-unsupervised-learning/03-anomaly-detection/02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract) | |
| | | | [📝 12.3.3 · Report alert precision with its denominator](12-unsupervised-learning/03-anomaly-detection/03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator) | |
| | | | [📝 12.3.4 · Compare novelty alerts under a fixed queue budget](12-unsupervised-learning/03-anomaly-detection/04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget) | |
| | [📘 12.4 · Compute support, confidence and lift from baskets](12-unsupervised-learning/04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets) | | | |
| | [📘 12.5 · Fit a density and keep its units](12-unsupervised-learning/05-density-estimation/README.md#fit-a-density-and-keep-its-units) | | | |
| | [📘 12.6 · Select the unsupervised task before the algorithm](12-unsupervised-learning/06-algorithm-summary/README.md#select-the-unsupervised-task-before-the-algorithm) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-13"></a>

### 📘 Chapter 13 · Learn with scarce labels and reusable representations

14 steps · course steps 242–255

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 13 · Learn with scarce labels and reusable representations](13-semi-supervised-and-self-supervised-learning/README.md#learn-with-scarce-labels-and-reusable-representations) | | | | |
| | [📘 13.1 · Learn with a small labeled subset](13-semi-supervised-and-self-supervised-learning/01-semi-supervised/README.md#learn-with-a-small-labeled-subset) | | | |
| | | | [📝 13.1.1 · Check smoothness and cluster assumptions](13-semi-supervised-and-self-supervised-learning/01-semi-supervised/01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions) | |
| | | | [📝 13.1.2 · Compare classical label-sharing methods](13-semi-supervised-and-self-supervised-learning/01-semi-supervised/02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods) | |
| | | | [📝 13.1.3 · Use consistency without inventing target evidence](13-semi-supervised-and-self-supervised-learning/01-semi-supervised/03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence) | |
| | | | [📝 13.1.4 · Audit continuous pseudo-labels in regression](13-semi-supervised-and-self-supervised-learning/01-semi-supervised/04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression) | |
| | [📘 13.2 · Create supervision from the input itself](13-semi-supervised-and-self-supervised-learning/02-self-supervised/README.md#create-supervision-from-the-input-itself) | | | |
| | | | [📝 13.2.1 · Choose a pretext task with a valid target](13-semi-supervised-and-self-supervised-learning/02-self-supervised/01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target) | |
| | | | [📝 13.2.2 · Compare representation similarities](13-semi-supervised-and-self-supervised-learning/02-self-supervised/02-compare-representation-similarities.md#compare-representation-similarities) | |
| | | | [📝 13.2.3 · Freeze representations for a linear probe](13-semi-supervised-and-self-supervised-learning/02-self-supervised/03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe) | |
| | [📘 13.3 · Decide which scarce labels to acquire](13-semi-supervised-and-self-supervised-learning/03-related-settings/README.md#decide-which-scarce-labels-to-acquire) | | | |
| | | | [📝 13.3.1 · Evaluate before each incremental update](13-semi-supervised-and-self-supervised-learning/03-related-settings/01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update) | |
| | | | [📝 13.3.2 · Separate tasks, domains and federated clients](13-semi-supervised-and-self-supervised-learning/03-related-settings/02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients) | |
| | | | [📝 13.3.3 · Compare training orders with a fixed budget](13-semi-supervised-and-self-supervised-learning/03-related-settings/03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-14"></a>

### 📘 Chapter 14 · Model training and optimization

20 steps · course steps 256–275

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 14 · Model training and optimization](14-model-training-and-optimization/README.md#model-training-and-optimization) | | | | |
| | [📘 14.1 · Choose what an error costs](14-model-training-and-optimization/01-loss-functions/README.md#choose-what-an-error-costs) | | | |
| | | | [📝 14.1.1 · Compare regression losses on the same residuals](14-model-training-and-optimization/01-loss-functions/01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals) | |
| | | | [📝 14.1.2 · Read a probability loss before thresholding](14-model-training-and-optimization/01-loss-functions/02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding) | |
| | | | [📝 14.1.3 · Keep ranking and distance objectives distinct](14-model-training-and-optimization/01-loss-functions/03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct) | |
| | [📘 14.2 · Take a step using the objective slope](14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope) | | | |
| | | | [📝 14.2.1 · Compare full and sequential gradients](14-model-training-and-optimization/02-optimization-algorithms/01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients) | |
| | | | [📝 14.2.2 · Track a remembered gradient](14-model-training-and-optimization/02-optimization-algorithms/02-track-a-remembered-gradient.md#track-a-remembered-gradient) | |
| | | | [📝 14.2.3 · Declare the learning-rate schedule](14-model-training-and-optimization/02-optimization-algorithms/03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule) | |
| | | | [📝 14.2.4 · Check finite values and clip a gradient deliberately](14-model-training-and-optimization/02-optimization-algorithms/04-check-finite-values-and-clip-a-gradient-deliberately.md#check-finite-values-and-clip-a-gradient-deliberately) | |
| | [📘 14.3 · Choose which complexity you constrain](14-model-training-and-optimization/03-regularization-techniques/README.md#choose-which-complexity-you-constrain) | | | |
| | | | [📝 14.3.1 · Compare coupled and decoupled adaptive decay](14-model-training-and-optimization/03-regularization-techniques/01-compare-coupled-and-decoupled-adaptive-decay.md#compare-coupled-and-decoupled-adaptive-decay) | |
| | | | [📝 14.3.2 · Save a checkpoint using development performance](14-model-training-and-optimization/03-regularization-techniques/02-save-a-checkpoint-using-development-performance.md#save-a-checkpoint-using-development-performance) | |
| | | | [📝 14.3.3 · Constrain a tree before comparing errors](14-model-training-and-optimization/03-regularization-techniques/03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors) | |
| | [📘 14.4 · Count the comparisons in a search budget](14-model-training-and-optimization/04-hyperparameter-optimization/README.md#count-the-comparisons-in-a-search-budget) | | | |
| | | | [📝 14.4.1 · Choose a candidate under a fixed metric](14-model-training-and-optimization/04-hyperparameter-optimization/01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric) | |
| | | | [📝 14.4.2 · Sample a scale and preserve the final test](14-model-training-and-optimization/04-hyperparameter-optimization/02-sample-a-scale-and-preserve-the-final-test.md#sample-a-scale-and-preserve-the-final-test) | |
| | | | [📝 14.4.3 · Audit an automated selection result](14-model-training-and-optimization/04-hyperparameter-optimization/03-audit-an-automated-selection-result.md#audit-an-automated-selection-result) | |
| | [📘 14.5 · Compare training progress with development behavior](14-model-training-and-optimization/05-training-workflow-and-diagnostics/README.md#compare-training-progress-with-development-behavior) | | | |
| | | | [📝 14.5.1 · Check a gradient and its update before tuning](14-model-training-and-optimization/05-training-workflow-and-diagnostics/01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-15"></a>

### 📘 Chapter 15 · Model Evaluation, Selection, and Comparison

22 steps · course steps 276–297

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 15 · Model Evaluation, Selection, and Comparison](15-model-evaluation-selection-and-comparison/README.md#model-evaluation-selection-and-comparison) | | | | |
| | [📘 15.1 · Classification Metrics](15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics) | | | |
| | | | [📝 15.1.1 · Confusion-Matrix-Based Metrics](15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) | |
| | | | [📝 15.1.2 · Threshold-Independent Metrics](15-model-evaluation-selection-and-comparison/01-classification-metrics/02-threshold-independent-metrics.md#threshold-independent-metrics) | |
| | | | [📝 15.1.3 · Probability Calibration](15-model-evaluation-selection-and-comparison/01-classification-metrics/03-probability-calibration.md#probability-calibration) | |
| | | | [📝 15.1.4 · Decision Thresholds](15-model-evaluation-selection-and-comparison/01-classification-metrics/04-decision-thresholds.md#decision-thresholds) | |
| | | | [📝 15.1.5 · Measure Calibration and Choose a Decision](15-model-evaluation-selection-and-comparison/01-classification-metrics/05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision) | |
| | | | [📝 15.1.6 · Evaluate a Policy That Sends Some Cases to People](15-model-evaluation-selection-and-comparison/01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people) | |
| | [📘 15.2 · Regression Metrics](15-model-evaluation-selection-and-comparison/02-regression-metrics/README.md#regression-metrics) | | | |
| | | | [📝 15.2.1 · Check Regression Metric Edge Cases](15-model-evaluation-selection-and-comparison/02-regression-metrics/01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases) | |
| | [📘 15.3 · Metrics for Other Tasks](15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/README.md#metrics-for-other-tasks) | | | |
| | | | [📝 15.3.1 · Measure Mistakes on Ordered Ratings](15-model-evaluation-selection-and-comparison/03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings) | |
| | [📘 15.4 · Visualization for Model Evaluation](15-model-evaluation-selection-and-comparison/04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation) | | | |
| | [📘 15.5 · Error Analysis](15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis) | | | |
| | [📘 15.6 · Model Selection and Comparison](15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/README.md#model-selection-and-comparison) | | | |
| | | | [📝 15.6.1 · Selection Principles](15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles) | |
| | | | [📝 15.6.2 · Statistical Comparison](15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/02-statistical-comparison.md#statistical-comparison) | |
| | | | [📝 15.6.3 · Information Criteria (Statistical Models)](15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/03-information-criteria-statistical-models.md#information-criteria-statistical-models) | |
| | | | [📝 15.6.4 · Compare Paired Results and Practical Effects](15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects) | |
| | [📘 15.7 · Robustness and Reliability Testing](15-model-evaluation-selection-and-comparison/07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing) | | | |
| | [📘 15.8 · Offline vs. Online Evaluation](15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation) | | | |
| | | | [📝 15.8.1 · Check Which Outcomes You Can Observe](15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-16"></a>

### 📘 Chapter 16 · Interpretability and explainable AI

8 steps · course steps 298–305

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 16 · Interpretability and explainable AI](16-interpretability-and-explainable-ai-xai/README.md#interpretability-and-explainable-ai) | | | | |
| | [📘 16.1 · State what an explanation is allowed to explain](16-interpretability-and-explainable-ai-xai/01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain) | | | |
| | [📘 16.2 · Read coefficients on the scale they were fitted](16-interpretability-and-explainable-ai-xai/02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted) | | | |
| | [📘 16.3 · Ask what a global perturbation changes](16-interpretability-and-explainable-ai-xai/03-global-methods/README.md#ask-what-a-global-perturbation-changes) | | | |
| | [📘 16.4 · Compute a local attribution and its baseline](16-interpretability-and-explainable-ai-xai/04-local-methods/README.md#compute-a-local-attribution-and-its-baseline) | | | |
| | [📘 16.5 · Check a gradient attribution against its output difference](16-interpretability-and-explainable-ai-xai/05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference) | | | |
| | [📘 16.6 · Test the limits before communicating an explanation](16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation) | | | |
| | | | [📝 16.6.1 · Publish a versioned stability report](16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-17"></a>

### 📘 Chapter 17 · Responsible AI: fairness, privacy and security

11 steps · course steps 306–316

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 17 · Responsible AI: fairness, privacy and security](17-responsible-ai-fairness-privacy-and-security/README.md#responsible-ai-fairness-privacy-and-security) | | | | |
| | [📘 17.1 · Record who is accountable and how decisions can be challenged](17-responsible-ai-fairness-privacy-and-security/01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged) | | | |
| | [📘 17.2 · Compare harms using an explicit decision policy](17-responsible-ai-fairness-privacy-and-security/02-fairness/README.md#compare-harms-using-an-explicit-decision-policy) | | | |
| | | | [📝 17.2.1 · Locate bias through the full data lifecycle](17-responsible-ai-fairness-privacy-and-security/02-fairness/01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle) | |
| | | | [📝 17.2.2 · Name the denominator in each fairness definition](17-responsible-ai-fairness-privacy-and-security/02-fairness/02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition) | |
| | | | [📝 17.2.3 · Mitigate a stated harm and verify side effects](17-responsible-ai-fairness-privacy-and-security/02-fairness/03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects) | |
| | | | [📝 17.2.4 · Audit intersections and uncertainty](17-responsible-ai-fairness-privacy-and-security/02-fairness/04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty) | |
| | | | [📝 17.2.5 · Combine fairness evidence with recourse](17-responsible-ai-fairness-privacy-and-security/02-fairness/05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse) | |
| | [📘 17.3 · State the privacy mechanism and threat model](17-responsible-ai-fairness-privacy-and-security/03-privacy/README.md#state-the-privacy-mechanism-and-threat-model) | | | |
| | [📘 17.4 · Enforce security at the tool and artifact boundary](17-responsible-ai-fairness-privacy-and-security/04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary) | | | |
| | [📘 17.5 · Plan abstention, robustness and resource evidence](17-responsible-ai-fairness-privacy-and-security/05-safety/README.md#plan-abstention-robustness-and-resource-evidence) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-18"></a>

### 📘 Chapter 18 · Deep learning

24 steps · course steps 317–340

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 18 · Deep learning](18-deep-learning/README.md#deep-learning) | | | | |
| | [📘 18.1 · Read a weighted input](18-deep-learning/01-neural-network-fundamentals/README.md#read-a-weighted-input) | | | |
| | | | [📝 18.1.1 · Compose two layers with an activation](18-deep-learning/01-neural-network-fundamentals/01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation) | |
| | | | [📝 18.1.2 · Compare activations at a stated input](18-deep-learning/01-neural-network-fundamentals/02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input) | |
| | | | [📝 18.1.3 · Follow a gradient through a computation graph](18-deep-learning/01-neural-network-fundamentals/03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph) | |
| | | | [📝 18.1.4 · Match logits and targets to the loss interface](18-deep-learning/01-neural-network-fundamentals/04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface) | |
| | | | [📝 18.1.5 · Check one update three ways](18-deep-learning/01-neural-network-fundamentals/05-check-one-update-three-ways.md#check-one-update-three-ways) | |
| | [📘 18.2 · Read a batch and its device](18-deep-learning/02-deep-learning-frameworks/README.md#read-a-batch-and-its-device) | | | |
| | [📘 18.3 · Observe loss under repeated updates](18-deep-learning/03-training-deep-networks/README.md#observe-loss-under-repeated-updates) | | | |
| | | | [📝 18.3.1 · Set initialization scale from layer widths](18-deep-learning/03-training-deep-networks/01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths) | |
| | | | [📝 18.3.2 · Name the dimensions used for normalization](18-deep-learning/03-training-deep-networks/02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization) | |
| | | | [📝 18.3.3 · Distinguish dropout training and evaluation](18-deep-learning/03-training-deep-networks/03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation) | |
| | | | [📝 18.3.4 · Accumulate the same gradient under a declared reduction](18-deep-learning/03-training-deep-networks/04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction) | |
| | | | [📝 18.3.5 · Check a tiny batch before scaling up](18-deep-learning/03-training-deep-networks/05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up) | |
| | | | [📝 18.3.6 · Prove a saved parameter set reloads correctly](18-deep-learning/03-training-deep-networks/06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly) | |
| | [📘 18.4 · Slide one shared filter across a signal](18-deep-learning/04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal) | | | |
| | [📘 18.5 · Carry a state through ordered inputs](18-deep-learning/05-sequence-models/README.md#carry-a-state-through-ordered-inputs) | | | |
| | | | [📝 18.5.1 · Inspect a gated recurrent unit's shape](18-deep-learning/05-sequence-models/01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape) | |
| | | | [📝 18.5.2 · Mask future positions before attention](18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention) | |
| | [📘 18.6 · Inspect the information lost through a bottleneck](18-deep-learning/06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck) | | | |
| | [📘 18.7 · Aggregate a declared neighborhood](18-deep-learning/07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood) | | | |
| | | | [📝 18.7.1 · Separate graph structure from hidden labels](18-deep-learning/07-graph-neural-networks-gnns-specialized/01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels) | |
| | [📘 18.8 · Freeze a feature extractor deliberately](18-deep-learning/08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately) | | | |
| | [📘 18.9 · Represent a category without inventing order](18-deep-learning/09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-19"></a>

### 📘 Chapter 19 · Time Series Analysis and Forecasting

10 steps · course steps 341–350

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 19 · Time Series Analysis and Forecasting](19-time-series-analysis-and-forecasting/README.md#time-series-analysis-and-forecasting) | | | | |
| | [📘 19.1 · Time Series Fundamentals](19-time-series-analysis-and-forecasting/01-time-series-fundamentals/README.md#time-series-fundamentals) | | | |
| | [📘 19.2 · Statistical Forecasting Methods](19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/README.md#statistical-forecasting-methods) | | | |
| | | | [📝 19.2.1 · Build AR, MA, ARMA and Intermittent-Demand Baselines](19-time-series-analysis-and-forecasting/02-statistical-forecasting-methods/01-build-ar-ma-arma-and-intermittent-demand-baselines.md#build-ar-ma-arma-and-intermittent-demand-baselines) | |
| | [📘 19.3 · Machine Learning for Forecasting](19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/README.md#machine-learning-for-forecasting) | | | |
| | | | [📝 19.3.1 · Backtest With a Fixed Forecast Origin](19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin) | |
| | [📘 19.4 · Deep Learning for Time Series](19-time-series-analysis-and-forecasting/04-deep-learning-for-time-series/README.md#deep-learning-for-time-series) | | | |
| | [📘 19.5 · Evaluation for Time Series](19-time-series-analysis-and-forecasting/05-evaluation-for-time-series/README.md#evaluation-for-time-series) | | | |
| | [📘 19.6 · Time Series Anomaly Detection and Other Tasks](19-time-series-analysis-and-forecasting/06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks) | | | |
| | [📘 19.7 · Tools](19-time-series-analysis-and-forecasting/07-tools/README.md#tools) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-20"></a>

### 📘 Chapter 20 · Natural language processing

10 steps · course steps 351–360

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 20 · Natural language processing](20-natural-language-processing-nlp/README.md#natural-language-processing) | | | | |
| | [📘 20.1 · Preserve text meaning before normalizing it](20-natural-language-processing-nlp/01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it) | | | |
| | [📘 20.2 · Fit a vocabulary on training documents](20-natural-language-processing-nlp/02-text-representation/README.md#fit-a-vocabulary-on-training-documents) | | | |
| | [📘 20.3 · Build a classical text baseline before adding scale](20-natural-language-processing-nlp/03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale) | | | |
| | [📘 20.4 · Trace attention with and without a future mask](20-natural-language-processing-nlp/04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask) | | | |
| | [📘 20.5 · Specify the output contract of a language task](20-natural-language-processing-nlp/05-core-tasks/README.md#specify-the-output-contract-of-a-language-task) | | | |
| | [📘 20.6 · Score complete entity spans separately from tokens](20-natural-language-processing-nlp/06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens) | | | |
| | | | [📝 20.6.1 · Keep documents disjoint and align subwords to characters](20-natural-language-processing-nlp/06-evaluation/01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters) | |
| | [📘 20.7 · Inspect the sampling contract before a speech model](20-natural-language-processing-nlp/07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model) | | | |
| | [📘 20.8 · Choose a library by its task and artifact contract](20-natural-language-processing-nlp/08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-21"></a>

### 📘 Chapter 21 · Computer vision from pixels to deployment contracts

14 steps · course steps 361–374

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 21 · Computer vision from pixels to deployment contracts](21-computer-vision-cv/README.md#computer-vision-from-pixels-to-deployment-contracts) | | | | |
| | [📘 21.1 · Read pixels and channels before choosing features](21-computer-vision-cv/01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features) | | | |
| | [📘 21.2 · Transform images and annotations together](21-computer-vision-cv/02-preprocessing/README.md#transform-images-and-annotations-together) | | | |
| | | | [📝 21.2.1 · Choose color only when its signal matters](21-computer-vision-cv/02-preprocessing/01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters) | |
| | [📘 21.3 · Choose outputs for the vision question](21-computer-vision-cv/03-vision-tasks/README.md#choose-outputs-for-the-vision-question) | | | |
| | | | [📝 21.3.1 · Classify a small image before scaling architectures](21-computer-vision-cv/03-vision-tasks/01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures) | |
| | | | [📝 21.3.2 · Evaluate boxes with the same coordinate convention](21-computer-vision-cv/03-vision-tasks/02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention) | |
| | | | [📝 21.3.3 · Separate pixel classes and object instances](21-computer-vision-cv/03-vision-tasks/03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances) | |
| | | | [📝 21.3.4 · Match other vision outputs to their error units](21-computer-vision-cv/03-vision-tasks/04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units) | |
| | | | [📝 21.3.5 · Audit region metrics and scene boundaries](21-computer-vision-cv/03-vision-tasks/05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries) | |
| | [📘 21.4 · Sample video with a temporal question](21-computer-vision-cv/04-video/README.md#sample-video-with-a-temporal-question) | | | |
| | | | [📝 21.4.1 · Distinguish object motion from camera motion](21-computer-vision-cv/04-video/01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion) | |
| | [📘 21.5 · Inspect image-text similarity and grounding](21-computer-vision-cv/05-multimodal/README.md#inspect-image-text-similarity-and-grounding) | | | |
| | [📘 21.6 · Preserve preprocessing through deployment](21-computer-vision-cv/06-deployment/README.md#preserve-preprocessing-through-deployment) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-22"></a>

### 📘 Chapter 22 · Recommender systems

9 steps · course steps 375–383

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 22 · Recommender systems](22-recommender-systems/README.md#recommender-systems) | | | | |
| | [📘 22.1 · Distinguish a missing interaction from a rejection](22-recommender-systems/01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection) | | | |
| | [📘 22.2 · Compare a popularity score and content similarity](22-recommender-systems/02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity) | | | |
| | [📘 22.3 · Inspect a two-tower retrieval score](22-recommender-systems/03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score) | | | |
| | [📘 22.4 · Measure what candidate generation leaves out](22-recommender-systems/04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out) | | | |
| | [📘 22.5 · State whether the objective scores items or orders](22-recommender-systems/05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders) | | | |
| | [📘 22.6 · Read a ranking metric with its denominator](22-recommender-systems/06-evaluation/README.md#read-a-ranking-metric-with-its-denominator) | | | |
| | | | [📝 22.6.1 · Audit an exposure-aware popularity policy](22-recommender-systems/06-evaluation/01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy) | |
| | [📘 22.7 · Declare an exploration probability](22-recommender-systems/07-advanced-topics-optional/README.md#declare-an-exploration-probability) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-23"></a>

### 📘 Chapter 23 · Generative AI and Foundation Models

19 steps · course steps 384–402

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 23 · Generative AI and Foundation Models](23-generative-ai-and-foundation-models/README.md#generative-ai-and-foundation-models) | | | | |
| | [📘 23.1 · Generative Modeling Foundations](23-generative-ai-and-foundation-models/01-generative-modeling-foundations/README.md#generative-modeling-foundations) | | | |
| | [📘 23.2 · Large Language Models (LLMs)](23-generative-ai-and-foundation-models/02-large-language-models-llms/README.md#large-language-models-llms) | | | |
| | | | [📝 23.2.1 · Architecture and Pre-Training](23-generative-ai-and-foundation-models/02-large-language-models-llms/01-architecture-and-pre-training.md#architecture-and-pre-training) | |
| | | | [📝 23.2.2 · Post-Training and Alignment](23-generative-ai-and-foundation-models/02-large-language-models-llms/02-post-training-and-alignment.md#post-training-and-alignment) | |
| | | | [📝 23.2.3 · Inference and Decoding](23-generative-ai-and-foundation-models/02-large-language-models-llms/03-inference-and-decoding.md#inference-and-decoding) | |
| | [📘 23.3 · Adapting Foundation Models](23-generative-ai-and-foundation-models/03-adapting-foundation-models/README.md#adapting-foundation-models) | | | |
| | | | [📝 23.3.1 · Prompt Engineering](23-generative-ai-and-foundation-models/03-adapting-foundation-models/01-prompt-engineering.md#prompt-engineering) | |
| | | | [📝 23.3.2 · Fine-Tuning](23-generative-ai-and-foundation-models/03-adapting-foundation-models/02-fine-tuning.md#fine-tuning) | |
| | | | [📝 23.3.3 · Retrieval-Augmented Generation (RAG)](23-generative-ai-and-foundation-models/03-adapting-foundation-models/03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag) | |
| | | | [📝 23.3.4 · Agents and Tool Use](23-generative-ai-and-foundation-models/03-adapting-foundation-models/04-agents-and-tool-use.md#agents-and-tool-use) | |
| | | | [📝 23.3.5 · Verify Grounded Answers and Tool Trajectories](23-generative-ai-and-foundation-models/03-adapting-foundation-models/05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories) | |
| | | | [📝 23.3.6 · Connect a Lesson Tool Through Model Context Protocol](23-generative-ai-and-foundation-models/03-adapting-foundation-models/06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol) | |
| | [📘 23.4 · Multimodal Foundation Models](23-generative-ai-and-foundation-models/04-multimodal-foundation-models/README.md#multimodal-foundation-models) | | | |
| | [📘 23.5 · Evaluating Generative Models](23-generative-ai-and-foundation-models/05-evaluating-generative-models/README.md#evaluating-generative-models) | | | |
| | [📘 23.6 · Other Generative Model Families](23-generative-ai-and-foundation-models/06-other-generative-model-families/README.md#other-generative-model-families) | | | |
| | | | [📝 23.6.1 · Introduce Energy-Based Models](23-generative-ai-and-foundation-models/06-other-generative-model-families/01-introduce-energy-based-models.md#introduce-energy-based-models) | |
| | [📘 23.7 · LLM Engineering and Operations (LLMOps)](23-generative-ai-and-foundation-models/07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops) | | | |
| | [📘 23.8 · Risks and Responsible Use](23-generative-ai-and-foundation-models/08-risks-and-responsible-use/README.md#risks-and-responsible-use) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-24"></a>

### 📘 Chapter 24 · Reinforcement Learning

13 steps · course steps 403–415

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 24 · Reinforcement Learning](24-reinforcement-learning/README.md#reinforcement-learning) | | | | |
| | [📘 24.1 · Key Concepts](24-reinforcement-learning/01-key-concepts/README.md#key-concepts) | | | |
| | [📘 24.2 · Mathematical Framework](24-reinforcement-learning/02-mathematical-framework/README.md#mathematical-framework) | | | |
| | [📘 24.3 · Dynamic Programming (Known Model)](24-reinforcement-learning/03-dynamic-programming-known-model/README.md#dynamic-programming-known-model) | | | |
| | [📘 24.4 · Model-Free Methods](24-reinforcement-learning/04-model-free-methods/README.md#model-free-methods) | | | |
| | | | [📝 24.4.1 · Value-Based Methods](24-reinforcement-learning/04-model-free-methods/01-value-based-methods.md#value-based-methods) | |
| | | | [📝 24.4.2 · Policy-Based Methods (Policy Optimization)](24-reinforcement-learning/04-model-free-methods/02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization) | |
| | | | [📝 24.4.3 · Actor–Critic Methods](24-reinforcement-learning/04-model-free-methods/03-actor-critic-methods.md#actorcritic-methods) | |
| | | | [📝 24.4.4 · Verify a Tabular RL Experiment](24-reinforcement-learning/04-model-free-methods/04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment) | |
| | [📘 24.5 · Model-Based Methods](24-reinforcement-learning/05-model-based-methods/README.md#model-based-methods) | | | |
| | [📘 24.6 · Advanced Topics (Optional)](24-reinforcement-learning/06-advanced-topics-optional/README.md#advanced-topics-optional) | | | |
| | | | [📝 24.6.1 · Evaluate a Policy From Logged Data](24-reinforcement-learning/06-advanced-topics-optional/01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data) | |
| | [📘 24.7 · Applications and Tools](24-reinforcement-learning/07-applications-and-tools/README.md#applications-and-tools) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-25"></a>

### 📘 Chapter 25 · Machine learning system design

7 steps · course steps 416–422

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 25 · Machine learning system design](25-machine-learning-system-design/README.md#machine-learning-system-design) | | | | |
| | [📘 25.1 · Design the decision and its interfaces](25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces) | | | |
| | [📘 25.2 · Choose batch,online or streaming by the deadline](25-machine-learning-system-design/02-patterns/README.md#choose-batchonline-or-streaming-by-the-deadline) | | | |
| | [📘 25.3 · Keep online and historical features consistent](25-machine-learning-system-design/03-data-infrastructure/README.md#keep-online-and-historical-features-consistent) | | | |
| | [📘 25.4 · Specify reliability,cost and ownership](25-machine-learning-system-design/04-service-requirements/README.md#specify-reliabilitycost-and-ownership) | | | |
| | | | [📝 25.4.1 · Calculate capacity and bound the queue](25-machine-learning-system-design/04-service-requirements/01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue) | |
| | [📘 25.5 · Apply one design method to different use cases](25-machine-learning-system-design/05-case-studies/README.md#apply-one-design-method-to-different-use-cases) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-26"></a>

### 📘 Chapter 26 · MLOps and Machine Learning Engineering

11 steps · course steps 423–433

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 26 · MLOps and Machine Learning Engineering](26-mlops-and-machine-learning-engineering/README.md#mlops-and-machine-learning-engineering) | | | | |
| | [📘 26.1 · MLOps Foundations](26-mlops-and-machine-learning-engineering/01-mlops-foundations/README.md#mlops-foundations) | | | |
| | [📘 26.2 · Software Engineering for ML](26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/README.md#software-engineering-for-ml) | | | |
| | | | [📝 26.2.1 · Move a Notebook Into Tested Software](26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software) | |
| | [📘 26.3 · Versioning and Reproducibility](26-mlops-and-machine-learning-engineering/03-versioning-and-reproducibility/README.md#versioning-and-reproducibility) | | | |
| | [📘 26.4 · ML Pipelines and Orchestration](26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/README.md#ml-pipelines-and-orchestration) | | | |
| | | | [📝 26.4.1 · Evolve a Data Contract Safely](26-mlops-and-machine-learning-engineering/04-ml-pipelines-and-orchestration/01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely) | |
| | [📘 26.5 · CI/CD for Machine Learning](26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning) | | | |
| | | | [📝 26.5.1 · Promote, Recover and Reproduce a Model Release](26-mlops-and-machine-learning-engineering/05-ci-cd-for-machine-learning/01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release) | |
| | [📘 26.6 · Containers and Infrastructure](26-mlops-and-machine-learning-engineering/06-containers-and-infrastructure/README.md#containers-and-infrastructure) | | | |
| | [📘 26.7 · Governance and Documentation](26-mlops-and-machine-learning-engineering/07-governance-and-documentation/README.md#governance-and-documentation) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-27"></a>

### 📘 Chapter 27 · Model Deployment and Serving

10 steps · course steps 434–443

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 27 · Model Deployment and Serving](27-model-deployment-and-serving/README.md#model-deployment-and-serving) | | | | |
| | [📘 27.1 · Deployment Patterns](27-model-deployment-and-serving/01-deployment-patterns/README.md#deployment-patterns) | | | |
| | | | [📝 27.1.1 · Reconcile a Batch Run and a Safe Retry](27-model-deployment-and-serving/01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry) | |
| | [📘 27.2 · Model Packaging and Serialization](27-model-deployment-and-serving/02-model-packaging-and-serialization/README.md#model-packaging-and-serialization) | | | |
| | [📘 27.3 · Serving Models via APIs](27-model-deployment-and-serving/03-serving-models-via-apis/README.md#serving-models-via-apis) | | | |
| | [📘 27.4 · Deployment Platforms](27-model-deployment-and-serving/04-deployment-platforms/README.md#deployment-platforms) | | | |
| | [📘 27.5 · Model Optimization for Inference](27-model-deployment-and-serving/05-model-optimization-for-inference/README.md#model-optimization-for-inference) | | | |
| | [📘 27.6 · Safe Rollout Strategies](27-model-deployment-and-serving/06-safe-rollout-strategies/README.md#safe-rollout-strategies) | | | |
| | [📘 27.7 · Serving Concerns](27-model-deployment-and-serving/07-serving-concerns/README.md#serving-concerns) | | | |
| | | | [📝 27.7.1 · Test Serving Failure Modes and Edge Deployment](27-model-deployment-and-serving/07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-28"></a>

### 📘 Chapter 28 · Monitoring and maintenance

12 steps · course steps 444–455

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 28 · Monitoring and maintenance](28-monitoring-and-maintenance/README.md#monitoring-and-maintenance) | | | | |
| | [📘 28.1 · Monitor data,decisions,outcomes and service together](28-monitoring-and-maintenance/01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together) | | | |
| | | | [📝 28.1.1 · Score outcomes only when they are available](28-monitoring-and-maintenance/01-monitoring-signals/01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available) | |
| | | | [📝 28.1.2 · Distinguish observable shift from its cause](28-monitoring-and-maintenance/01-monitoring-signals/02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause) | |
| | | | [📝 28.1.3 · Monitor request reliability and resource use](28-monitoring-and-maintenance/01-monitoring-signals/03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use) | |
| | | | [📝 28.1.4 · Match late outcomes to frozen prediction identities](28-monitoring-and-maintenance/01-monitoring-signals/04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities) | |
| | [📘 28.2 · Choose a drift comparison with assumptions](28-monitoring-and-maintenance/02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions) | | | |
| | [📘 28.3 · Tie alerts to an owner and a response](28-monitoring-and-maintenance/03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response) | | | |
| | | | [📝 28.3.1 · Triage a changed cohort while labels mature](28-monitoring-and-maintenance/03-alert-response/01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature) | |
| | [📘 28.4 · Validate a replacement before promotion](28-monitoring-and-maintenance/04-maintenance/README.md#validate-a-replacement-before-promotion) | | | |
| | [📘 28.5 · Draw a dashboard with honest denominators](28-monitoring-and-maintenance/05-visualization/README.md#draw-a-dashboard-with-honest-denominators) | | | |
| | [📘 28.6 · Choose tools around evidence and ownership](28-monitoring-and-maintenance/06-tools/README.md#choose-tools-around-evidence-and-ownership) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-29"></a>

### 📘 Chapter 29 · Distributed and scalable machine learning

9 steps · course steps 456–464

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 29 · Distributed and scalable machine learning](29-distributed-and-scalable-machine-learning/README.md#distributed-and-scalable-machine-learning) | | | | |
| | [📘 29.1 · Process data in bounded chunks](29-distributed-and-scalable-machine-learning/01-data-processing/README.md#process-data-in-bounded-chunks) | | | |
| | [📘 29.2 · Synchronize one declared training objective](29-distributed-and-scalable-machine-learning/02-distributed-training/README.md#synchronize-one-declared-training-objective) | | | |
| | | | [📝 29.2.1 · Partition data,parameters or pipeline stages](29-distributed-and-scalable-machine-learning/02-distributed-training/01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages) | |
| | | | [📝 29.2.2 · Measure communication and plan failure recovery](29-distributed-and-scalable-machine-learning/02-distributed-training/02-measure-communication-and-plan-failure-recovery.md#measure-communication-and-plan-failure-recovery) | |
| | | | [📝 29.2.3 · Distribute trials without touching final evidence](29-distributed-and-scalable-machine-learning/02-distributed-training/03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence) | |
| | | | [📝 29.2.4 · Recover a complete simulated worker checkpoint](29-distributed-and-scalable-machine-learning/02-distributed-training/04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint) | |
| | [📘 29.3 · Scale inference under a measured latency contract](29-distributed-and-scalable-machine-learning/03-inference/README.md#scale-inference-under-a-measured-latency-contract) | | | |
| | [📘 29.4 · Profile cost per useful result](29-distributed-and-scalable-machine-learning/04-efficiency/README.md#profile-cost-per-useful-result) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-30"></a>

### 📘 Chapter 30 · Practice Datasets

22 steps · course steps 465–486

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 30 · Practice Datasets](30-practice-datasets/README.md#practice-datasets) | | | | |
| | [📘 30.1 · How to Use These Datasets](30-practice-datasets/01-how-to-use-these-datasets/README.md#how-to-use-these-datasets) | | | |
| | | | [📝 30.1.1 · Specify and Verify a Dataset Card](30-practice-datasets/01-how-to-use-these-datasets/01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card) | |
| | [📘 30.2 · Tabular Classification Datasets](30-practice-datasets/02-tabular-classification-datasets/README.md#tabular-classification-datasets) | | | |
| | | | [📝 30.2.1 · Titanic Dataset](30-practice-datasets/02-tabular-classification-datasets/01-titanic-dataset.md#titanic-dataset) | |
| | | | [📝 30.2.2 · UCI Adult Income Dataset](30-practice-datasets/02-tabular-classification-datasets/02-uci-adult-income-dataset.md#uci-adult-income-dataset) | |
| | | | [📝 30.2.3 · Bank Marketing Dataset](30-practice-datasets/02-tabular-classification-datasets/03-bank-marketing-dataset.md#bank-marketing-dataset) | |
| | | | [📝 30.2.4 · Heart Disease Dataset](30-practice-datasets/02-tabular-classification-datasets/04-heart-disease-dataset.md#heart-disease-dataset) | |
| | | | [📝 30.2.5 · Iris Dataset](30-practice-datasets/02-tabular-classification-datasets/05-iris-dataset.md#iris-dataset) | |
| | [📘 30.3 · Tabular Regression Datasets](30-practice-datasets/03-tabular-regression-datasets/README.md#tabular-regression-datasets) | | | |
| | | | [📝 30.3.1 · Salary and Experience Dataset](30-practice-datasets/03-tabular-regression-datasets/01-salary-and-experience-dataset.md#salary-and-experience-dataset) | |
| | | | [📝 30.3.2 · House Prices Dataset (Ames, Iowa)](30-practice-datasets/03-tabular-regression-datasets/02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa) | |
| | | | [📝 30.3.3 · Boston Housing Dataset (Deprecated) → California Housing](30-practice-datasets/03-tabular-regression-datasets/03-boston-housing-dataset-deprecated-california-housing.md) | |
| | | | [📝 30.3.4 · Wine Quality Dataset](30-practice-datasets/03-tabular-regression-datasets/04-wine-quality-dataset.md#wine-quality-dataset) | |
| | [📘 30.4 · Image Datasets](30-practice-datasets/04-image-datasets/README.md#image-datasets) | | | |
| | | | [📝 30.4.1 · MNIST Dataset](30-practice-datasets/04-image-datasets/01-mnist-dataset.md#mnist-dataset) | |
| | | | [📝 30.4.2 · Fashion-MNIST](30-practice-datasets/04-image-datasets/02-fashion-mnist.md#fashion-mnist) | |
| | [📘 30.5 · Unsupervised Learning Datasets](30-practice-datasets/05-unsupervised-learning-datasets/README.md#unsupervised-learning-datasets) | | | |
| | | | [📝 30.5.1 · Customer Segmentation Dataset](30-practice-datasets/05-unsupervised-learning-datasets/01-customer-segmentation-dataset.md#customer-segmentation-dataset) | |
| | [📘 30.6 · Data Cleaning Practice Datasets](30-practice-datasets/06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets) | | | |
| | | | [📝 30.6.1 · Google Play Store Apps Dataset](30-practice-datasets/06-data-cleaning-practice-datasets/01-google-play-store-apps-dataset.md#google-play-store-apps-dataset) | |
| | [📘 30.7 · Additional Datasets by Domain](30-practice-datasets/07-additional-datasets-by-domain/README.md#additional-datasets-by-domain) | | | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-31"></a>

### 📘 Chapter 31 · Practical Projects and Real-World Applications

7 steps · course steps 487–493

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 31 · Practical Projects and Real-World Applications](31-practical-projects-and-real-world-applications/README.md#practical-projects-and-real-world-applications) | | | | |
| | [📘 31.1 · Beginner Projects](31-practical-projects-and-real-world-applications/01-beginner-projects/README.md#beginner-projects) | | | |
| | [📘 31.2 · Intermediate Projects](31-practical-projects-and-real-world-applications/02-intermediate-projects/README.md#intermediate-projects) | | | |
| | [📘 31.3 · Advanced / Production Projects](31-practical-projects-and-real-world-applications/03-advanced-production-projects/README.md) | | | |
| | [📘 31.4 · Real-World Application Areas](31-practical-projects-and-real-world-applications/04-real-world-application-areas/README.md#real-world-application-areas) | | | |
| | [📘 31.5 · Building a Portfolio and Professional Practice](31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/README.md#building-a-portfolio-and-professional-practice) | | | |
| | | | [📝 31.5.1 · Document Portfolio Evidence](31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-32"></a>

### 📘 Chapter 32 · Getting started from zero

10 steps · course steps 494–503

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 32 · Getting started from zero](32-getting-started-from-zero/README.md#getting-started-from-zero) | | | | |
| | [📘 32.1 · Find a saved program](32-getting-started-from-zero/01-files-and-folders/README.md#find-a-saved-program) | | | |
| | | | [📝 32.1.1 · Open and save a course project](32-getting-started-from-zero/01-files-and-folders/01-open-and-save.md#open-and-save-a-course-project) | |
| | [📘 32.2 · Check that your interpreter runs](32-getting-started-from-zero/02-python-setup/README.md#check-that-your-interpreter-runs) | | | |
| | | | [📝 32.2.1 · Verify the interpreter and run a script](32-getting-started-from-zero/02-python-setup/01-verify-and-run.md#verify-the-interpreter-and-run-a-script) | |
| | [📘 32.3 · Choose an action from an item count](32-getting-started-from-zero/03-first-prediction/README.md#choose-an-action-from-an-item-count) | | | |
| | | | [📝 32.3.1 · Predict with a threshold rule](32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) | |
| | | | [📝 32.3.2 · Learn a rule from examples](32-getting-started-from-zero/03-first-prediction/02-learn-a-rule.md#learn-a-rule-from-examples) | |
| | [📘 32.4 · Plan a useful second attempt](32-getting-started-from-zero/04-entry-diagnostic/README.md#plan-a-useful-second-attempt) | | | |
| | | | [📝 32.4.1 · Choose a starting lesson](32-getting-started-from-zero/04-entry-diagnostic/01-choose-a-starting-lesson.md#choose-a-starting-lesson) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-33"></a>

### 📘 Chapter 33 · A bridge into mathematics

13 steps · course steps 504–516

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 33 · A bridge into mathematics](33-math-bridge/README.md#a-bridge-into-mathematics) | | | | |
| | [📘 33.1 · Count the parcels](33-math-bridge/01-arithmetic/README.md#count-the-parcels) | | | |
| | | [🔹 33.1.st01 · Read a change on a number line](33-math-bridge/01-arithmetic/README.md#read-a-change-on-a-number-line) | | |
| | | | [📝 33.1.1 · Compare numbers with meaningful units](33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) | |
| | | | | [🔸 33.1.1.1 · Read a share and a packing rate](33-math-bridge/01-arithmetic/01-compare-units.md#read-a-share-and-a-packing-rate) |
| | [📘 33.2 · Use a rule with a changing input](33-math-bridge/02-algebra-functions-and-graphs/README.md#use-a-rule-with-a-changing-input) | | | |
| | | | [📝 33.2.1 · Read a graph and evaluate a function](33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) | |
| | [📘 33.3 · Read a compact calculation](33-math-bridge/03-notation-and-language/README.md#read-a-compact-calculation) | | | |
| | | | [📝 33.3.1 · Read symbols and expand compact expressions](33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) | |
| | [📘 33.4 · Use angles and complex coordinates](33-math-bridge/04-trigonometry-complex/README.md#use-angles-and-complex-coordinates) | | | |
| | | | [📝 33.4.1 · Read amplitude,frequency and phase](33-math-bridge/04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase) | |
| | [📘 33.5 · Check the logic behind a claim](33-math-bridge/05-reasoning-proof/README.md#check-the-logic-behind-a-claim) | | | |
| | | | [📝 33.5.1 · State assumptions in a proof](33-math-bridge/05-reasoning-proof/01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-34"></a>

### 📘 Chapter 34 · Probabilistic ML and Uncertainty

13 steps · course steps 517–529

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 34 · Probabilistic ML and Uncertainty](34-probabilistic-ml-and-uncertainty/README.md#probabilistic-ml-and-uncertainty) | | | | |
| | [📘 34.1 · Uncertainty and Decisions](34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/README.md#uncertainty-and-decisions) | | | |
| | | | [📝 34.1.1 · Distinguish Probability, Intervals and Abstention](34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention) | |
| | [📘 34.2 · Probabilistic Regression](34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/README.md#probabilistic-regression) | | | |
| | | | [📝 34.2.1 · Bayesian Linear Regression](34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/01-bayesian-linear-regression.md#bayesian-linear-regression) | |
| | | | [📝 34.2.2 · Gaussian Process Regression](34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/02-gaussian-process-regression.md#gaussian-process-regression) | |
| | | | [📝 34.2.3 · Share Information Across Groups With Partial Pooling](34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling) | |
| | [📘 34.3 · Probabilistic Graphical Models](34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/README.md#probabilistic-graphical-models) | | | |
| | | | [📝 34.3.1 · Factorization and Inference](34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/01-factorization-and-inference.md#factorization-and-inference) | |
| | [📘 34.4 · Predictive Uncertainty Methods](34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods) | | | |
| | | | [📝 34.4.1 · Split Conformal Prediction](34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/01-split-conformal-prediction.md#split-conformal-prediction) | |
| | | | [📝 34.4.2 · Model-Based Approaches](34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/02-model-based-approaches.md#model-based-approaches) | |
| | | | [📝 34.4.3 · Return a Set of Plausible Classes](34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-35"></a>

### 📘 Chapter 35 · Survival and Time-to-Event Analysis

7 steps · course steps 530–536

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 35 · Survival and Time-to-Event Analysis](35-survival-and-time-to-event-analysis/README.md#survival-and-time-to-event-analysis) | | | | |
| | [📘 35.1 · Time-to-Event Data and Observation](35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation) | | | |
| | | | [📝 35.1.1 · Define the Risk Set and Observation Window](35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window) | |
| | [📘 35.2 · Estimation and Modeling](35-survival-and-time-to-event-analysis/02-estimation-and-modeling/README.md#estimation-and-modeling) | | | |
| | | | [📝 35.2.1 · Estimate Survival and Fit a Cox Model](35-survival-and-time-to-event-analysis/02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model) | |
| | [📘 35.3 · Evaluation Under Censoring](35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/README.md#evaluation-under-censoring) | | | |
| | | | [📝 35.3.1 · Compare Models at a Declared Horizon](35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-36"></a>

### 📘 Chapter 36 · Search and Information Retrieval

7 steps · course steps 537–543

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 36 · Search and Information Retrieval](36-search-and-information-retrieval/README.md#search-and-information-retrieval) | | | | |
| | [📘 36.1 · Lexical Retrieval](36-search-and-information-retrieval/01-lexical-retrieval/README.md#lexical-retrieval) | | | |
| | | | [📝 36.1.1 · Build an Inverted Index and a BM25 Baseline](36-search-and-information-retrieval/01-lexical-retrieval/01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline) | |
| | [📘 36.2 · Dense and Hybrid Retrieval](36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/README.md#dense-and-hybrid-retrieval) | | | |
| | | | [📝 36.2.1 · Compare Candidate Generation and Re-Ranking](36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking) | |
| | [📘 36.3 · Retrieval Evaluation](36-search-and-information-retrieval/03-retrieval-evaluation/README.md#retrieval-evaluation) | | | |
| | | | [📝 36.3.1 · Separate Relevance, Index Recall and Downstream Quality](36-search-and-information-retrieval/03-retrieval-evaluation/01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-37"></a>

### 📘 Chapter 37 · Audio and speech machine learning

5 steps · course steps 544–548

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 37 · Audio and speech machine learning](37-audio-and-speech-ml/README.md#audio-and-speech-machine-learning) | | | | |
| | [📘 37.1 · Sample a waveform with units and an identity](37-audio-and-speech-ml/01-signals-representations/README.md#sample-a-waveform-with-units-and-an-identity) | | | |
| | | | [📝 37.1.1 · Read time and frequency representations](37-audio-and-speech-ml/01-signals-representations/01-read-time-and-frequency-representations.md#read-time-and-frequency-representations) | |
| | [📘 37.2 · Match the audio task to its outputs](37-audio-and-speech-ml/02-audio-tasks/README.md#match-the-audio-task-to-its-outputs) | | | |
| | | | [📝 37.2.1 · Classify grouped recordings and score a transcript](37-audio-and-speech-ml/02-audio-tasks/01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-38"></a>

### 📘 Chapter 38 · Research and Experimental Practice

9 steps · course steps 549–557

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 38 · Research and Experimental Practice](38-research-and-experimental-practice/README.md#research-and-experimental-practice) | | | | |
| | [📘 38.1 · Read and Plan](38-research-and-experimental-practice/01-read-and-plan/README.md#read-and-plan) | | | |
| | | | [📝 38.1.1 · Turn a Claim Into a Replication Protocol](38-research-and-experimental-practice/01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol) | |
| | [📘 38.2 · Execute and Report](38-research-and-experimental-practice/02-execute-and-report/README.md#execute-and-report) | | | |
| | | | [📝 38.2.1 · Run an Ablation and Write a Negative-Results Report](38-research-and-experimental-practice/02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report) | |
| | [📘 38.3 · Advanced Electives](38-research-and-experimental-practice/03-advanced-electives/README.md#advanced-electives) | | | |
| | | | [📝 38.3.1 · Geospatial ML](38-research-and-experimental-practice/03-advanced-electives/01-geospatial-ml.md#geospatial-ml) | |
| | | | [📝 38.3.2 · Scientific ML](38-research-and-experimental-practice/03-advanced-electives/02-scientific-ml.md#scientific-ml) | |
| | | | [📝 38.3.3 · Neuro-Symbolic ML](38-research-and-experimental-practice/03-advanced-electives/03-neuro-symbolic-ml.md#neuro-symbolic-ml) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-39"></a>

### 📘 Chapter 39 · Mastery Assessments and Capstones

10 steps · course steps 558–567

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 39 · Mastery Assessments and Capstones](39-mastery-assessments-and-capstones/README.md#mastery-assessments-and-capstones) | | | | |
| | [📘 39.1 · Readiness and Spaced Review](39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/README.md#readiness-and-spaced-review) | | | |
| | | | [📝 39.1.1 · Show Progress at Each Stage](39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/01-show-progress-at-each-stage.md#show-progress-at-each-stage) | |
| | [📘 39.2 · Reference Lessons](39-mastery-assessments-and-capstones/02-reference-lessons/README.md#reference-lessons) | | | |
| | | | [📝 39.2.1 · Demonstrate Intuition, Manual Work, Code and Transfer](39-mastery-assessments-and-capstones/02-reference-lessons/01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer) | |
| | [📘 39.3 · Required Capstones](39-mastery-assessments-and-capstones/03-required-capstones/README.md#required-capstones) | | | |
| | | | [📝 39.3.1 · Classical ML and Decision-Making](39-mastery-assessments-and-capstones/03-required-capstones/01-classical-ml-and-decision-making.md#classical-ml-and-decision-making) | |
| | | | [📝 39.3.2 · Local Production and Monitoring](39-mastery-assessments-and-capstones/03-required-capstones/02-local-production-and-monitoring.md#local-production-and-monitoring) | |
| | [📘 39.4 · Specialization Projects](39-mastery-assessments-and-capstones/04-specialization-projects/README.md#specialization-projects) | | | |
| | | | [📝 39.4.1 · Demonstrate Transfer in a Chosen Domain](39-mastery-assessments-and-capstones/04-specialization-projects/01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain) | |

[↑ Back to the chapter map](#contents-chapter-map)

<a id="contents-chapter-40"></a>

### 📘 Chapter 40 · Clean your first dataset

12 steps · course steps 568–579

| Chapter | Topic | Subtopic | Section | Subsection |
|---|---|---|---|---|
| [📖 40 · Clean your first dataset](40-clean-your-first-dataset/README.md#clean-your-first-dataset) | | | | |
| | [📘 40.1 · Read the raw order files](40-clean-your-first-dataset/01-read-the-raw-order-files/README.md#read-the-raw-order-files) | | | |
| | | | [📝 40.1.1 · See what each row represents](40-clean-your-first-dataset/01-read-the-raw-order-files/01-see-what-each-row-represents.md#see-what-each-row-represents) | |
| | [📘 40.2 · Clean the training file](40-clean-your-first-dataset/02-clean-the-training-file/README.md#clean-the-training-file) | | | |
| | | | [📝 40.2.1 · Agree on rules for text counts and duplicates](40-clean-your-first-dataset/02-clean-the-training-file/01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates) | |
| | | | [📝 40.2.2 · Learn a replacement for a blank count](40-clean-your-first-dataset/02-clean-the-training-file/02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count) | |
| | [📘 40.3 · Use the same rules on later orders](40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/README.md#use-the-same-rules-on-later-orders) | | | |
| | | | [📝 40.3.1 · Apply the saved contract without fitting again](40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again) | |
| | | | [📝 40.3.2 · Run and check one complete cleaning job](40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job) | |
| | | | [📝 40.3.3 · Check what an importer changes](40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md#check-what-an-importer-changes) | |
| | [📘 40.4 · Try one without copying the walkthrough](40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/README.md#try-one-without-copying-the-walkthrough) | | | |
| | | | [📝 40.4.1 · Clean new stock records](40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/01-clean-new-stock-records.md#clean-new-stock-records) | |

[↑ Back to the chapter map](#contents-chapter-map)

🏁 After the final Chapter 40 lesson, open the [course completion page](docs/course-complete.md).

<!-- checkpoint09-contents:end -->
