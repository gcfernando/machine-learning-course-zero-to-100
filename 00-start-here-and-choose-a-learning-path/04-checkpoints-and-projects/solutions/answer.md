# Worked answer for 0.4

<link rel="stylesheet" href="../../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Worked solution / Unit 0.4</strong></p>

## Shared-project answers

The summary hides which records were duplicates and which were invalid. In `data/audit.json` the two entries with status `duplicate` have `raw_line` 386 and 387. The CSV header is line 1, so the first data record is line 2. The two quarantined records are separate entries on lines 388 and 389.

## Miniature practice solution


**Worked answer.** Keep evidence from each checkpoint. [Open the lesson question](../README.md#lesson-0-4-practice).

> [!NOTE]
> Six plus two plus one equals nine. The code displays 9 and True after both totals are changed. Keep the raw file, identity/validation contract, saved replacement, command, clean/audit outputs and observed counts. A sum of nine alone cannot prove the identity or cleaning decisions were correct.

The [answer check](check.py) runs from the course root using `python 00-start-here-and-choose-a-learning-path/04-checkpoints-and-projects/solutions/check.py` and prints

```text
9
True
```

The program checks or records the numerical result or route. Your explanation and navigation remain part of the task. Revisit the declared inputs if the result differs.

[Return to the task](../README.md#quiz-0-4) · [Fresh retry](../practice/retry.md)

## Retry answer

The outputs account for seven reports. Find the missing report or correct an erroneous count by tracing the original rows. Preserve the observed discrepancy. The consistency comparison is False until it is resolved.

The [retry check](check-retry.py) prints

```text
7
False
```

Explain the unit or destination as well as reproducing the output.

<details markdown="1" class="course-navigation"><summary>Return to the course</summary>

<!-- reader-cue: solution -->

> [!NOTE]
> 🟦 ✅ **Compare, then retry.** Compare the assumptions, steps and result with your attempt. Close the answer and try the fresh case before moving on.
>
> **Primary next action · After comparing your attempt**
> **[Try the fresh retry — 0.4](../practice/retry.md)**
>
> - [↩ Back to lesson 0.4 · Keep evidence from each checkpoint](../README.md#keep-evidence-from-each-checkpoint)
> - [📚 Chapter 00–40 route](../../../docs/course-route.md)
> - [🏠 Course home](../../../README.md)

<!-- /reader-cue -->

</details>
