# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-16"></a>

## 16 · Interpretability and explainable AI

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which output would you name before explaining the 33% display? | A caller asks why the browser shows a percentage. Start by naming the output, the saved model and the reference request. |
| Practice | The model assigns a lower probability after increasing prior_contacts. Does this explain what would happen if someone actually contacted the customer more often? | It describes the frozen model’s response to a changed input. Inferring a real intervention effect needs evidence about assignment, outcomes and confounding. |

**Project check.** The output includes `p` = `0.330067`.

[Return to the lesson](README.md#interpretability-and-explainable-ai)

<a id="answer-16-1"></a>

## 16.1 · State what an explanation is allowed to explain

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How do a probability explanation and an action explanation differ? | Explaining the probability and explaining the cutoff decision are different jobs. Identify which result the user asked about. |
| Practice | A learner asks why the browser says contact. Which two components should an explanation name? | Explain the estimated probability for the submitted inputs and the policy cutoff that converted that probability into an action. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-foundations/solutions/16-1.md).

[Return to the lesson](01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)

<a id="answer-16-2"></a>

## 16.2 · Read coefficients on the scale they were fitted

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | In what units does the numeric coefficient operate? | The coefficient multiplies a count measured in training standard deviations. One additional raw contact increases that feature by 1/1.653595, about 0.605 standardized units. Relate that change to the model’s score before interpreting probability. |
| Practice | What does a unit change in the standardized-count feature mean in raw contact units? | It is a change of one fitted scale, about 1.654 contacts. Relate the coefficient to its model score before also accounting for calibration and display units. |

**Interpretation.** The numeric coefficient multiplies a standardized count. Convert a one-contact change into training-scale units before interpreting its size.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-interpretable-models/solutions/16-2.md).

[Return to the lesson](02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)

<a id="answer-16-3"></a>

## 16.3 · Ask what a global perturbation changes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What problem can shuffling channel create in the observed training table? | Shuffling channel or contact count can create combinations absent from training. Inspect observed pairs before interpreting global importance. |
| Practice | Why might shuffling channel values across the whole validation cohort create unrealistic examples? | It breaks associations between count, channel and other context. Check whether the shuffled combinations have support before interpreting the global error change. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-global-methods/solutions/16-3.md).

[Return to the lesson](03-global-methods/README.md#ask-what-a-global-perturbation-changes)

<a id="answer-16-4"></a>

## 16.4 · Compute a local attribution and its baseline

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which reference do you need to interpret a local score difference? | A local explanation needs a reference request and output scale. A difference in probability points is distinct from a change in log odds. |
| Practice | Two explanations assign different contributions to the same call because their reference inputs differ. What should be reported? | State each reference input and reference output, the model version and the output scale. Contributions describe changes relative to that reference. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-local-methods/solutions/16-4.md).

[Return to the lesson](04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)

<a id="answer-16-5"></a>

## 16.5 · Check a gradient attribution against its output difference

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why might a derivative at one count fail to predict a large finite change? | A local derivative describes an infinitesimal change. A finite probe over several contacts also depends on how the slope varies. |
| Practice | In an illustrative additive explanation the baseline output is 0.25 and the call’s output is 0.33. What should contributions sum to on this same scale? | Their sum should be 0.08. Completeness on one output scale cannot be checked by adding contributions expressed on a different scale. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-deep-learning/solutions/16-5.md).

[Return to the lesson](05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)

<a id="answer-16-6"></a>

## 16.6 · Test the limits before communicating an explanation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can identical model explanations explain two different observed outcomes? | Identical requests receive identical model explanations despite different eventual outcomes. Feature attribution cannot explain an individual's actual decision. |
| Practice | A suggested counterfactual reduces a caller’s historical contact count. Why might it be a poor action recommendation? | Past contacts cannot be undone. Distinguish correction of an erroneous record from an action the person can actually take. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-limitations-and-practice/solutions/16-6.md).

[Return to the lesson](06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation)

<a id="answer-16-6-1"></a>

## 16.6.1 · Publish a versioned stability report

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which details let someone repeat a stability report after reload? | Attach the explanation to the exact model version and reference inputs. Recheck the numbers when a model artifact changes. |
| Practice | Two explanations disagree after a model update. What should be recorded to investigate the change? | Keep both model versions, identical raw requests, preprocessing, reference settings and explanation method. Replay before attributing the difference to model behavior. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-limitations-and-practice/solutions/16-6-1.md).

[Return to the lesson](06-limitations-and-practice/01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report)
