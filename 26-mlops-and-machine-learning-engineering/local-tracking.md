# Restore a dataset with DVC and reload a run with MLflow

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Which saved evidence lets another person identify the exact run behind a score? Use [the data in lesson 26](README.md#lesson-26-step-4) and [its worked reasoning](README.md#lesson-26-step-5) to make a prediction. After the lab, [trace the application response](README.md#lesson-26-step-7) and [try the lesson exercise](README.md#lesson-26-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

A colleague asks which three service times produced yesterday's prediction of four minutes. A filename such as durations.csv can point to different bytes on different days. In this lab, DVC keeps both local data versions. MLflow records which version was used in a training run, its validation error, and the fitted model artifact. Both stores run on your own machine.

## Run the experiment

Install the [pinned packages](../docs/local-tracking-requirements.txt) in a separate Python 3.12 environment. Then run the [lab script](local-tracking.py) with that interpreter. The script creates and cleans up a temporary project. On Windows, the tracking process exits before cleanup so that its SQLite connections release the database file. [Windows and Linux setup](../docs/verify.md)

```bash
python 26-mlops-and-machine-learning-engineering/local-tracking.py
```

| Stage | What to look for |
|---|---|
| Save version A | DVC records the file with times 2, 4 and 6. The small pointer identifies cached content. The lab separately hashes the CSV with SHA-256. |
| Save version B | Changing only 6 to 9 produces a different pointer and data digest even though the filename and byte count stay the same. |
| Restore A | The script restores the first pointer and runs DVC checkout. The reinstated file must hash to A before model fitting starts. |
| Record a run | The fitted constant is the mean of A, or 4 minutes. After fixing it, open separate validation times of 4 and 8. Mean absolute error is (0 + 4)/2 = 2 minutes. MLflow stores this metric, the training-data digest, the method and the model artifact. |
| Retrieve evidence | A client reads the completed run and downloads its JSON artifact. Its prediction and units must survive reload. Restoring B afterward gives a new training mean of 5. |

DVC checkout requires the referenced content to remain in a cache or accessible remote. A metadata file cannot recreate missing data on its own. MLflow's run ID points to a tracking record. The example verifies the recorded data digest and artifact together before crediting recovery. This lab uses a local cache, SQLite and a local artifact directory. [DVC data versioning](https://dvc.org/doc/start/data-management/data-versioning) · [MLflow tracking quickstart](https://mlflow.org/docs/latest/ml/tracking/quickstart/)

## Try a changed decision

Before looking at the solution, calculate B's error on the same validation rows. Does a matching validation score prove someone recovered the original model? Next, suppose the data cache is lost but the tracked model artifact survives. Which parts can you recover? State which evidence you would need to train A again.

<details><summary>Worked solution</summary>

B predicts 5 and has errors 1 and 3, giving a mean of 2. A and B therefore tie on this aggregate despite having different predictions, training data and errors per row. Check the original data digest, stored parameters and artifact when the question concerns identity. You can reload the surviving fitted prediction and its units. Training A again requires verified access to its original records, training code and environment. The run ID and pointer help identify these dependencies.

</details>

**Retry.** An imported archive contains 2, 4 and 9 but carries the original filename. Should its digest match A? Predict the fitted mean before running a checkout. The executable verifies that the two digests differ, the restored A yields 4, and the independently restored B yields 5.

[Return to MLOps foundations](01-mlops-foundations/README.md)


## Connection to the shared call project

Record which inputs, feature order and model version produced the replayed probability. Matching a tracking run name alone cannot establish scoring parity.

From the course folder, run `python projects/pre-call/course_cases.py reload`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
