# 🧪 How much can one client's update change an aggregate?

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** If one entire store changes its records, which contribution to the aggregate can change? Use [the data in lesson 13.3.2](../13-semi-supervised-and-self-supervised-learning/03-related-settings/02-separate-tasks-domains-and-federated-clients.md#lesson-13-3-2-step-4) and [its worked reasoning](../13-semi-supervised-and-self-supervised-learning/03-related-settings/02-separate-tasks-domains-and-federated-clients.md#lesson-13-3-2-step-5) to make a prediction. After the lab, [trace the application response](../13-semi-supervised-and-self-supervised-learning/03-related-settings/02-separate-tasks-domains-and-federated-clients.md#lesson-13-3-2-step-7) and [try the lesson exercise](../13-semi-supervised-and-self-supervised-learning/03-related-settings/02-separate-tasks-domains-and-federated-clients.md#lesson-13-3-2-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Sixteen synthetic stores each hold five local measurements. They fit a shared slope for predicting an outcome from one measurement. Each store computes a gradient using its own records, then clips its single contribution to the interval [−1, 1]. A trusted coordinator averages those 16 contributions, adds noise, and updates the shared slope. The fixed client count and replacement of one entire store define the neighboring datasets in this exercise.

```console
python 17-responsible-ai-fairness-privacy-and-security/federated_privacy.py
python 17-responsible-ai-fairness-privacy-and-security/federated_privacy.py --private-noise
```

| Step | Check by hand | What the program checks |
|---|---|---|
| Replace one client | The largest change to one clipped gradient is 2. Dividing by 16 gives sensitivity 0.125. | A neighboring pair with one update changed from −1 to +1 attains that bound. |
| Release one noisy scalar | With per-round ε = 0.5, the Laplace scale is 0.125 / 0.5 = 0.25. | The coordinator charges the budget before drawing noise. |
| Release eight updates | Basic sequential composition gives ε = 4, δ = 0 for the ideal Laplace mechanism. | The accountant rejects a ninth release. |

On the public replay fixture, the fitted slope is about 1.855. Mean absolute error on 80 separate test observations is about 0.154, compared with 1.941 for predicting zero. This single synthetic run measures utility. Its public noise seed allows learners to reproduce the arithmetic and provides **no privacy protection**. The second command uses system randomness. The theoretical guarantee assumes properly sampled noise, a trusted coordinator, a fixed public denominator and no extra disclosure of client contributions. This Python exercise does not certify a production implementation.

> [!NOTE]
> The privacy unit is one store, even though each store contributes five records. The coordinator sees the individual updates inside this local simulation. Secure aggregation and protection from a malicious coordinator are separate design requirements.

**Exercise.** Keep the clipping interval fixed but train with eight public client slots and a per-round ε of 0.5. What noise scale is required? **Solution.** The sensitivity is 2/8 = 0.25. The scale doubles to 0.5. If the total budget stays at 4, eight rounds remain available.

**Fresh retry.** With 16 clients, double the clipping bound to 2. The replacement sensitivity becomes 4/16 = 0.25. Keeping the original scale of 0.25 would spend ε = 1 per round, exhausting the same budget after four rounds.

[Runnable implementation](federated_privacy.py) · [Dwork and Roth, Laplace mechanism and composition](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) · [Chapter contents](README.md)


## Connection to the shared call project

Group events by customer when accounting for one person's possible contribution. Keeping customers in distinct folds is an evaluation safeguard; a privacy guarantee would also require a declared mechanism and accounting.

From the course folder, run `python projects/pre-call/course_cases.py identity`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
