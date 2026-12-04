# From one call record to a browser estimate

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Run and reproduce</strong></p>

Imagine preparing to send an email. You know how many earlier contacts the customer had, if anyone recorded them. You know the channel you plan to use. Only later will you know whether the customer subscribed. This local learning project estimates the chance of subscription within seven days using those two facts.

> [!TIP]
> 🧪 Run one worked prediction first, then use the experiment index to explore one question at a time.

## Run the project

Open a terminal in the folder containing the course README. Use Python 3.12. The commands below use the Python interpreter in a new project environment directly, so they also work when PowerShell script activation is disabled.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r projects/pre-call/requirements-lesson.txt
.\.venv\Scripts\python projects/pre-call/contract.py
.\.venv\Scripts\python projects/pre-call/orientation.py
.\.venv\Scripts\python projects/pre-call/evaluate.py
.\.venv\Scripts\python projects/pre-call/lesson_figures.py
.\.venv\Scripts\python -m uvicorn browser_app:app --app-dir projects/pre-call --host 127.0.0.1 --port 8765
```

On macOS or Linux create the environment with `python3.12 -m venv .venv` and use `.venv/bin/python` in the remaining commands. Open `http://127.0.0.1:8765/` while the last command is running. Stop it with Ctrl+C. You can try the app first using the supplied frozen model. The fitting command lets you reproduce and check how that model was obtained. Training and cleaning write their reports under this project.

The lesson was exercised with Python 3.12.10, scikit-learn 1.6.1, FastAPI 0.115.8, Matplotlib 3.10.0 and Seaborn 0.13.2 on Windows. The requirements file pins the numerical libraries and application dependencies used here. Installation needs access to a package source. [Full environment list](requirements-lesson.txt)

## Where the records came from

Every record is synthetic. The generator creates four successive groups of 48 fictional customers, each with two opportunities seven days apart. Customer index determines channel and the initial contact count. Every thirteenth index leaves that count blank. For each opportunity the generator combines the customer, opportunity and group indices, takes the remainder after division by 17, and marks a subscription when the remainder is below 5. This artificial rule makes the lesson reproducible. It provides no evidence about actual subscribers. The generator appends two exact replays and two malformed records to test cleaning. [Generator and cleaning rules](contract.py) · [Raw CSV](data/raw.csv)

| Named field | Meaning | Role |
|---|---|---|
| `prior_contacts` | Whole number of earlier contacts, possibly missing | First model input |
| `channel` | Planned channel, normally phone or email | Second model input |
| `subscribed_within_7d` | 1 if the customer subscribed within seven days, otherwise 0 | Target, observed later |
| `call_id`, `customer_id` | Identifiers for the event and person | Trace records and keep customer groups separate |
| `prediction_time_utc`, `label_available_at_utc` | Prediction and outcome-availability times in UTC | Check that decisions use only information already available |
| `call_duration_seconds` | Eventual contact duration, in seconds | Deliberate example of a future fact that must be excluded |

The generator creates the outcome before writing the duration. A successful call gets 120 seconds and an unsuccessful one gets 20. A learner could use duration to recover every answer in this file. A caller standing at the beginning of a new contact cannot know that future duration. This is **data leakage**, using information that the prediction would need to make do without.

## Training and evaluation

**Training** chooses model parameters from examples with known outcomes. A **pipeline** is an ordered set of operations applied to each example. This pipeline learns a replacement for missing counts, expresses the counts on a common scale, and gives each training channel its own yes/no indicator. The saved order is scaled count, email indicator, phone indicator. A logistic regression combines these numbers into a score. We chose it because the target has two outcomes, it is compact, and every fitted operation can be checked against the saved calculation. [Complete training program](evaluate.py)

| Earlier → later | Calls | What this group teaches or checks |
|---|---:|---|
| Training | 96 | Learn all input transformations and classifier parameters. The middle observed count is 3. |
| Calibration | 96 | Learn how to convert scores into estimated probabilities. |
| Policy selection | 96 | Choose the threshold for recommending contact under declared fictional rewards and costs. |
| Final evaluation | 96 | Measure the frozen procedure on later customers. |

Each customer belongs to exactly one group. Earlier groups' answers have arrived by the time the next group begins. Training-only fitting protects the evaluation from choices made using future inputs. The released model uses one fixed four-cohort split. The additional nine-candidate experiment uses cross-validation only inside the earliest cohort. Each fold fits its own preprocessing before predicting for the customers it held out. [scikit-learn guidance on data leakage](https://scikit-learn.org/stable/common_pitfalls.html)

A **baseline** is a simple rule you can compare a trained model against. Here it predicts the training subscription fraction, 28 divided by 96, for everyone. We evaluate probability error by subtracting each actual outcome from its predicted probability, squaring the difference, and averaging over calls. This is the **Brier score**. As a manual example, predicting 0.3 for a yes gives (0.3 − 1)² = 0.49. Predicting 0.3 for a no gives (0.3 − 0)² = 0.09. On those two illustrative calls the mean is (0.49 + 0.09) / 2 = 0.29. The score has no physical unit. Smaller values mean less squared error.

| Executed result on the final 96 fictional calls | Learned model | Baseline |
|---|---:|---:|
| Mean squared probability error | 0.21516 | 0.21094 |
| Opportunities that the frozen policy marked for contact | 96 | 96 |
| Total utility under the fictional rewards (points) | 11 | 11 |

Of those 96 calls, 29 led to a subscription. Both policies recommended contacting everyone. Under the exercise's rewards that gives 29 × 5 − 67 × 2 = 11 points. The baseline had smaller probability error. A working interface and a reproducible fit are compatible with a disappointing model comparison. [Measured results and full policy](evidence/model-report.json)

The fixed generator uses no randomness. The uncertainty calculation in the evaluation program resamples customer groups with seed 3921. Numerical solvers can produce tiny machine-dependent differences. The project checks the fresh fit against a trusted numerical artifact, validates category order and decisions, and compares predicted probabilities within a declared tolerance. The provided JSON contains the learned replacement, scale, category order, coefficients, calibration and threshold together. A digest check stops startup if the model bytes differ from the approved fixture. [Saved parameters](evidence/approved-model.json) · [Refit and persistence checks](portable_approval.py)

## One request from start to finish

![The browser sends two features to the backend. Validation, fixed preprocessing and scoring precede the response and percentage display.](../../assets/figures/pre-call/request-flow.png)

The **client** is the form in your browser. The **backend** is the local Python program that receives its messages. Their **API contract** specifies the fields they exchange. The diagram shows the order for one successful request. Training happened before any of these six boxes. [Complete form and JavaScript](index.html) · [FastAPI backend](browser_app.py) · [Scoring and validation](service.py)

1. Leave prior contacts empty and choose phone. Empty means the count is unknown.
2. The browser sends the following JSON object to `POST /predict`. JSON names each field and uses `null` for a missing value.

```json
{"schema":"pre-call-v1","prior_contacts":null,"channel":"phone"}
```

3. The backend checks the schema name, the exact set of fields, and their types and ranges. A count must be an integer from 0 to 1,000,000 or null. A channel must be nonempty text of at most 80 characters.
4. The saved replacement turns null into 3. The channel indicators in fitted order are 0 for email and 1 for phone. A previously unseen name gives zeros for both and sets a warning flag.
5. The backend computes a probability with the saved model and applies the saved action threshold, 0.1. Here the probability exceeds the threshold, so the action is contact. The response below was observed in the API check.

```json
{"probability_subscribed":0.29489906679966865,"contact":true,"version":"pre-call-model-1","unknown_channel":false}
```

6. The browser multiplies the probability by 100, rounds to one decimal place and displays **29.5% estimated chance. Demo action: contact. Model: pre-call-model-1.**

| Constructed probe | What happens |
|---|---|
| 3 and phone | Same unrounded response as blank and phone. This checks the fitted replacement. |
| 0 and phone | The probability is about 0.348396. Zero is a known value. |
| 1 and email | The browser shows 33.0%. The two real rows used in the lesson had these same inputs. |
| 3 and post | The browser warns that the channel was absent from training. |
| −3 and phone | The browser blocks submission. A direct API call returns HTTP 400 with a count error. |
| Missing server or network interruption | The browser clears the old estimate and reports that the estimate is unavailable. |

In a second PowerShell terminal you can test the running backend directly.

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:8765/predict -Method Post -ContentType application/json -Body '{"schema":"pre-call-v1","prior_contacts":1,"channel":"email"}'
```

The service is a local learning demo. Its fictional population, unvalidated business costs and lack of authentication or operational monitoring limit how the results can be used. The pinned artifact and error checks make the exercise reproducible. They do not establish suitability for decisions about actual customers.

## Reproduce the checks

The shared calculations can be run separately once the environment is ready. Each program prints unit IDs beside its results.

| Chapter | Command from the course root | Calculation to check |
|---|---|---|
| 00 · Orientation | `python projects/pre-call/orientation.py` | Read a blank contact count, trace the request and compare the saved responses. |
| 01 · Programming | `python projects/pre-call/programming.py` | Follow four named calls through table selection, arrays, SQL and a JSON round trip. |
| 33 · Mathematics bridge | `python projects/pre-call/math_bridge.py` | Calculate observed shares, read a probability graph, compare dates and check a counterexample. |
| 02 · Mathematical foundations | `python projects/pre-call/foundations.py` | Reproduce an actual score, check a learning step and measure uncertainty in the four-call table. |

The optional programming miniatures also explore Polars, file formats and profiling. Their additional packages are listed in the [Chapter 01 environment](../../01-prerequisites-programming-and-tooling/requirements.txt).

The matrix examples use NumPy's least-squares and singular-value routines. The uncertainty calculation uses a base-two logarithm for results in bits. [NumPy least squares](https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html) · [NumPy singular value decomposition](https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html) · [Entropy definition and logarithm base](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html)

From the same environment, run the focused API checks with `python projects/pre-call/check_browser_app.py`. The fitted-model check is `python projects/pre-call/evaluate.py`. The second backend supplied with the original project shares the same scorer and has its own real HTTP checks in `python projects/pre-call/check_service.py`. The plots can be rebuilt with `python projects/pre-call/lesson_figures.py`. [API test method](https://fastapi.tiangolo.com/tutorial/testing/) · [Plotting code](lesson_figures.py)

Verification for this lesson included a fresh synthetic-data and training run, scoring parity, HTTP requests, inspection of the five rendered figures, and headless Edge interaction with the actual form. Edge displayed estimates for ordinary, missing and unfamiliar inputs, blocked a negative count and displayed an error after a simulated connection failure. The browser exercise used Windows. The figures, training results and browser observations all describe synthetic teaching cases.

## Compare fitted rulers on the same calls

Run `python projects/pre-call/scaling_lab.py --plot` at the course root. The lab fits each candidate on the first 96 calls and measures its uncalibrated probability error on the next 96. Each model sees the same earlier-contact counts, channel names and outcomes. Five constructed probes reveal what happens at and beyond the training maximum.

![Three fitted rulers for earlier contact counts, with a labeled training maximum of five.](../../assets/figures/pre-call/count-transformations.png)

For a count of six, the min–max coordinate is **1.2**, the uniform quantile coordinate is **1.0**, and the standard score is approximately **2.041**. The pre-call app uses its saved standardization. The candidate comparison is an offline experiment. [Runnable Python and figure source](scaling_lab.py) · [Executed values for every probe](evidence/scaling-lab.json) · [Worked min–max lesson](../../08-feature-engineering-and-feature-selection/02-scaling-and-transformation/01-test-min-max-scaling-beyond-its-fitted-endpoints.md)

## Experiments across the course

The supplied 20-page min–max scaling lesson guided the organization here: an intuition-building example, a hand calculation on named rows, a reproducible program and the path from a request to a display. The call data, measured outputs and technical references come from this project and the sources identified below.

Use the chapter miniature to learn the method on a small input you can inspect. Use the call experiment to decide what that method can establish for a real request to this fictional service. The full set runs locally with the dependencies in the setup above. From the course folder, run `python projects/pre-call/course_cases.py --list` to see the case names or `python projects/pre-call/course_cases.py all` for their measured results. [Complete experiment code](course_cases.py) · [Executed outputs for all 25 cases](evidence/lesson-experiments.json)

| To investigate | Run the named case | What to look for |
|---|---|---|
| Source accounting | `intake` | Two replays and two rejected rows explain the difference between 388 records and 384 events. |
| Events and people | `identity`, `retrieval` | One customer has two events. An exact event lookup can tell their records apart. |
| Rates and denominators | `frequency`, `conditional`, `groups` | The same 15 subscribed emails can appear in the numerator of two different proportions. |
| What the app may know | `timing`, `timeline`, `metadata` | An outcome date, a call date and a label release date have different meanings. There is no transcript or exact subscription time in this file. |
| How a raw value becomes a numerical input | `missing`, `scale`, `category`, `representation` | Compare an unknown count, a zero count and a previously unseen channel. |
| Which evidence can train the model | `split`, `labels`, `support` | Follow the customer boundary, deliberately hidden labels and gaps in the observed combinations. |
| How reliable a proportion is | `uncertainty` | Resample 48 customers with both events per customer. Seed 42 fixes the 1,000 draws for this exercise. |
| How to judge estimates and decisions | `loss`, `probability`, `compare`, `policy` | Work out a single squared error, then compare the average errors and contact decisions on later calls. |
| Choosing between fitted rules | `candidates` | Nine classifiers each receive the same three folds of training customers. Randomized estimators use seed 42. Every fold fits its own transformations. |
| Reusing a model safely | `schema`, `reload`, `batch` | Reject invalid fields, verify an approved artifact and compare ordered single-call and chunked predictions. |

![Number of training calls for each channel and prior-contact count. Every cell is numbered, including empty combinations.](../../assets/figures/pre-call/observed-inputs.png)

The 96 training calls include **14** emails after one earlier contact and **zero** phone calls with that same count. A valid API request for the missing combination can still receive a score. These data offer no direct comparison of outcomes between the two channels at that count.

![Nine candidate classifiers ranked by mean squared probability error on held-out training customers.](../../assets/figures/pre-call/candidate-errors.png)

The forest averaged **0.207995** squared probability error and logistic regression averaged **0.210364** in this within-training comparison. Each of the 96 predictions came from a model fitted without that customer's calls. The diamond marks logistic regression; every candidate also has a text label. The deployed model's **0.215159** was measured in a different experiment on a later cohort, after calibration. Comparing a number across these two experiments would mix populations and fitted procedures. Rebuild both charts with `python projects/pre-call/course_case_figures.py`. [Chart code](course_case_figures.py) · [Group-based cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) · [Avoiding leakage in preprocessing](https://scikit-learn.org/stable/common_pitfalls.html)

### What was verified

On Windows with Python 3.12.10, the worked-code checker executed **538** nonchapter Python examples. **537** matched their printed output. The debugging lesson reproduced its intended exception and its recovery script printed the expected answer. Chapter 18 used PyTorch 2.6.0+cpu. The shared project was refitted and all **25** experiment results reproduced in the pinned project environment. Some specialized miniature programs use the additional dependencies documented by their chapter.

The FastAPI checks exercised field validation, missing counts, unseen categories and probability parity. The loopback HTTP suite checked 18 parity inputs, 40 concurrent requests, malformed requests and artifact rejection. In headless Microsoft Edge the HTML form displayed 33.0% for one prior contact by email, 29.5% for both blank and three by phone, and 34.8% for zero by phone. The unseen `post` probe showed its warning. The negative-count probe was blocked, and an interrupted request displayed an error.

The two experiment charts were rendered and visually inspected. The route and coverage checks reached all 579 curriculum units, including units embedded in a parent’s file. The link checker found no broken local destinations across 1,863 Markdown pages after the reference-structure revision. The chapter file tables link the curriculum to its companion programs, figures, data and answers. The historical assessment check covers all 538 original practical prompts. The course’s separate editorial release review is still pending. These results establish execution and structural coverage; learner outcomes, real subscriber behavior and production readiness require separate evidence. [Numbered coverage table](../../docs/seven-step-coverage.md)
