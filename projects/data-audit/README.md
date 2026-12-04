# Two audits before estimating an effect

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Run and reproduce</strong></p>

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

These activities support §§5.2.8 and 3.3.6. Both run offline with Python 3.12. Complete the [table and unit bridge](../../33-math-bridge/01-arithmetic/01-compare-units.md) first.

## How many orders came in?

Three orders arrived. Orders A and B came from store S1. C came from S9. Your directory has one entry for S1, named North, and no entry for S9. Write the three order letters on paper and add the name beside each. Keep C visible with a blank name. A **left join** keeps every order on the left and attaches each matching directory record.

Suppose someone adds a second S1 entry called Harbor. A now has two matches and so does B. With the unmatched C you have five rows describing three orders. Counting those rows as orders overstates demand.

Run `python projects/data-audit/joins.py` from the course folder. The first output has three rows, including C with Python's missing marker `None`. The unvalidated demonstration has five. The checked operation refuses the conflict. Compare the effective dates or ask the directory owner which entry applied when the order arrived. A missing order key and an unknown but present key are reported separately at the end. SQL matches neither missing key to an ordinary store ID. Other libraries can differ when both tables have missing keys. [SQLite join semantics](https://www.sqlite.org/lang_select.html) · [pandas merge reference](https://pandas.pydata.org/docs/reference/api/pandas.merge.html)

**Try it.** Orders D, E and F have keys S2, S8 and S8. Only S8 is in your directory, with two competing names. How many unchecked rows appear? Which order needs a lookup investigation even after you resolve the duplicate?

<details><summary>Worked answer</summary>

D contributes one unmatched row. E and F each contribute two matches, giving five rows. Resolve the S8 conflict from a trusted source, preserve all three orders, and investigate D's missing S2 mapping.
</details>

## Where did 100 people go?

An A/A check sends both groups the same experience. Follow each person's ID from assignment to logged exposure to a measured outcome. In this synthetic check all assigned people should have an exposure record. One in five has a successful outcome. The 500/500 control produces 100 successes per group. Matching counts make the plumbing plausible on this fixture.

Run `python projects/data-audit/experiment.py`. In the second case the planned 1,000 people split 620/380. Expect 500 per arm. The gaps are 120 above and 120 below. Investigate assignment before estimating an effect. In the third case the assignment counts are balanced but 100 B exposure records disappear. Inspect the event logger. Comparing the remaining exposures can give a misleading effect when missingness depends on who saw the change. Withhold the estimate until the loss is explained and repaired.

The optional numerical check squares each assignment gap, divides by its expected count and adds the results. Here that gives 57.6. The code uses a prespecified approximate threshold of 10.828 for two groups and a 50/50 assignment. Equal assignment counts give zero even when later logging fails. [Microsoft Research on sample ratio mismatch](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/)

**Try it.** Keep 500 assignments per arm and drop 50 exposures from B. Can the assignment check alone detect the problem?

<details><summary>Worked answer</summary>

The assignment gaps are zero. Exposure counts are 500 versus 450, so the log audit fails. The change in logging is the first place to investigate. Repeat with no missing exposures and verify both logged counts return to 500.
</details>

[Course home](../../README.md)


## Four specialization checks

After probability and validation, run `python projects/data-audit/specializations.py` with the review dependencies installed. The [saved report](specialization-report.json) records every result on the supplied synthetic groups.

**Share information across stores (§34.2.3).** One small store records two successes in two trials. A larger store records six in twenty. Complete pooling assigns both stores 8/22. Separate estimates give 1 and 0.3. For partial pooling, fit the common prior mean to those 22 training outcomes, with prior strength fixed at four trials. Adding four shared pseudo-trials moves the smaller store farther toward the common estimate. A new store starts at the shared estimate. The interval calculation conditions on the fitted common mean and strength, so it omits uncertainty in those hyperparameters. Held-out squared probability errors are reported separately for each store. A separate estimate for a previously unseen store is undefined. Borrowing strength assumes the stores are sufficiently comparable.

![Diamonds show fitted probabilities. The store with twenty trials has a narrower conditional 90 percent interval than the store with two trials. A store with zero trials uses the shared prior.](../../assets/figures/projects/data-audit/store-intervals.png)

**Counts with many zeros (§10.2.7).** On quiet days the counts are 0, 0, 0 and 8. The event occurs on one quarter of days. Its mean size on positive days is eight. Multiplying gives two events per day on average. Fit occurrence probability and a discrete empirical distribution of positive sizes by day type. Compare this hurdle model with a single empirical distribution on the same six held-out days. Both predict a zero share of 0.5. Mean absolute count error falls from 3.33 to 3.08. The positive-size errors use only three positive days. A hurdle model's positive component excludes zero. A zero-inflated count model permits zeros from its count component too.

**Sets of plausible labels (§34.4.3).** A fixed classifier assigns probabilities 0.90, 0.70, 0.50 and 0.40 to the true classes on four separate calibration examples. Subtract each from one and sort the scores. For target error 0.2, take the ceiling of (4 + 1) times 0.8. Rank four gives 0.60. Include every label with score at most 0.60. With target error 0.1 the rank exceeds the sample size, so use an unbounded cutoff and include every label. The four evaluation sets have sizes 1, 2, 0 and 2. Two contain their true label. The finite-sample guarantee concerns marginal coverage under exchangeability of calibration and new examples. A tiny realized evaluation fraction can differ substantially from the target.

**Ordered ratings (§15.3.1).** Two true ratings are both five. Predictions four and one both miss, giving zero correct out of two. Their distances are one and four steps. The mean is 2.5 steps. If missing a top rating by four steps incurs a 20-point escalation cost and missing by one incurs two, the mean cost is 11 points. The report gives the declared row of the cost table for true rating five. For other true classes a project must define the remaining rows before comparing decisions.

Source records, accessed 2026-12-03: Bob Carpenter's 2016 case study explains pooled, separate and hierarchical binary-trial estimates. Stan User’s Guide 2.40 distinguishes the zero mechanisms. Angelopoulos and Bates (2022, v6) motivate split-conformal sets. [Hierarchical partial pooling](https://mc-stan.org/learn-stan/case-studies/pool-binary-trials.html) · [Finite mixtures](https://mc-stan.org/docs/stan-users-guide/finite-mixtures.html) · [Conformal prediction](https://arxiv.org/abs/2107.07511)


## Connection to the shared call project

Apply the input accounting to the main pre-call example. Every raw record needs a disposition, including repeated deliveries and malformed events.

From the course folder, run `python projects/pre-call/course_cases.py intake`. [Experiment code](../pre-call/course_cases.py) · [Setup, data and client walkthrough](../pre-call/lesson.md)
