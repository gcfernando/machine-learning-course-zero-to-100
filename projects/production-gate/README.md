# Recover a local prediction pipeline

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

[Course home](../../README.md)

Can a service recover when someone supplies the wrong model version? This technical pilot assumes you can run Python, read a dictionary and interpret a probability between zero and one. Complete the beginner first run before attempting it. It supports later lessons in §§26.4.1 and 39.3.2.

A pipeline carries out several steps in order. Our training rows contain item counts 1, 2, 3, 4, 5, 6 and one missing count. Their late-order answers are 0, 0, 0, 1, 1, 1, 0. Zero means the order arrived on time. One means late. The middle of the six observed counts is halfway between 3 and 4, so the missing count is replaced by 3.5. Scaling then measures each count relative to the training mean and spread. A logistic regression fits a smooth probability curve to these seven rows. This tiny fixture exercises the software and provides weak evidence about delivery performance.

![Two horizontal bars show probabilities 0.1829 for two items and 0.6779 for five items. A dashed vertical line marks the review cutoff at 0.50.](../../assets/figures/projects/production-gate/evidence/predictions.png)

Start with the item labels on the left. Read the bar endpoint against the horizontal probability axis. Two items fall below the review cutoff. Five items exceed it. The numbers come directly from the saved model's verified output. Hatching and labels make the decisions readable without color. These probabilities have no independent calibration evidence.

From the repository root in PowerShell, install the tested packages and run the complete pilot.

```powershell
python -m pip install numpy==2.2.3 scipy==1.15.2 scikit-learn==1.6.1 joblib==1.4.2 threadpoolctl==3.5.0
python projects/production-gate/gate.py
python projects/production-gate/gate.py --item-count 5
```

The first command requires network access if the packages are absent. The runnable pilot uses local data once installed. The measured environment was Windows with Python 3.12.10. The final command reports probability 0.6778746364725204, review true and version pilot-1, subject to floating-point differences below 0.000000000001.

Inspect [gate.py](gate.py). `make_pipeline` connects imputation, scaling and the classifier. `fit` learns values from the seven training rows. `predict_proba` gives the probabilities in class order, and column 1 means late because the fitted classes are 0 and 1. The exported JSON stores the median, mean, scale, coefficient and intercept. The serving calculation applies those same values. A comparison checks that loading the file preserves predictions within the stated tolerance. No fitting happens during inference.

The short matching inference call is executable after the pilot has created its evidence folder.

```python
import json
from pathlib import Path
from gate import predict, trusted_load

root = Path(__file__).resolve().parent
report = json.loads((root / 'evidence/run.json').read_text())
model = trusted_load(root / 'evidence/approved-model.json', report['artifact_sha256'])
print(predict(model, {'schema': 'items-v1', 'item_count': 5}))
```

Save this optional block as `projects/production-gate/try_prediction.py` and run `python projects/production-gate/try_prediction.py` from the repository root. The import finds `gate.py` beside the saved file. `Path` locates that same folder even when you run from a different working directory.

The pilot deliberately passes negative, Boolean and non-finite inputs, a request with an unknown schema, an incompatible artifact version and an incorrect digest. Each check must reject its input. It then loads the approved file and verifies that the five-item prediction recovers. Read the actual messages and timing in [the run record](evidence/run.json). A missing-file traceback usually means the initial pilot command has yet to create its evidence folder. Run that command first.

The digest is calculated from this local training run. In a deployed service the approved digest needs a protected deployment manifest. A digest copied from an untrusted replacement cannot establish who approved a model. This exercise stores numeric JSON parameters and never deserializes executable Python objects. Scikit-learn documents why pickle-based model files require trusted origins and matching environments. [Model persistence](https://scikit-learn.org/1.6/model_persistence.html)

The same fitted preprocessing must serve later requests. Learning a fresh replacement value from inference input would change the pipeline. Scikit-learn recommends keeping fitting inside the training boundary and using pipelines to apply transformations consistently. [Common pitfalls](https://scikit-learn.org/1.6/common_pitfalls.html)

<a id="practical-quiz-production-gate"></a>
## Practical quiz

Before opening the answer, run a prediction for 6 items. Produce a probability, the review decision and model version. Then predict with -2 and explain the error in one sentence. Finally run the valid 6-item command again to prove recovery. A correct submission gives a higher probability for 6 than for 5, a review decision of true and an explicit rejection of -2.

<details><summary>Optional hint</summary>

Change only the number after `--item-count`. Compare the first field of each result. A negative item count violates the input contract.

</details>

[Worked answer and retry](solution.md)

You are ready when your valid request succeeds after the failed request and you can explain why recovery does not involve retraining. If you need help, revisit the paragraph describing the deliberate failures, then try the fresh case in the answer page. Continue to the course path from [the course home](../../README.md).

This completes the small D.1 technical gate. HTTP transport, delayed labels, a real rollback drill and both complete capstones require further work. The 1,000-request timing records an in-process loop on this machine and provides no claim about API latency or production capacity.


## Connection to the shared call project

Use later customers for final evidence, compare the simple baseline and test user-visible errors before making a release recommendation. This project remains a local learning demo.

From the course folder, run `python projects/pre-call/course_cases.py compare`. [Experiment code](../pre-call/course_cases.py) · [Setup, data and client walkthrough](../pre-call/lesson.md)
