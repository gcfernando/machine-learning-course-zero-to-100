<!-- node-id: 18; role: chapter -->
# Deep learning

**By the end of this unit, you can explain what a neural network can and cannot learn from the available call inputs.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 18.1 | Topic | [Read a weighted input](01-neural-network-fundamentals/README.md#read-a-weighted-input) |
| 18.2 | Topic | [Read a batch and its device](02-deep-learning-frameworks/README.md#read-a-batch-and-its-device) |
| 18.3 | Topic | [Observe loss under repeated updates](03-training-deep-networks/README.md#observe-loss-under-repeated-updates) |
| 18.4 | Topic | [Slide one shared filter across a signal](04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal) |
| 18.5 | Topic | [Carry a state through ordered inputs](05-sequence-models/README.md#carry-a-state-through-ordered-inputs) |
| 18.6 | Topic | [Inspect the information lost through a bottleneck](06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck) |
| 18.7 | Topic | [Aggregate a declared neighborhood](07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood) |
| 18.8 | Topic | [Freeze a feature extractor deliberately](08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately) |
| 18.9 | Topic | [Represent a category without inventing order](09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order) |

[Companion files, figures and worked solutions](../docs/companion-files/18.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Deep learning](#lesson-18-part-1) · [2. Work it out · Explain what a neural network can and cannot learn from the available call inputs](#lesson-18-part-2) · [3. Model and app · How could you justify replacing the two-feature model with a neural network?](#lesson-18-part-3) · [Practice and answers](#lesson-18-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 1 of 24 in this chapter**
> 📍 Course step 317 of 579 · Current chapter overview 18
>
> **[Next → 18.1 Read a weighted input](01-neural-network-fundamentals/README.md#read-a-weighted-input)**
>
> [← Previous · 17.5 Plan abstention, robustness and resource evidence](../17-responsible-ai-fairness-privacy-and-security/05-safety/README.md#plan-abstention-robustness-and-resource-evidence)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 18 top -->

</details>

<a id="lesson-18-part-1"></a>

<p class="lesson-band"><strong>Chapter 18 / Steps 1–3 · Deep learning</strong></p>

<a id="lesson-18-step-1"></a>

## 1. Introduction: build intuition

Imagine replacing the compact call predictor with a system that builds its own combinations of input values. How would you tell whether those combinations help?

Could a network infer who subscribed if two records have exactly the same numerical input vector?

<a id="lesson-18-step-2"></a>

## 2. What it is and why it matters

A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

**Chapter guide and learning sequence**

> [!NOTE]
> What changes when a small network learns, and can you reproduce its saved prediction? This chapter begins with a weighted sum and a manually checked gradient. Complete Chapters 2, 9, 10 and 14 first. The core path covers neural fundamentals, framework interfaces, training, convolution and transfer. Sequence, representation, graph and tabular topics extend that foundation. Estimated study time is several sessions including fresh tasks.

## Use the recorded CPU environment

The examples ran with Python 3.12.10, PyTorch 2.6.0+cpu, NumPy 2.2.3 and Matplotlib 3.10.0 on Windows. Create a virtual environment and install PyTorch's pinned CPU build with `python -m pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu`, then install NumPy 2.2.3 and Matplotlib 3.10.0 from your normal package source. Run `python -c "import torch; print(torch.__version__)"` using that same interpreter. The demonstrations use tiny local tensors and no pretrained model downloads.

A tensor carries shape, numerical type and device. Work through every new shape before using a larger model. The first hand calculation uses x=3, weight=2 and bias=1, producing seven. Later a target five supplies a squared loss and a gradient. Interpret activations, loss, gradient and predictions by their separate meanings.

## Topic route

1. [Neural fundamentals](01-neural-network-fundamentals/README.md)
2. [Framework and batch interface](02-deep-learning-frameworks/README.md)
3. [Training and checkpointing](03-training-deep-networks/README.md)
4. [Convolution](04-convolutional-neural-networks-cnns/README.md)
5. [Sequences and attention](05-sequence-models/README.md)
6. [Representation bottlenecks](06-autoencoders-and-representation-learning/README.md)
7. [Graphs and split boundaries](07-graph-neural-networks-gnns-specialized/README.md)
8. [Transfer and freezing](08-transfer-learning-and-fine-tuning/README.md)
9. [Categorical embeddings in tables](09-deep-learning-for-tabular-data-specialized/README.md)

## Run, inspect and reload one trained model

Run `python 18-deep-learning/training_run.py` from the course root. It fixes a seed and three scalar training pairs from the rule two times input plus one. Two separate development pairs choose the best checkpoint from the fixed 120-epoch budget. The final test stays outside this procedure. The program logs finite gradient norms, training MSE and development MAE, then writes a numeric JSON state with a version and digest. A new nn.Linear instance loads the saved numbers and produces exactly matching outputs in float64 evaluation mode.

[The actual training report](evidence/training-run.json) records the source fingerprint, selected error and parity checks. Gradient recording and evaluation mode are separate settings. Disabling recording does not disable dropout. A deployment needs a trusted artifact reference established outside the loaded file.

## Chapter checkpoint

Manually compute a tiny forward pass and one gradient, compare autograd with finite differences, and verify loss shape/dtype conventions. Fit the declared tiny batch, inspect the logged path, choose a checkpoint from development evidence and prove reload parity. For a fresh retry, change only a new prediction input and compare the saved state without refitting. Explain which transformations, modes and versions the prediction requires.

[Sources](sources.md) · [Verification and scope](review.md) · [Course home](../README.md)

<a id="lesson-18-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Compare a neural candidate with a simple baseline when additional representation capacity might help.

A small neural network is one candidate for the two inputs.

Each training fold learns its own median, scaling, channel mapping and model. All nine candidates receive the same held-out customers. This checks generalization within the earliest cohort; the released classifier has a separate later evaluation.

<a id="lesson-18-part-2"></a>

<p class="lesson-band"><strong>Chapter 18 / Steps 4–5 · Work it out · Explain what a neural network can and cannot learn from the available call inputs</strong></p>

<a id="lesson-18-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Both outcomes occur for the same two email features. A candidate that memorizes people can look stronger if their calls leak across folds.

![Each point gives one candidate’s held-out probability error](../assets/figures/pre-call/candidate-errors.png)

*Each point gives one candidate’s held-out probability error.*

<a id="lesson-18-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two requests have identical counts and channels. Use this case to explain what a neural network can and cannot learn from the available call inputs.

**Worked reasoning.** A fixed network in deterministic prediction mode receives the same numbers twice. Extra layers cannot reveal information absent from those inputs.

**Work it through on paper.** A fixed network gives the same output for the same vector at inference. Additional layers cannot reconstruct a difference omitted from the inputs. The two observed outcomes still contribute separate training errors.

**Manual calculation or check.** Partition the first 48 customers into three held-out groups of 16. In each round fit on 32 customers (64 calls), score the other 32 calls, and pool the 96 held-out predictions. Smaller mean squared probability error is better.

From the course folder run `python projects/pre-call/course_cases.py candidates`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (candidates)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    trial = run(["candidates"])["candidates"]
    print(trial["customers"], trial["folds"], trial["held_out_predictions_each"])
    for name, error in sorted(trial["brier"].items(), key=lambda item: item[1]):
        print(name, error)

<a id="lesson-18-part-3"></a>

<p class="lesson-band"><strong>Chapter 18 / Steps 6–7 · Model and app · How could you justify replacing the two-feature model with a neural network?</strong></p>

<a id="lesson-18-step-6"></a>

## 6. Show how to apply the concept to a model

Each training fold learns its own median, scaling, channel mapping and model. All nine candidates receive the same held-out customers. This checks generalization within the earliest cohort; the released classifier has a separate later evaluation.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check its held-out predictions before adding its complexity to serving.

The client uses the one approved model version. Candidate predictions from the classroom comparison do not replace the live model or change the request schema.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-18-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A small neural network is one candidate for the two inputs. Check its held-out predictions before adding its complexity to serving.

**Check your understanding.** How could you justify replacing the two-feature model with a neural network?

**Try it.** Would adding hidden layers distinguish two email calls with exactly the same count and opposite labels?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-18)

**You’re ready to continue when you can explain what a neural network can and cannot learn from the available call inputs** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.1 · Neural Network Fundamentals](01-neural-network-fundamentals/README.md#read-a-weighted-input). There you will calculate a neuron’s weighted input before its activation.

<!-- learning-navigation: start 18 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 1 of 24 in this chapter**
> 📍 Course step 317 of 579 · Current chapter overview 18
>
> **[Next → 18.1 Read a weighted input](01-neural-network-fundamentals/README.md#read-a-weighted-input)**
>
> [← Previous · 17.5 Plan abstention, robustness and resource evidence](../17-responsible-ai-fairness-privacy-and-security/05-safety/README.md#plan-abstention-robustness-and-resource-evidence)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 18 bottom -->
