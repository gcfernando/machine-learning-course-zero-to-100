# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-6"></a>

## 6 · Exploratory data analysis

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which count should accompany any description of training contact history? | Report eight missing counts among 96 calls. Otherwise readers cannot tell how much of the summary came from observed values. |
| Practice | What are the measured and missing fractions among 96 training counts with eight blanks? | There are 88/96 measured and 8/96 missing, about 91.7% and 8.3%. State that these fractions describe the fitting cohort. |

**Interpretation.** Explore the fitting cohort first, report units, and keep missing values distinguishable from measured zeros.

[Return to the lesson](README.md#exploratory-data-analysis)

<a id="answer-6-1"></a>

## 6.1 · Ask questions of the training records

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How many positives occurred in each training channel? | Email has 15 of 48 and phone has 13 of 48. This is a training description, not a causal comparison. |
| Practice | What profiling question would reveal whether missing counts are concentrated in one planned channel? | For each channel, count missing contact counts and divide by all training opportunities using that channel. Report the two denominators. |

**Interpretation.** Write a question whose population and denominator are available in the training rows.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-goals-of-eda/solutions/6.1.md).

[Return to the lesson](01-goals-of-eda/README.md#ask-questions-of-the-training-records)

<a id="answer-6-1-1"></a>

## 6.1.1 · Profile a permitted fitting cohort

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why avoid inspecting final outcomes when choosing an exploratory feature? | A choice guided by those outcomes consumes the independence needed for the final estimate. |
| Practice | Why would using the final 96 calls to choose a missing-value rule invalidate a fitting-only profile? | The choice would depend on information reserved for final evaluation. Profile the fitting cohort, fix the rule, then apply it to later cohorts. |

**Interpretation.** Freeze which rows may inform exploration before looking for useful patterns.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-goals-of-eda/solutions/6.1.1.md).

[Return to the lesson](01-goals-of-eda/01-profile-development-data.md#profile-a-permitted-fitting-cohort)

<a id="answer-6-2"></a>

## 6.2 · Give each field a meaning before converting it

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Should the digits inside a call ID be treated as a measured quantity? | No. The ID names an event. Preserve its characters for lookup. |
| Practice | How do you preserve the distinction between the CSV strings “0” and an empty cell when reading prior_contacts? | Parse “0” as the known integer zero. Preserve the empty field as missing until the training-fitted preprocessing handles it. |

**Interpretation.** Give each column a meaning and a time of availability before converting its type.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-understanding-data-types/solutions/6.2.md).

[Return to the lesson](02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it)

<a id="answer-6-2-1"></a>

## 6.2.1 · Choose a plot that matches the kind of value

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What belongs on the vertical axis of a chart of subscriptions by channel? | Either the count of positives or the fraction of opportunities, explicitly labeled. Their denominators differ. |
| Practice | Choose plots for planned channel and measured earlier-contact count. What should each axis mean? | A channel bar chart compares counts of opportunities per category. A count histogram or frequency plot shows contact count on the horizontal axis and number of opportunities on the vertical axis. Show missingness separately. |

**Interpretation.** Use bars or a count table for yes/no outcomes. Use a numerical scale for a count that represents magnitude.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-understanding-data-types/solutions/6.2.1.md).

[Return to the lesson](02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)

<a id="answer-6-2-2"></a>

## 6.2.2 · Match a data issue to a checked action

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Should a blank count and a negative count receive the same cleaning action? | Blank is allowed and later imputed. A negative count violates the contract and is quarantined. |
| Practice | A replayed event and an unparseable date arrive together. What two actions should appear in the audit? | Identify and count the replay by event identity. Quarantine the bad date with a reason so it cannot silently enter the time split. |

**Interpretation.** Separate invalid, repeated, unusual and unmeasured records so that each gets a justified treatment.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-understanding-data-types/solutions/6.2.2.md).

[Return to the lesson](02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)

<a id="answer-6-3"></a>

## 6.3 · Inspect one distribution at a time

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Is six prior contacts an invalid request because the training maximum was five? | Six is an allowed nonnegative integer. It is outside this training range and deserves different interpretation from an invalid value. |
| Practice | Would you include eight unmeasured counts as zeros when plotting the distribution of observed contacts? | Keep them separate. Adding them to the zero bar would overstate how often customers were known to have no earlier contacts. |

**Interpretation.** Inspect the spread of observed training counts before deciding whether an unusual value is impossible.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-univariate-analysis/solutions/6.3.md).

[Return to the lesson](03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)

<a id="answer-6-4"></a>

## 6.4 · Describe association without claiming its cause

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does the higher observed email rate prove that sending email improves subscriptions? | The artificial generator assigns channel and outcome by index-based rules. The two rates describe associations only. |
| Practice | Phone and email have different observed subscription rates. Give one reason that difference could arise without a channel effect. | The channels may be assigned to customers with different histories. Compare the input mix and avoid interpreting a descriptive association as the effect of switching channel. |

**Interpretation.** Compare conditional rates before investigating explanations, then examine how the records were generated.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-bivariate-and-multivariate-analysis/solutions/6.4.md).

[Return to the lesson](04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)

<a id="answer-6-5"></a>

## 6.5 · Respect order, space and representation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can source row position be a poor substitute for calendar order? | The generator stores two calls per customer together. A later row may have an earlier prediction timestamp. |
| Practice | The CSV is grouped by customer. Which field should order a chart of daily opportunities? | Order by opportunity time, then aggregate by calendar day using a declared timezone. File position and customer order do not give event time. |

**Interpretation.** Preserve time and grouping when exploring a sequence. Sorting a copy of the table can reveal gaps.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-specialized-eda/solutions/6.5.md).

[Return to the lesson](05-specialized-eda/README.md#respect-order-space-and-representation)

<a id="answer-6-6"></a>

## 6.6 · Turn a profile into a reproducible question log

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What minimal evidence supports the claim that two rows are replays? | The raw call IDs, matching payloads and audit dispositions identify the copies. A bar chart alone cannot verify identity. |
| Practice | Write a reproducible log entry for a question about missing counts. | Record the data version, training-cohort filter, prior_contacts as the field, eight missing among 96 as the result, and a follow-up check by planned channel. |

**Interpretation.** Record an exploratory question, input version, operation and result so another learner can check the answer.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-eda-tooling/solutions/6.6.md).

[Return to the lesson](06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log)
