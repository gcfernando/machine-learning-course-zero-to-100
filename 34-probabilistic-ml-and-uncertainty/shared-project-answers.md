# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-34"></a>

## 34 · Probabilistic ML and Uncertainty

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which uncertainties do a displayed probability and a training-rate interval describe? | A caller sees one percentage. Sampling uncertainty in a group rate and uncertainty about an individual's outcome require different explanations. |
| Practice | A browser returns 0.33 for one call. Is 0.33 itself an interval describing uncertainty about model performance? | It is a point estimate of the event probability. An interval needs a specified quantity, construction method and assumptions. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

[Return to the lesson](README.md#probabilistic-ml-and-uncertainty)

<a id="answer-34-1"></a>

## 34.1 · Uncertainty and Decisions

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can the same probability support different actions? | One calibrated probability can guide different actions under different costs. Specify the decision before judging the estimate. |
| Practice | An illustrative contact decision costs 1 unit and skipping a subscriber costs 4. At probability 0.2, compare expected costs under those assumptions. | Contact costs 1. Skipping costs 0.2 × 4 = 0.8 in expectation, so skipping has lower expected cost in this miniature. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-uncertainty-and-decisions/solutions/34-1.md).

[Return to the lesson](01-uncertainty-and-decisions/README.md#uncertainty-and-decisions)

<a id="answer-34-1-1"></a>

## 34.1.1 · Distinguish Probability, Intervals and Abstention

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does the training-rate interval tell you which class to return for one new call? | The resampled interval describes variation in a training rate. It does not list possible labels for one new call or decide when to abstain. |
| Practice | A system returns an estimated chance, a range for a fitted parameter, and a “review” action. Which is abstention? | “Review” is a decision to defer automation. The probability and the parameter interval describe different quantities and do not by themselves define abstention. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-uncertainty-and-decisions/solutions/34-1-1.md).

[Return to the lesson](01-uncertainty-and-decisions/01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)

<a id="answer-34-2"></a>

## 34.2 · Probabilistic Regression

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What extra assumptions belong to a probabilistic numerical target? | A distribution for a continuous amount needs units and assumptions about noise. The call predictor instead estimates a binary event probability. |
| Practice | Two duration models predict the same mean. What can a predictive distribution tell a caller that the mean alone cannot? | It can describe spread, quantiles or the chance of exceeding a duration threshold, subject to the model’s assumptions and empirical calibration. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-probabilistic-regression/solutions/34-2.md).

[Return to the lesson](02-probabilistic-regression/README.md#probabilistic-regression)

<a id="answer-34-2-1"></a>

## 34.2.1 · Bayesian Linear Regression

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What distinguishes a Bayesian posterior from the customer bootstrap used here? | A Bayesian posterior changes prior beliefs using a likelihood. The customer bootstrap in this project uses resampling without specifying such a prior. |
| Practice | In a Bayesian linear duration model, why can predictions remain uncertain even if the coefficient values were known? | Observation noise still varies future outcomes. Uncertainty about coefficients is an additional source of uncertainty when they are estimated. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-probabilistic-regression/solutions/34-2-1.md).

[Return to the lesson](02-probabilistic-regression/01-bayesian-linear-regression.md#bayesian-linear-regression)

<a id="answer-34-2-2"></a>

## 34.2.2 · Gaussian Process Regression

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can contact-count scaling affect a Gaussian process? | The kernel converts distance into similarity. Changing count units without adjusting preprocessing or the kernel changes that distance, which can change how strongly neighboring observations influence a prediction. |
| Practice | What does choosing a kernel say about nearby inputs in a Gaussian-process exercise? | The kernel defines how strongly outputs at different inputs are expected to covary. Check whether that similarity assumption suits the features and units. |

**Interpretation.** A Gaussian process relies on a notion of closeness defined by its kernel. Contact scaling changes that geometry and should be fitted on training inputs.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-probabilistic-regression/solutions/34-2-2.md).

[Return to the lesson](02-probabilistic-regression/02-gaussian-process-regression.md#gaussian-process-regression)

<a id="answer-34-2-3"></a>

## 34.2.3 · Share Information Across Groups With Partial Pooling

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would partial pooling do to a small channel group's separate estimate? | Partial pooling can move small-group estimates toward a shared mean. Start by inspecting the raw channel-specific counts and denominators. |
| Practice | A tiny channel group has one positive in one call. How might partial pooling differ from reporting a standalone rate of 100%? | A hierarchical model can share information with other groups, drawing the estimate toward their common pattern. The degree of pooling depends on the fitted assumptions and evidence. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-probabilistic-regression/solutions/34-2-3.md).

[Return to the lesson](02-probabilistic-regression/03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling)

<a id="answer-34-3"></a>

## 34.3 · Probabilistic Graphical Models

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why inspect the observed pairs before factoring probabilities? | A graphical model factors joint probabilities according to conditional assumptions. Count observable combinations before assuming independence. |
| Practice | A graph connects prior contacts, planned channel and subscription. Does drawing an arrow establish a causal effect? | No. A graphical model encodes assumptions about dependence or causal structure. A causal interpretation needs justification beyond the drawing. |

**Project check.** The output includes `positive_given_email` = `0.3125`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-probabilistic-graphical-models/solutions/34-3.md).

[Return to the lesson](03-probabilistic-graphical-models/README.md#probabilistic-graphical-models)

<a id="answer-34-3-1"></a>

## 34.3.1 · Factorization and Inference

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you identify the direction of conditioning from a numerical calculation? | Read the direction of conditioning from the denominator. Email given subscription and subscription given email use the same numerator. |
| Practice | Write the joint probability of channel and outcome as a marginal and a conditional probability. | P(channel, outcome) = P(channel) × P(outcome given channel). This factorization alone does not say changing channel would cause a different outcome. |

**Project check.** The output includes `positive_given_email` = `0.3125`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-probabilistic-graphical-models/solutions/34-3-1.md).

[Return to the lesson](03-probabilistic-graphical-models/01-factorization-and-inference.md#factorization-and-inference)

<a id="answer-34-4"></a>

## 34.4 · Predictive Uncertainty Methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which quantity is uncertain in the resampling experiment? | A method that quantifies uncertainty needs its target stated explicitly. A group-rate interval is different from a predictive set. |
| Practice | Three models agree on a request unlike every training example. Does agreement establish low real-world error? | No. They may share the same missing information or extrapolation assumptions. Evaluate uncertainty under the conditions where it will be used. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-predictive-uncertainty-methods/solutions/34-4.md).

[Return to the lesson](04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods)

<a id="answer-34-4-1"></a>

## 34.4.1 · Split Conformal Prediction

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What assumption needs scrutiny before using split conformal coverage on future calls? | Split conformal prediction needs a held-out calibration set and an exchangeability assumption. Customer and time dependencies require scrutiny here. |
| Practice | Where should the residuals used for split-conformal calibration come from? | Use a calibration sample separate from fitting. The coverage interpretation depends on the required relationship, typically exchangeability, between calibration and future examples. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-predictive-uncertainty-methods/solutions/34-4-1.md).

[Return to the lesson](04-predictive-uncertainty-methods/01-split-conformal-prediction.md#split-conformal-prediction)

<a id="answer-34-4-2"></a>

## 34.4.2 · Model-Based Approaches

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does disagreement among nine fitted models automatically define a predictive interval? | Differences between fitted models can reveal sensitivity. The spread between nine candidate errors is not automatically a calibrated prediction interval. |
| Practice | A model-based interval assumes constant noise across contact counts. What diagnostic could reveal a problem? | Compare residual spread and empirical coverage across count ranges on held-out data. Systematically wider errors in one range challenge the assumption. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-predictive-uncertainty-methods/solutions/34-4-2.md).

[Return to the lesson](04-predictive-uncertainty-methods/02-model-based-approaches.md#model-based-approaches)

<a id="answer-34-4-3"></a>

## 34.4.3 · Return a Set of Plausible Classes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What contract would the browser need for a set of plausible subscription labels? | A prediction set for a call could contain both binary labels. Serving such a set would require defining coverage and expanding the response schema. |
| Practice | A binary prediction set contains both subscription outcomes. How should the client interpret it? | Both labels remain plausible under the set procedure. Report set size and coverage. Returning both labels provides little discrimination for that request. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-predictive-uncertainty-methods/solutions/34-4-3.md).

[Return to the lesson](04-predictive-uncertainty-methods/03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)
