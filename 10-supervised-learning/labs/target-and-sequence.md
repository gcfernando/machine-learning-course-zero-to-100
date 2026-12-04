# Predict a mean, an upper quantile or a sequence of labels

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Would a conditional mean, a high quantile or a sequence of labels answer the user’s question? Use [the data in lesson 10.2.5](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-step-4) and [its worked reasoning](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-step-5) to make a prediction. After the lab, [trace the application response](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-step-7) and [try the lesson exercise](../02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#lesson-10-2-5-practice).

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

**Which decision will use the prediction?** A dispatcher estimating total service time needs a mean. A planner reserving enough time for most jobs may prefer an upper quantile. A system labeling a sequence of consecutive intervals has a third problem: choosing a label changes the cost of the next label.

Run the [complete CPU example](target-and-sequence.py) using the core course environment. [Supervised learning](../README.md)

```bash
python 10-supervised-learning/labs/target-and-sequence.py
```

## Estimate mean service time with Gamma regression

Seven completed jobs on shift A took 1 through 7 minutes. Seven on shift B took 2, 4, 6, 8, 10, 12 and 14 minutes. The shift is known before each new job starts. Fit a log-link Gamma regression with an intercept and a shift indicator. Its mean prediction stays positive, and moving from A to B multiplies the mean by the exponential of the shift coefficient. Each group's unpenalized fitted mean equals its sample mean here: **4 minutes** on A and **8 minutes** on B. The implied multiplicative factor is two. A Gamma model assumes a variance proportional to the squared mean at fixed dispersion. Seven illustrative cases cannot validate that assumption. [GammaRegressor reference](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.GammaRegressor.html)

**Try it.** A unit conversion multiplies all historical times by 1.5. Predict the two means after refitting. Would a training response of zero satisfy this model's input contract? The program tests the invalid response explicitly.

## Budget time with quantile regression

The same records can answer a different question. For an 80th-percentile forecast, underpredicting by a minute costs 0.8 units of pinball loss and overpredicting by a minute costs 0.2. With no penalty and one indicator per shift (intercept plus shift), a fitted group quantile is its sixth ordered observation here. The fitted values are **6 and 12 minutes**. You still need unseen outcomes to assess coverage on future jobs. [QuantileRegressor reference](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.QuantileRegressor.html)

**Try it.** Freeze those forecasts before observing the next two jobs. The actual times turn out to be 3 and 14. Calculate the average pinball loss. Which result, mean or upper quantile, would you use to estimate the combined expected time of one job on each shift? Explain why.

## Decode a structured sequence

Suppose a forecasting system labels three time intervals as quiet (0) or busy (1). Its local evidence scores are (4,0), (0,3) and (4,0). Choosing each interval independently gives (0,1,0) and a total of 11. Now charge two points for every label change. That route scores 11 − 4 = **7**. The all-quiet route scores **8**. An independently optimal label at every position can be globally suboptimal.

The decoder retains the best path ending in each state. For every candidate state at the next interval it compares all possible previous states, subtracts the switch cost and adds the new local score. It records the winning parent. Backtracking from the best final state recovers the optimal sequence in time proportional to the number of intervals times the square of the state count. This deliberately uses fixed scores so you can audit the inference separately from learning model parameters. The program independently enumerates every possible path on the three-interval fixture. [NLTK documentation on sequence decoding and Viterbi](https://www.nltk.org/api/nltk.tag.hmm.html)

**Try it.** Increase the middle interval's busy score from 3 to 5 while keeping the same switch cost. Predict the optimal path and score. What evidence would you need before choosing that cost on a real task?

## Worked solutions

| Task | Result | Decision |
|---|---|---|
| Gamma | Means become 6 and 12. Zero is outside the strictly positive response domain. | Investigate why zeros occur before choosing how to model them. |
| Quantile | Errors contribute 0.2×3 and 0.8×2. Average loss is **1.1 minutes**. | For the expected total, add the means to get 12 minutes. Adding two individual upper quantiles does not generally give a quantile for the total. |
| Sequence | The route (0,1,0) scores 4+5+4−4 = **9**, ahead of the all-quiet score of 8. | Choose a penalty using separate labeled sequences and the operational cost of false changes and missed changes. Freeze it before final evaluation. |

> [!TIP]
> Check your explanation with one more change. If every time is multiplied by 1.5, the upper forecasts become 9 and 18, and pinball loss scales from 1.1 to 1.65. The sequence decoder's scores remain in their own units.


## Connection to the shared call project

Check the output type before fitting. The shared CSV contains one binary outcome per call. It supplies neither an ordered label sequence nor a positive purchase amount.

From the course folder, run `python projects/pre-call/course_cases.py labels`. [Experiment code](../../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../../projects/pre-call/lesson.md)
