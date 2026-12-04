# Which quantity did the calculation estimate?

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Which measurement and sampling rule justify the calculation? Use [the data in lesson 3](../README.md#lesson-3-step-4) and [its worked reasoning](../README.md#lesson-3-step-5) to make a prediction. After the lab, [trace the application response](../README.md#lesson-3-step-7) and [try the lesson exercise](../README.md#lesson-3-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

Complete the chapter’s counting and sampling examples first. Install the course review dependencies and run `python 03-probability-and-statistics/labs/advanced.py` from the course folder. The JSON keys name the experiments. Use the same command after changing one input in a personal copy.

## Match the measurement to its distribution

A single red label has a Bernoulli outcome. Count red labels across ten independent trials with the same probability and the count follows a binomial distribution. At probability 0.25 its mean is 2.5. The first-red trial number instead has a geometric distribution, with mean four trials. A categorical draw selects one named group. Ten independent categorical draws give a multinomial count vector: probabilities 0.2, 0.3 and 0.5 yield expected counts 2, 3 and 5.

Under a constant-rate Poisson process averaging two arrivals per hour, the waiting time to the first arrival is exponential with mean half an hour. The time to the third is gamma with mean 1.5 hours. A bounded proportion can use a beta model; a position equally likely over a measured interval can use a uniform model. A normal model allows both signs and imposes symmetry. In a multivariate normal model, the off-diagonal covariance terms describe how coordinates move together. Student's t accounts for extra uncertainty from estimating scale in a normal mean problem. Chi-square arises from sums of squared independent standard normal variables.

**Try it.** At rate four arrivals per hour, how long on average to the third arrival?

<details><summary><strong>Worked answer</strong></summary>

Three waiting times averaging one quarter of an hour sum to 0.75 hours. Change the gamma scale to 0.25.
</details>

## Transform a variable and inspect the shape

After the calculus bridge, let X be uniform between 0 and 2 metres. Set Y to X squared. Half the interval has X at most 1, so Y is at most 1 with probability one half. For any y between zero and four, the cumulative probability is sqrt(y)/2. Differentiating gives density 1/(4 sqrt(y)) inside the interval. The density at 1 is 0.25 per squared metre. Density carries units and can exceed one; integrate it over an interval to get a probability.

The descriptive experiment uses 1, 2, 3, 4 and 15. Its first and third quartiles are 2 and 4 under the stated linear interpolation convention. The interquartile range is 2. The standard deviation of these five equally weighted values is 5.10. Compare them with 2, 4, 6, 8 and 9: the ranks agree everywhere, so Spearman and Kendall both give 1. The unequal changes in spacing produce Pearson correlation 0.766. Skewness describes asymmetry and kurtosis reflects tail weight. Five values give unstable estimates of both. The script uses *excess* kurtosis, subtracting three from the ordinary moment ratio. [NIST statistical handbook](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm)

## Make the sampling design explicit

A simple random sample draws units without favoring one. A stratified sample draws separately within defined groups. A cluster sample selects whole groups; systematic sampling takes every kth record after a random start and can align accidentally with a periodic pattern. Write down who could appear at all. Extra data from the same biased recorder do little to correct selection bias.

The sampling distribution describes how an estimate varies across repetitions. Bias compares its mean across repetitions with the target. For a Bernoulli sample with 3 successes in 4 trials, the largest likelihood occurs at 3/4. Multiplying the likelihood by a beta(2,2) prior gives a beta(5,3) posterior. Its most probable point, the MAP estimate, is (5−1)/(5+3−2) = 2/3. Its mean is 5/8. Be explicit which summary your project uses.

In the resampling output, treating six rows as independent gives a bootstrap standard deviation of roughly 1.47. The six rows actually form three internally identical pairs of shifts. Drawing whole depots gives about 2.21. For measurements paired before and after a change, resample **pairs** or their differences. Swapping the signs of four differences enumerates 16 assignments; only two are at least as extreme in absolute mean as the observed assignment, giving a two-sided p-value of 2/16. This permutation argument needs exchangeability under the null. The bootstrap uncertainty estimates use 500 draws and a fixed example seed. [SciPy bootstrap documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html)

## Choose a test and design the experiment

Welch’s t-test compares independent group means with potentially unequal variances. ANOVA compares means across multiple groups under its residual assumptions. Mann–Whitney uses ranks to compare independent groups and needs additional shape assumptions for a median-shift interpretation. The two-sample Kolmogorov–Smirnov test compares entire cumulative distributions and its usual continuous calibration needs care with ties. The code’s tiny, tied example illustrates the API, not a basis for a project decision. A chi-square test of independence compares a categorical count table with expected counts under independence. Sparse tables may need an exact or randomization test.

A type I error rejects a true null; a type II error misses a real effect at the alternative being considered. Power is one minus that second error probability. For three prespecified tests at family level 0.05, Bonferroni compares each raw p-value with 0.0167. Benjamini–Hochberg instead targets the expected fraction of false discoveries under its dependence conditions. The illustrated adjusted p-values are 0.024, 0.0375 and 0.4. Choose the decision procedure before opening outcomes.

Design example: resolve an improvement of two minutes with within-arm standard deviation four minutes. Using a two-sided 5% normal approximation, 80% power, independent assignments and equal group size gives 63 units per arm. Clustering, missing records and a changed outcome variance can alter that requirement. Prespecify the stopping date and a complaint guardrail. Stopping an ordinary fixed-horizon test whenever its p-value first crosses 0.05 changes its false-positive rate. A sequential design instead spends error across looks. CUPED can reduce variance by adjusting for a correlated pretreatment covariate. Adaptive bandits change future allocation based on observations; their logged assignment probabilities and inference procedure must match the design. Recheck a novelty effect against a sufficiently long, prespecified horizon.

## Ask what identifies a causal effect

Call training T and the error outcome Y. A pretreatment shift variable S can point to both T and Y; compare people under a common distribution of S. A mediator M on the path T → M → Y carries part of the treatment effect. Controlling it can remove part of the total effect. A common consequence T → C ← Y is a collider; selecting on C can manufacture an association. Potential outcomes are the outcomes of the same unit under alternative actions; only one is usually observed. An average treatment effect averages their difference in a declared population. Uplift models attempt to find how that difference varies by group.

In the causal experiment, the unadjusted error-rate difference is −17.7 percentage points. Reweighting the shifts by their population sizes gives −5 points. Weighting individual observations by the inverse chance of receiving their actual treatment gives the same answer for this fixture. Matching similarly treated and untreated cases on a propensity score also depends on overlap, accurate measurement and no unmeasured confounding. A doubly robust estimator combines predicted outcomes with propensity-weighted residuals; consistency can hold if one of those two nuisance models is correct, under the identification assumptions.

A difference-in-differences comparison assumes comparable untreated trends. Examine pretrends and ask how large a trend difference would erase your estimate. An instrument needs relevance, independence and an exclusion restriction; a direct effect on Y breaks that last condition. Regression discontinuity compares observations around an assignment cutoff and relies on local continuity and limited manipulation. Results there need not apply to all units. Pseudoreplication counts related observations as independent. Regression to the mean can make the worst-performing shift appear to improve after intervention even without a treatment effect.

**Try it.** Shift error rates change from 20% to 12% in a trained group and 15% to 10% in controls. Calculate the difference in changes. What if the trained group would have improved three points more anyway?

<details><summary><strong>Worked answer</strong></summary>

The changes are −8 and −5 points, a difference of −3 points. An untreated differential trend of −3 points explains the entire observed difference. The treated group's before/after improvement alone cannot identify training's effect.
</details>

[Chapter contents](../README.md)

## Inspect a Bayesian sampler

Run [the two-chain experiment](bayesian-sampling.py) from the course folder with `python 03-probability-and-statistics/labs/bayesian-sampling.py`. A uniform prior and three successes in four trials yield a Beta(4,2) posterior, with mean 4/6. Compare two starting points using the same proposal scale. Then shrink the step and inspect both chains again.

**Exercise.** Why can a chain accepting nearly every proposal still give an unreliable mean? **Solution.** Very small moves leave each chain close to its initial value within this run. Compare the two means with each other and with the analytic posterior mean. Acceptance alone cannot certify mixing.


## Connection to the shared call project

Compare the two denominators behind 15 subscribed emails. One asks about subscription among 48 emails; the other asks about email among 28 subscriptions.

From the course folder, run `python projects/pre-call/course_cases.py conditional`. [Experiment code](../../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../../projects/pre-call/lesson.md)
