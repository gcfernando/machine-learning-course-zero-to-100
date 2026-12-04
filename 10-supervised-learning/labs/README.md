# Check the conditional count model and its residuals

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Does the target describe a count, several outputs or uncertainty about an outcome? Use [the data in lesson 10.2.5](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-step-4) and [its worked reasoning](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-step-5) to make a prediction. After the lab, [trace the application response](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-step-7) and [try the lesson exercise](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

Complete the [count and multi-output lesson](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md) first. This lab closes the gap between a positive-count interface example and a checked distributional comparison.

One row is an independent day's count. The input x is known before that day. A seed-fixed generator supplies 100 training days and 40 separate development days from a negative-binomial distribution with shape two. Its mean is exp(0.3 + 0.8*x), giving conditional variance mean plus 0.5 times mean squared. The candidate family and alpha 0.5 are declared before fitting. Fit a training-mean baseline, Poisson GLM and fixed-alpha negative-binomial GLM using training days only. Compare the same 40 development responses. Final-test days remain outside the program.

From the course folder run the supplied command after installing the Chapter 1 requirements.

```powershell
python 10-supervised-learning/labs/count-diagnostics.py
```

The [source](count-diagnostics.py) creates the fixture, fits candidates and saves [the full numerical report](count-diagnostics.json). The observed MAEs are about 1.918 for the baseline, 2.263 for Poisson and 2.299 for the negative-binomial candidate. This realization favors the simpler baseline under the declared development MAE. Knowing the generating family does not guarantee its small-sample fitted version wins that realized metric.

![The left panel compares observed development counts with the three candidate means. The right shows observed count minus the fitted negative-binomial mean against that predicted mean.](../../assets/figures/10-supervised-learning/labs/count-diagnostics.png)

Start with the hollow observed-count marks. The three line styles identify the baseline and fitted means. The vertical axes measure events per day. The residual panel retains large positive and negative errors rather than hiding them in an average.

The fitted Poisson training Pearson dispersion is about 2.378, using 98 residual degrees of freedom after two coefficients. Values above one prompt a check of the assumed variance, mean specification, dependence and data quality. The negative-binomial alpha is fixed to the declared generator's value for this educational comparison. Estimating it from a new dataset requires its own fitting procedure.

The report also gives paired development-MAE differences against the baseline, with percentile bootstrap intervals from 1,000 resamples of the same 40 days. The calculation assumes these daily units are independent and representative. A temporal or grouped dataset needs a matching resampling unit. An interval from one small development fixture does not establish a general population winner.

**Try it.** Keep the trained candidates fixed and calculate the MAE difference between Poisson and the baseline from the report. Explain its direction and its unit before opening the answer.

<details><summary><strong>Worked answer</strong></summary>

Poisson minus baseline is approximately +0.345 events per day in mean absolute error. Positive means the Poisson candidate has larger error on these same development days. Use the exact paired report values when reproducing the difference and inspect the interval before claiming a stable advantage.
</details>

For a fresh retry, use negative-binomial minus baseline. Its difference is approximately +0.381 events per day. Changing a model in response consumes this development evidence as part of selection; preserve a separate final evaluation for the new design.

The distribution parameterization follows [NumPy 2.2 negative_binomial](https://numpy.org/doc/2.2/reference/random/generated/numpy.random.Generator.negative_binomial.html). The fixed-alpha GLM family follows [statsmodels NegativeBinomial](https://www.statsmodels.org/stable/generated/statsmodels.genmod.families.family.NegativeBinomial.html). Both sources were read for this lab; the fixture, numerical comparison and illustration are original.

[Return to Chapter 10](../README.md)

[Predict a mean, an upper quantile or a structured sequence](target-and-sequence.md).


## Connection to the shared call project

Prior contacts is a count available before prediction. The subscription outcome is binary. A method for predicting a count needs a different target and should not be evaluated as if it estimated subscription probability.

From the course folder, run `python projects/pre-call/course_cases.py support`. [Experiment code](../../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../../projects/pre-call/lesson.md)
