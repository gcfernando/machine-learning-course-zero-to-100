# Measure learning and validation curves from actual fits

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Which training decision can you make before looking at the final test data? Use [the data in lesson 14.5](../05-training-workflow-and-diagnostics/README.md#lesson-14-5-step-4) and [its worked reasoning](../05-training-workflow-and-diagnostics/README.md#lesson-14-5-step-5) to make a prediction. After the lab, [trace the application response](../05-training-workflow-and-diagnostics/README.md#lesson-14-5-step-7) and [try the lesson exercise](../05-training-workflow-and-diagnostics/README.md#lesson-14-5-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

Complete [training workflow and diagnostics](../05-training-workflow-and-diagnostics/README.md) first. The introductory bars are declared diagnostic fixtures. This lab produces curves from twelve actual candidate/subset fits.

A seed-fixed synthetic generator supplies 40 independent training examples and 30 separate development examples. The response is two plus squared input plus Gaussian noise with standard deviation 0.15. Candidate polynomial degrees one, two and six, Ridge alpha 0.01, training subset sizes [5,10,20,40], and development MSE are declared before fitting. Each pipeline learns its scaler from that fitting subset. Final-test outcomes remain outside the program.

Run from the course folder using the review dependencies.

```powershell
python 14-model-training-and-optimization/labs/measured-curves.py
```

The [source](measured-curves.py) saves [all twelve measured records](measured-curves.json). At training size 40, degree-one development MSE is about 0.1148, degree-two 0.0250 and degree-six 0.0234. These are squared response units. The slightly lower value for degree six is a development observation from one noise realization, with no universal recommendation attached.

![The left plot varies training-example count for three fixed degrees. The right compares training and development MSE against degree at the fixed 40-example training size.](../../assets/figures/14-model-training-and-optimization/labs/measured-curves.png)

Start with the horizontal-axis label. The left panel is a learning curve because it changes data size. The right is a validation curve because it changes a hyperparameter while keeping the training size fixed. Marker shapes identify the degree or partition independently of color. A noisy or steep small-sample curve can vary substantially across a fresh sample.

**Try it.** Open the measured record for degree two and size 40. Compare its training and development errors, state the gap in squared response units, and explain one limitation of that single gap.

<details><summary><strong>Worked answer</strong></summary>

The size-40 degree-two record has training MSE about 0.03180 and development MSE about 0.02500. Development minus training is about -0.00680 squared response units. This realized development sample has the lower error; a held-out error can be lower by sampling variation. Its magnitude combines sampling noise, fit variation and generalization behavior. It does not by itself identify a particular bug.
</details>

For a fresh retry, use degree six at the same size, compare both errors, and decide which additional development experiment would distinguish an unstable fit from a repeatable advantage. Fix that experiment and its budget before running. A separate seed or suitable resample can check variation; keep final-test labels out of the decision.

The distinction between fitting over training sizes and scoring held-out data follows the [scikit-learn 1.6 learning_curve reference](https://scikit-learn.org/1.6/modules/generated/sklearn.model_selection.learning_curve.html). This lab implements twelve explicit fits so every row can be inspected. The fixture and illustration are original.

[Return to Chapter 14](../README.md)


## Connection to the shared call project

Check a single update against a hand calculation before interpreting an entire learning curve. On the four recorded labels, changing a constant guess from 0.25 to 0.375 lowers squared probability error.

From the course folder, run `python projects/pre-call/course_cases.py loss`. [Experiment code](../../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../../projects/pre-call/lesson.md)
