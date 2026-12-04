# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-4"></a>

## 4 · Machine learning fundamentals

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does fitting coefficients guarantee a better probability estimate? | The final Brier score is higher for the fitted model than for the constant baseline. Smaller is better, so this trial supplies no such guarantee. |
| Practice | How would you tell whether learning from the calls helps more than returning the training subscription rate every time? | Freeze the training-only constant and candidate, predict on the same later calls, then compare the same probability-error metric. Only the candidate uses individual inputs. |

**Interpretation.** A learned rule needs a repeatable comparison against a simple alternative on later customers.

[Return to the lesson](README.md#machine-learning-fundamentals)

<a id="answer-4-1"></a>

## 4.1 · Decide whether examples should choose the rule

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What evidence would support keeping the constant predictor in this exercise? | Its held-out error is lower, and both frozen policies take the same actions. Replacing it would need another stated benefit. |
| Practice | Which part of the call app can you specify without learning: rejecting a count of −1 or estimating subscription from an accepted count? | Rejecting a negative count follows the field definition. The relationship between an accepted count and a later outcome must be estimated from examples. |

**Interpretation.** Choose learning when examples can improve a rule and outcomes will arrive for checking. A measured baseline is a valid result.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-what-is-machine-learning/solutions/4-1.md).

[Return to the lesson](01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)

<a id="answer-4-2"></a>

## 4.2 · Match the learning setting to the available feedback

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which feedback does this file provide for supervised learning? | It records a seven-day yes/no answer per historical opportunity. It does not record rewards for actions the app chose. |
| Practice | If the subscription column disappeared, which task could still use the same inputs: predicting a labeled outcome or grouping similar opportunities? | Grouping similar opportunities can use the inputs alone. Evaluating a subscription predictor requires independently observed subscription outcomes. |

**Interpretation.** Distinguish learning from recorded answers, learning patterns without answers and learning from action feedback.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-learning-paradigms/solutions/4-2.md).

[Return to the lesson](02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)

<a id="answer-4-3"></a>

## 4.3 · Choose what form the prediction must take

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would disappear if the form displayed only “contact”? | The user would lose the estimated chance. Different probabilities can cross the same threshold. |
| Practice | The browser must display a chance and a contact recommendation. What two different outputs does that require? | First estimate a probability between zero and one. Then compare it with a policy cutoff to produce a yes-or-no action. |

**Interpretation.** Match the output type to the user’s question. A probability gives a graded estimate and a threshold supplies an action.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-supervised-task-types/solutions/4-3.md).

[Return to the lesson](03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)

<a id="answer-4-4"></a>

## 4.4 · Separate choosing a model from checking it

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which group may choose the action cutoff? | The third group. The fourth remains separate until the model and cutoff are fixed. |
| Practice | Two candidates have already been compared on a validation cohort. Which observations should supply the final performance figure? | Freeze the selected candidate, then evaluate it on a separate untouched cohort. Reusing the selection cohort rewards a choice made with its answers. |

**Interpretation.** Assign different jobs to training, calibration, policy selection and final checking before comparing candidates.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-core-concepts/solutions/4-4.md).

[Return to the lesson](04-core-concepts/README.md#separate-choosing-a-model-from-checking-it)

<a id="answer-4-4-1"></a>

## 4.4.1 · Name inputs, labels and the candidate family

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Is call duration a permissible feature just because it has a numeric type? | It becomes known too late. Keep count and channel as inputs and the seven-day subscription as the later target. |
| Practice | Assign three roles to prior_contacts, subscribed_within_7d and a logistic classifier. | The count is an input feature available before contact. The flag is the later label. Logistic classifiers form the candidate family whose coefficients can be fitted. |

**Interpretation.** Write down a feature, target and candidate family before choosing a library.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-core-concepts/solutions/4-4-1.md).

[Return to the lesson](04-core-concepts/01-formal-setup.md#name-inputs-labels-and-the-candidate-family)

<a id="answer-4-4-2"></a>

## 4.4.2 · Compare training success with new cases

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How many out-of-fold predictions does each candidate make here? | Ninety-six, one per earliest-cohort call. Each prediction comes from a fit excluding that customer. |
| Practice | A rule memorizes call IDs and predicts every training outcome. How would you test its value for new customers? | Evaluate using later, disjoint customers whose IDs were unavailable in fitting. Perfect recall of historical events gives no estimate of that performance. |

**Interpretation.** Measure generalization with predictions on people absent from the fitting fold. A training accuracy alone cannot do this.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-core-concepts/solutions/4-4-2.md).

[Return to the lesson](04-core-concepts/02-generalization.md#compare-training-success-with-new-cases)

<a id="answer-4-4-3"></a>

## 4.4.3 · State the assumptions behind a successful learner

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which one-contact input has no exact phone example in training? | One prior contact with phone. The model can produce a number there, but that combination lacks direct training support. |
| Practice | A model fitted on email and phone now sees a new channel. Which training assumption is in doubt? | The training examples may no longer cover the deployment inputs. Check the unknown-channel signal and collect outcomes for that channel before claiming comparable accuracy. |

**Interpretation.** Describe how the future input mix could differ from the examples that taught the rule.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-core-concepts/solutions/4-4-3.md).

[Return to the lesson](04-core-concepts/03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)

<a id="answer-4-4-4"></a>

## 4.4.4 · Compare fixed parameters with stored examples

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does a neighbor model care about a change of count scale? | Neighbor selection uses distance. Fit its numerical scale on training rows and reuse it when comparing a request with stored examples. |
| Practice | If training examples were withheld after fitting, which could still score a new call: a saved coefficient model or nearest-neighbor lookup with no stored examples? | The coefficient model needs its saved preprocessing and parameters. Nearest-neighbor prediction also needs its retained reference examples or equivalent searchable representation. |

**Interpretation.** Compare a stored-neighbor rule with a compact fitted equation on the same customer folds.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-core-concepts/solutions/4-4-4.md).

[Return to the lesson](04-core-concepts/04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)

<a id="answer-4-4-5"></a>

## 4.4.5 · Choose an action using expected loss

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | With 29 true contacts and 67 false contacts, how many utility points did the frozen policy earn? | Using this exercise’s rewards gives 29 × 5 − 67 × 2 = 11 points. The result depends on the specified costs. |
| Practice | In a constructed decision, contacting costs one unit and missing a subscription costs five. At probability 0.3, which action has lower expected cost if contacting avoids that loss? | Contacting costs 1. Skipping has expected cost 0.3 × 5 = 1.5. Under those stated assumptions contacting has the lower expected cost. |

**Interpretation.** Translate probabilities into actions with declared consequences for true and false decisions.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-core-concepts/solutions/4-4-5.md).

[Return to the lesson](04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss)

<a id="answer-4-5"></a>

## 4.5 · Put the evaluation boundary into the workflow

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which tempting shortcut would make the model impossible to use before a call? | Using eventual duration. The browser cannot supply it truthfully before the call starts. |
| Practice | An analyst looks at the final cohort to decide which input to drop. Which workflow boundary did they cross? | Feature choice is a development decision. The final cohort has influenced that choice and can no longer provide a fresh independent check of it. |

**Interpretation.** Write a timeline that allows only observations available at the moment of prediction.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-lifecycle/solutions/4-5.md).

[Return to the lesson](05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow)

<a id="answer-4-5-1"></a>

## 4.5.1 · Write a decision brief before fitting

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What time window must the result label on the form mention? | Seven days after the opportunity. The separate ten-day label delay determines when an evaluator can check the outcome. |
| Practice | Write the decision, decision time and target for one row of the shared project. | Decide whether to recommend contact before the opportunity starts. The target records whether that opportunity is followed by subscription within seven days. |

**Interpretation.** Use a decision brief to fix the prediction time, beneficiary, action and target window before data extraction.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-lifecycle/solutions/4-5-1.md).

[Return to the lesson](05-lifecycle/01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting)
