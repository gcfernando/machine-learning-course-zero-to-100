# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-3"></a>

## 3 · Probability and statistics

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is the population behind the first four calls’ 50%? | Four opportunities from two customers. The model serves new opportunities, so this fraction alone cannot justify a 50% display. |
| Practice | Two subscriptions appear in the first four calls. What extra assumption would turn 2/4 into a forecast for the next four? | The fraction describes the four recorded opportunities. Using it to forecast assumes the next opportunities arise under comparable conditions. Four observations leave considerable sampling uncertainty. |

**Interpretation.** Start with an observed fraction before attaching uncertainty to a future estimate.

[Return to the lesson](README.md#probability-and-statistics)

<a id="answer-3-1"></a>

## 3.1 · Count possible outcomes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What changes if you draw a customer and examine only their first call? | You have changed the sampling rule. State which opportunities can enter the denominator before comparing the answer with a model probability. |
| Practice | Pick one of the first four call IDs uniformly. What is the chance that its recorded outcome is zero? | Two of the four IDs have outcome zero. With equal probability per call, the chance is 2/4 = 0.5. |

**Interpretation.** Count equally weighted opportunities when the question concerns a random call.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-probability-theory/solutions/3-1.md).

[Return to the lesson](01-probability-theory/README.md#count-possible-outcomes)

<a id="answer-3-1-1"></a>

## 3.1.1 · Reverse a conditional probability

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Of 28 positives, 15 were emails. Is 15/28 the chance an email succeeds? | It is the email share among positives. The pre-call question for an email uses 15 of 48 emails, or 31.25%. |
| Practice | Imagine ten email opportunities, two with a subscription. There are five subscriptions across all channels. Calculate both conditional fractions. | Among email opportunities the subscription fraction is 2/10. Among subscriptions the email fraction is 2/5. Changing the conditioning event changes the denominator. |

**Interpretation.** Reverse a condition by rebuilding its denominator. A filter on channel and a filter on outcome select different populations.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-probability-theory/solutions/3-1-1.md).

[Return to the lesson](01-probability-theory/01-fundamentals.md#reverse-a-conditional-probability)

<a id="answer-3-1-2"></a>

## 3.1.2 · Read a distribution as a table

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Where does the probability mass go for the four outcomes? | Two calls give mass 0.5 to yes and two give mass 0.5 to no. Adding the two masses gives one. |
| Practice | For the first four outcomes make a probability table with rows for zero and one. How can you check it? | Each occurs twice, so both empirical probabilities are 0.5. The entries are nonnegative and sum to one. |

**Interpretation.** Represent the recorded yes/no outcome with a table of probability mass before attempting a continuous density.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-probability-theory/solutions/3-1-2.md).

[Return to the lesson](01-probability-theory/02-random-variables.md#read-a-distribution-as-a-table)

<a id="answer-3-1-3"></a>

## 3.1.3 · Choose a count model

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can we model two calls to one customer as two independent coin tosses simply because their labels are binary? | No. A binomial calculation additionally assumes independent trials with the specified success probability. Keep customer identity for evaluating that assumption. |
| Practice | Which would use a fixed number of trials: subscriptions among ten calls, or the number of incoming calls in an hour? | The first has ten trials. A binomial model additionally assumes independent trials with the same success probability. An hourly arrival count has no fixed number of opportunities. |

**Interpretation.** A yes on one call is a binary event. A count of yes outcomes over several calls also needs assumptions about dependence.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-probability-theory/solutions/3-1-3.md).

[Return to the lesson](01-probability-theory/03-common-probability-distributions.md#choose-a-count-model)

<a id="answer-3-1-4"></a>

## 3.1.4 · Compare individual outcomes with sample means

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is a customer-level resample preferable to sampling 96 isolated labels here? | It preserves the dependence between opportunities for the same person. More resamples improve numerical precision of the calculation, not the number of people observed. |
| Practice | Can an individual subscription flag and the average of four such flags both equal 0.25? | One flag can only be zero or one. A four-call average equals 0.25 when exactly one call is positive. |

**Interpretation.** Repeated samples can stabilize a mean even when individual outcomes still vary. Keep both calls for each sampled customer.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-probability-theory/solutions/3-1-4.md).

[Return to the lesson](01-probability-theory/04-limit-theorems.md#compare-individual-outcomes-with-sample-means)

<a id="answer-3-1-5"></a>

## 3.1.5 · Average within and across routes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How do 15 email positives and 13 phone positives give the overall rate? | Weight 15/48 and 13/48 by one half each. The result is 28/96, the fraction used by the training baseline. |
| Practice | In an illustrative sample, one of two phone calls and two of eight emails lead to subscription. Find the overall fraction. | Add the counts before dividing: 3/10 = 0.30. An equal-weight average of the two channel rates gives 0.375 and describes a different channel mix. |

**Interpretation.** Combine conditional averages using the share of calls in each channel. A raw average of group rates works here because group sizes match.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-probability-theory/solutions/3-1-5.md).

[Return to the lesson](01-probability-theory/05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)

<a id="answer-3-2"></a>

## 3.2 · Choose a summary that fits the question

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would making all eight blanks zero leave the meaning of the median intact? | It would assert eight known zero counts. Compute the median on the 88 recorded counts and keep the number missing alongside it. |
| Practice | For illustrative contact counts 0, 1, 2 and 17, compare the mean and median. Which better describes a typical count here? | The mean is 20/4 = 5 and the median is (1 + 2)/2 = 1.5. The large final count pulls the mean upward. The median better describes the middle. |

**Interpretation.** Choose a summary only after deciding how to represent an unrecorded count. The median requires ordered observed values.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-descriptive-statistics/solutions/3-2.md).

[Return to the lesson](02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question)

<a id="answer-3-3"></a>

## 3.3 · Infer from a sample

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What varies across the bootstrap draws? | Which of the 48 training customers appear, including repetitions. The underlying fitted browser model stays fixed. |
| Practice | A learner reports two subscriptions in four calls as a population rate. What evidence should accompany the estimate? | Give the observed fraction 2/4, the sampling method, and which population the calls represent. Repeated calls from the same person affect uncertainty. |

**Interpretation.** Use interval estimates when the uncertainty of a group rate matters. Four hand-picked rows are useful for arithmetic but too small for a performance claim.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inferential-statistics/solutions/3-3.md).

[Return to the lesson](03-inferential-statistics/README.md#infer-from-a-sample)

<a id="answer-3-3-1"></a>

## 3.3.1 · Correct an uneven sample

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | If three quarters of future calls were emails, what weighted estimate would these rates give? | The hypothetical mix gives 0.75 × 15/48 + 0.25 × 13/48 ≈ 30.21%. This assumes the within-channel rates transfer. |
| Practice | Imagine equally many sampled phone and email calls but deployment is 75% email. Weight the illustrative rates 0.2 for phone and 0.4 for email. | The deployment-weighted fraction is 0.25 × 0.2 + 0.75 × 0.4 = 0.35. The balanced-sample average would be 0.30. |

**Interpretation.** Weight channel-specific estimates by a justified target mix when the sampled mix differs from the intended population.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inferential-statistics/solutions/3-3-1.md).

[Return to the lesson](03-inferential-statistics/01-sampling-and-estimation.md#correct-an-uneven-sample)

<a id="answer-3-3-2"></a>

## 3.3.2 · Check how surprising a result is

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does a difference of two positives between channels prove that channel matters? | It is an observed difference. A test needs a defensible assignment or sampling model that respects the paired calls. |
| Practice | Under an illustrative independent 50:50 model, how surprising is it to see four subscriptions in four calls? | The probability of that specific outcome is 0.5 to the fourth power, or 1/16. A two-sided test would also need a definition of equally extreme outcomes. |

**Interpretation.** Set a null hypothesis and choose the randomization unit before computing a surprise probability.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inferential-statistics/solutions/3-3-2.md).

[Return to the lesson](03-inferential-statistics/02-hypothesis-testing.md#check-how-surprising-a-result-is)

<a id="answer-3-3-3"></a>

## 3.3.3 · Measure benefit and a guardrail

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which guardrail would expose a policy that contacts everyone? | Report contacts per eligible opportunity. It is 96/96 on the final group even though only 29 outcomes were positive. |
| Practice | A trial has more subscriptions and more unwanted calls. Name one benefit metric and one guardrail with their denominators. | Use subscriptions per eligible opportunity for benefit and unwanted contacts per contacted customer for a guardrail. Define both populations and limits before reading trial results. |

**Interpretation.** Use a benefit measure together with a cost limit when evaluating a policy for contacting people.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inferential-statistics/solutions/3-3-3.md).

[Return to the lesson](03-inferential-statistics/03-experimentation-and-a-b-testing.md#measure-benefit-and-a-guardrail)

<a id="answer-3-3-4"></a>

## 3.3.4 · Check what interval coverage means

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does the one computed interval prove 95% coverage? | One interval can contain or miss a specified truth. Coverage refers to many intervals produced by the same procedure. |
| Practice | In a simulation, 92 of 100 constructed intervals contain the known rate. What did you measure? | The empirical coverage of the interval procedure in those simulated repetitions is 92%. It is a property of repeated intervals under that simulation. |

**Interpretation.** Check nominal interval coverage by repeating the entire sampling procedure in a known simulation.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inferential-statistics/solutions/3-3-4.md).

[Return to the lesson](03-inferential-statistics/04-sampling-distributions-intervals-and-resampling.md#check-what-interval-coverage-means)

<a id="answer-3-3-5"></a>

## 3.3.5 · Choose the randomization unit

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why should these two email events be assigned together in a customer-level experiment? | Different arms for the same customer allow one intervention to affect the other outcome. Assignment and uncertainty should respect the same unit. |
| Practice | Each customer can receive two calls. How would you assign a contact policy if the first call can affect the second? | Assign a customer to one policy for both opportunities. Mixing policies within the person could carry the first treatment into the second comparison. |

**Interpretation.** Randomize by customer when an earlier contact could affect a later opportunity for that customer.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inferential-statistics/solutions/3-3-5.md).

[Return to the lesson](03-inferential-statistics/05-design-a-randomized-experiment.md#choose-the-randomization-unit)

<a id="answer-3-3-6"></a>

## 3.3.6 · Find where experiment records disappear

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can 384 accepted rows establish that every eligible customer entered an experiment? | No. The intake audit reconciles recorded rows. There is no separate eligibility or randomization log in this fixture. |
| Practice | A hypothetical experiment assigns 50 customers, logs 47 first requests and receives 40 mature labels. Which two gaps would you investigate separately? | Three assigned customers lack a logged request. Seven logged customers lack a mature label. Investigate the two transitions separately before attributing either gap to model error. |

**Interpretation.** Trace eligibility, assignment and observation with separate counts before interpreting experiment results.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inferential-statistics/solutions/3-3-6.md).

[Return to the lesson](03-inferential-statistics/06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)

<a id="answer-3-4"></a>

## 3.4 · Update an uncertain success rate

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Starting from Beta(1,1), what follows two yes and two no outcomes under a common Bernoulli rate? | Add two to each shape to get Beta(3,3), with mean one half. This calculation assumes a common rate and conditionally independent observations. |
| Practice | Start with an illustrative Beta(1,1) prior for a subscription chance. Add two positive and two negative calls. What is the posterior mean? | Add successes and failures to the two shape parameters to get Beta(3,3). Its mean is 3/(3+3) = 0.5 under the assumed common Bernoulli rate. |

**Interpretation.** A prior expresses uncertainty before labels arrive. Updating a beta prior gives a transparent miniature for a binary rate.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-bayesian-statistics/solutions/3-4.md).

[Return to the lesson](04-bayesian-statistics/README.md#update-an-uncertain-success-rate)

<a id="answer-3-5"></a>

## 3.5 · Compare like with like

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can this training group directly compare phone and email at exactly one known prior contact? | It has 14 email examples and zero phone examples at that count. A difference between model probes there cannot establish a causal channel effect. |
| Practice | Suppose repeat customers receive phone calls more often. Why compare channel outcomes within earlier-contact groups? | Earlier history can affect both channel assignment and subscription. Comparing similar histories removes one source of imbalance. Other unmeasured differences may remain. |

**Interpretation.** Check overlap before comparing customers with apparently similar histories across channels.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-causal-inference-optional-advanced/solutions/3-5.md).

[Return to the lesson](05-causal-inference-optional-advanced/README.md#compare-like-with-like)

<a id="answer-3-5-1"></a>

## 3.5.1 · Check identification before fitting

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does a perfectly reproducible prediction identify what would happen if you changed the channel? | No. Deterministic scoring checks computation. Identifying an intervention effect also requires assumptions about assignment and unobserved alternatives. |
| Practice | For a particular count, the training table only contains email. Can its records alone establish the effect of switching such callers to phone? | There is no observed comparison for phone at that count. A fitted probability can extrapolate there, but the channel effect needs support and credible assignment assumptions. |

**Interpretation.** Identify the intervention, eligible population and common support before fitting a causal effect model.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-causal-inference-optional-advanced/solutions/3-5-1.md).

[Return to the lesson](05-causal-inference-optional-advanced/01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)
