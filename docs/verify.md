# ✅ Verify an extracted course

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Extract the complete ZIP first. Open a terminal in the folder containing the course README. Use Python 3.12. The three environments below keep the core libraries separate from the optional inference-runtime dependencies. Creating them beside the extracted folder keeps the verification copy small.

## Verify the beginner learning units

From the repository root, run `python tools/seven_step_coverage.py --check`. The check matches each goal with its readiness statement, checks the three local navigation labels, locates the paper exercise before its worked answer, and verifies all seven step anchors. To rebuild and verify the offline pages, run `python tools/build_workbook.py`. The [coverage table](seven-step-coverage.md) records each first-read judgment.

For the content check, compare the opening goal, the worked case in step 5 and the closing exercise. The [first-read review](beginner-readability-review.html) brings these together for each of the 579 units. Each goal and paper example were written against the unit’s actual closing task. The source checks verify their placement and links. The difficulty ratings are editorial judgments; understanding and transfer have not been independently measured with first-time learners.

### Results of the beginner revision

| Check | Executed result |
|---|---|
| Lesson examples | All 538 non-chapter Python examples ran. 537 matched the displayed output directly. The debugging lesson raised its expected error and the corrected program produced the expected result. |
| Shared model | The training and evaluation program fitted on 96 synthetic calls. Separate groups of 96 supplied calibration, policy selection and final evaluation. The training-only preprocessing and customer-group checks passed. |
| API | FastAPI accepted the valid and missing-count cases, handled an unfamiliar channel and rejected invalid fields. The separate loopback HTTP suite checked 18 prediction-parity cases, reload, rollback and 40 concurrent requests. |
| Browser | Headless Edge followed a nested step link, opened the file-saving lesson’s optional backend explanation, reached its answer key, displayed four live form results and showed validation and connection-failure feedback. |
| Worked values | The synthetic training records contain 88 measured counts. Their range is 0–5, median is 3 and inclusive quartiles are 1 and 4. A six-contact probe maps to 1.2 on the min–max ruler; nine crosses the outlier fence of 8.5. Both are valid counts. |
| Coverage | All 579 checked units have one opening goal, a named practice and answer, a matching readiness statement, distinct local navigation labels and seven individually reachable steps. |

Runtime for the checks was Python 3.12.10 on Windows. The source and navigation checks ran on the course inventory, and the integrity checks used a distribution copy with the manifest’s recorded line endings. The handful of live browser interactions supplement the automated link check. They do not measure whether a learner can complete all 579 exercises independently.

## Install the CPU dependencies

| Environment | Packages |
|---|---|
| Core | Install `requirements-review.txt`, `01-prerequisites-programming-and-tooling/requirements.txt` and `06-exploratory-data-analysis-eda/requirements.txt`. Add the [Chapter 18 CPU build of PyTorch](../18-deep-learning/README.md). |
| Advanced | Install [advanced-application-requirements.txt](advanced-application-requirements.txt) in its own virtual environment. This provides ONNX conversion and runtime, PocketSphinx and their numerical dependencies. |
| Tracking | Install [local-tracking-requirements.txt](local-tracking-requirements.txt) in a separate environment for the DVC and MLflow lab. |

The initial installation needs internet access to obtain packages. The lesson and project replay uses local fixtures and a loopback HTTP server. The optional Bank Marketing source acquisition is a separate network exercise. [Windows and Linux setup evidence](setup-release-review.md)

### Windows PowerShell

```powershell
py -3.12 -m venv ../ml-core
py -3.12 -m venv ../ml-advanced
py -3.12 -m venv ../ml-tracking
../ml-tracking/Scripts/python.exe -m pip install -r docs/local-tracking-requirements.txt
../ml-core/Scripts/python.exe -m pip install -r requirements-review.txt -r 01-prerequisites-programming-and-tooling/requirements.txt -r 06-exploratory-data-analysis-eda/requirements.txt
../ml-core/Scripts/python.exe -m pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu
../ml-advanced/Scripts/python.exe -m pip install -r docs/advanced-application-requirements.txt
../ml-core/Scripts/python.exe tools/verify_course.py --advanced-python ../ml-advanced/Scripts/python.exe --tracking-python ../ml-tracking/Scripts/python.exe --report ../my-course-verification.json
```

### Linux shell

```bash
python3.12 -m venv ../ml-core
python3.12 -m venv ../ml-advanced
python3.12 -m venv ../ml-tracking
../ml-tracking/bin/python -m pip install -r docs/local-tracking-requirements.txt
../ml-core/bin/python -m pip install -r requirements-review.txt -r 01-prerequisites-programming-and-tooling/requirements.txt -r 06-exploratory-data-analysis-eda/requirements.txt
../ml-core/bin/python -m pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu
../ml-advanced/bin/python -m pip install -r docs/advanced-application-requirements.txt
../ml-core/bin/python tools/verify_course.py --advanced-python ../ml-advanced/bin/python --tracking-python ../ml-tracking/bin/python --report ../my-course-verification.json
```

On a Linux CPU or VM that lacks the instructions required by the standard Polars wheel, install the tested compatibility build in the core environment with `../ml-core/bin/python -m pip install "polars[rtcompat]==1.36.1"`. The [platform audit](setup-release-review.md) records the native import failure and recovery.

## Read the results

The verifier makes a temporary copy before running projects that write evidence. It checks distributed file hashes, Markdown file and fragment links, learning prerequisites, 538 instructional examples, the 47 existing chapter and project checks, and the newer review exercises. A mismatch stops the run and identifies the failing command. [Exact verification plan](../tools/verification-plan.json)

> [!TIP]
> To investigate one chapter quickly, run `python tools/check_lessons.py --chapter 7` with the core interpreter. For a structural check alone, run `python tools/check_structure.py`. The separate command `python tools/check.py --release` also tests the recorded editorial acceptance decision.

[Chapter directory](chapters.md) · [Release decision and limitations](continuation-review.md)


## Connection to the shared call project

Run the shared experiments and the FastAPI checks separately. A verified artifact, a successful HTTP response and a successful browser interaction support different claims.

From the course folder, run `python projects/pre-call/course_cases.py reload`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
