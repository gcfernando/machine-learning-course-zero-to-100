# Production pilot answer and retry

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Worked solutions</strong></p>

<!-- reader-cue: solution -->

> [!NOTE]
> 🟦 ✅ **Compare, then retry.** Compare the assumptions, steps and result with your attempt. Close the answer and try the fresh case before moving on.
>
> **Primary next action · After comparing your attempt**
> **[↩ Back to the production project](README.md)**
>
> - [📚 Chapter 00–40 route](../../docs/course-route.md)
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

[Return to the quiz](README.md#practical-quiz-production-gate)

For the quiz, run the following commands from the repository root.

```powershell
python projects/production-gate/gate.py --item-count 6
python projects/production-gate/gate.py --item-count -2
python projects/production-gate/gate.py --item-count 6
```

The first and third commands give probability 0.8162110918079976, review true and version pilot-1, within 0.000000000001. The middle command exits with an error saying `item_count must be a finite nonnegative number or null`. A negative item count breaks the request contract. Its rejection leaves the approved model available for the next valid command. The repeated successful request demonstrates recovery. Running a new training session here would change the question.

A common error is to interpret 0.8162 as a proven frequency of late orders. The tiny software fixture supplies no independent probability calibration check. Another common error is to change the artifact schema text until the service accepts it. Restore the approved artifact using its protected digest in a real deployment.

## Fresh retry

Predict for 1 item, then make an invalid request for -8. Run the 1-item command again. Decide whether the valid request needs review, and explain which field of the output proves the model version stayed the same.

<details><summary>Retry answer</summary>

```powershell
python projects/production-gate/gate.py --item-count 1
python projects/production-gate/gate.py --item-count -8
python projects/production-gate/gate.py --item-count 1
```

The valid probability is 0.09591744980641183 within 0.000000000001. Review is false because it is below 0.50. Version is pilot-1 before and after the failed request. The negative input gives the same validation message as the quiz. If any valid request fails, first check whether the initial pilot command has created `evidence/run.json` and `approved-model.json`.

</details>

Demonstrate both valid results and describe the rejection before moving on. Revisit [the pilot](README.md) if the expected behavior differs.


## Connection to the shared call project

An artifact integrity check and an ordinary request replay establish limited facts about the release. They cannot establish real-world predictive benefit without an appropriate evaluation population.

From the course folder, run `python projects/pre-call/course_cases.py reload`. [Experiment code](../pre-call/course_cases.py) · [Setup, data and client walkthrough](../pre-call/lesson.md)
