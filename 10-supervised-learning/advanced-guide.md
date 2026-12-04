# Compare related methods with the declared split

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** What outcome do you want to predict, and in what units will you measure the error? Use [the data in lesson 10](README.md#lesson-10-step-4) and [its worked reasoning](README.md#lesson-10-step-5) to make a prediction. After the lab, [trace the application response](README.md#lesson-10-step-7) and [try the lesson exercise](README.md#lesson-10-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Run the [supporting program](advanced_checks.py) from the course root using `python 10-supervised-learning/advanced_checks.py`. It keeps all candidate fits and searches inside the eight training rows and prints errors on the four shared development inputs. The [observed report](advanced-run.json) supplies outputs and a source fingerprint.

## Stable least squares and an iterative calculation

The design matrix has an intercept column of ones and an input column. A stable least-squares solver yields coefficients [3,2]. The manual gradient is two divided by row count times design-transpose times residual. Ten thousand steps with rate 0.01 reach the same coefficients within 1e-5. The script adds a separate small noise fixture before fitting statistical coefficient intervals. Those intervals assume the specified linear error model and a suitable sampling procedure. They describe parameters under that model, not an individual prediction interval.

## Shrinkage chosen inside training

Ridge, Lasso and Elastic Net each search alpha in [0.01,0.1,1] under four-fold training cross-validation. Their pipelines refit scaling on each fitting fold. The selected alpha is printed before the resulting development error. This example's simple linear relationship favors weak penalties. It cannot establish a universal alpha or prove that every variable belongs in a real project.

## Robust loss and response distributions

A separate training copy replaces the last response by eighty. OLS then has development MAE about 11.812 while Huber, RANSAC and a median quantile fit have errors near zero against the clean synthetic relation. The construction deliberately illustrates sensitivity. Whether the eighty is an error or a genuine event depends on a source investigation.

Poisson, Gamma and Tweedie models fit the same positive responses under different variance and link assumptions. The negative-binomial GLM fixes alpha at one before fitting. Inspect dispersion and residuals using appropriate data before using those assumptions. Two response columns with a fixed offset ten demonstrate multi-output regression. A separately fitted linear model predicts eight and eighteen at input 2.5. This shape alone does not model dependence between targets.

## Currency remains the evaluation unit

The price fixture follows expm1 of a linear score. The original-price line has development MAE about 1.2305 SEK, while the correctly paired log1p/expm1 model reproduces this constructed relation. Report error after inverse transformation when users need currency. Fitting a log objective changes what errors receive emphasis. Back-transforming a predicted log mean can require a bias model when it is interpreted as an original-scale conditional mean.

## Classification interfaces and structure

The logistic, perceptron, linear-margin and discriminant models print their predictions on the same permitted four inputs. A majority-class baseline achieves accuracy 0.5 there; the listed fitted models match all four synthetic labels. A margin score and a class label have different meanings from a calibrated probability. Test class order whenever interpreting probability columns.

The word-count examples fit a vocabulary only on training documents. Multinomial, Bernoulli and Complement Naive Bayes predict the two fresh color-word examples. Correlated word evidence can produce overconfident probabilities even when labels are correct. Positive counts and binary presence carry different data contracts.

Tree examples compare squared-error and absolute-error splitting with depth two. The SVR example uses a scaled numerical input, fixed C and an epsilon tube. Exact output is in the recorded report. Advanced search acceleration and hierarchical/task-sharing models are developed in later chapters.

## Try a transfer

Change the training relation to three times input plus two in a copy of the complete script. Change its declared development answers to that same relation before fitting. Predict the least-squares coefficients and both baseline errors before running. Explain why changing outcomes after comparing candidate errors would compromise the experiment.

<details><summary><strong>Worked answer</strong></summary>

The intercept and slope become [2,3]. The training mean is 12.5. Development responses at 0.5, 2.5, 4.5 and 6.5 are 3.5, 9.5, 15.5 and 21.5. The absolute baseline errors are 9,3,3,9, so MAE is 6 response units. The label fixture remains its separately declared classification task. Update every dependent figure and assertion when revising a response-generating rule.
</details>

For a fresh retry, use one times input plus four. The coefficients are [4,1], the training mean is 7.5 and development baseline MAE is 2. Verify those values before examining a new candidate.

[Chapter](README.md)


## Connection to the shared call project

The regression miniatures explain how method choices affect numerical responses. For the main binary call task, compare classifiers on identical held-out customers and report a probability error.

From the course folder, run `python projects/pre-call/course_cases.py candidates`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
