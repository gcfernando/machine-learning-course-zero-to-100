# 📚 Choose a dataset and verify its contract

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / References and provenance</strong></p>

<!-- reader-cue: sources -->

> [!NOTE]
> 🟦 📚 **Source record.** Use each reference with its stated claim, version and review limits. A linked source and a tested local example provide different kinds of evidence.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

The [original dataset map](../docs/original-notes.md) lists thirteen categories. This table identifies what the course actually distributes or reads for each. The small synthetic examples are original exercises. For third-party data, record the source, specific file, retrieval date, content digest and applicable reuse terms when obtaining your own copy.

| Dataset family | What runs on the core path | Acquisition or interpretation boundary |
|---|---|---|
| Salary and experience | Fictional salary values and a linear rule | The original category names a problem, without fixing one licensed source file. State the currency, period and sampling population for a replacement. |
| Titanic | Fictional ticket groups and group-disjoint splitting | A historical competition snapshot requires its own access terms and train/test contract. [Competition](https://www.kaggle.com/competitions/titanic) |
| Ames house prices | Synthetic prices and errors by neighborhood | Use sale-time features and record which version of Ames data you acquired. [De Cock's dataset paper](https://jse.amstat.org/v19n3/decock.pdf) |
| Iris | Actual bundled scikit-learn data, frozen split and fitted classifier | The lab uses four measurements in centimetres and holds out 45 flowers. [Lab](iris.py) · [UCI source](https://archive.ics.uci.edu/dataset/53/iris) |
| Adult Income | Invented aggregate counts for subgroup sensitivity | Disclose population and weighting assumptions when using the external census-derived dataset. [UCI source](https://archive.ics.uci.edu/dataset/2/adult) |
| Wine Quality | Original ordinal rating example | Record red or white wine subset and scoring choice. [UCI source](https://archive.ics.uci.edu/dataset/186/wine+quality) |
| Boston Housing replacement | California Housing target-unit exercise | Use the geographic unit and target scale declared by the replacement dataset. [Loader and description](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html) |
| MNIST | Original pixel and reshape examples | Record the image split and source version when using the full digit data. Never augment before splitting. [TorchVision dataset interface](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.MNIST.html) |
| Customer segmentation | Original spending and visit-count fixture | The exercise needs no customer records. A transactional extension must define returns and the as-of date of recency, frequency and monetary features. [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail) |
| Bank Marketing | Synthetic four-cohort capstone plus an optional audit of the actual public CSV | Distinguish the two released schemas. The source audit below reads the original file with `balance`. [UCI source](https://archive.ics.uci.edu/dataset/222/bank+marketing) |
| Heart Disease | Fictional aggregate classification counts | Select and document the site, target coding, missingness and unit of observation before any external use. [UCI source](https://archive.ics.uci.edu/dataset/45/heart+disease) |
| Fashion-MNIST | Original three-class confusion row | The real clothing dataset has ten classes. Retain the supplied train/test boundary. [Publisher and license](https://github.com/zalandoresearch/fashion-mnist) |
| Google Play Store apps | Original install-count strings with lower-bound flags | A third-party scrape can change over time. Identify its snapshot, field definitions and rights before redistribution. The core exercise needs no scraped records. |

## Inspect an actual Bank Marketing snapshot

From the course folder run the command below to opt into a network download, or pass `--archive PATH` with a local copy. No customer rows are stored in the course.

```console
python 30-practice-datasets/bank_source.py --download
```

The checked member `bank.zip/bank-full.csv` contains **45,211 rows**, including **5,289** positive outcomes and **13,020** rows with the literal contact value `unknown`. Its columns include `balance`, `duration` and the target `y`. The two archive and CSV fingerprints identify the exact bytes inspected. [Source audit result](bank-source-report.json) · [Audit program](bank_source.py)

**Exercise.** Could this CSV alone prove that all test customers are unseen? Would call duration be usable at a pre-call cutoff?

**Worked solution.** Inspect the recorded column list. There is no stable customer ID, so row separation cannot establish customer disjointness. Duration describes the call after it has taken place. Exclude it and check the availability of the other campaign fields at the chosen decision time. The course's synthetic capstone supplies explicit identities and timestamps to test the stronger split contract.


## Connection to the shared call project

The shared project has a local deterministic generator. Its documented raw rows, synthetic label rule, deliberately malformed records and seven-day target make its provenance inspectable without downloading another dataset.

From the course folder, run `python projects/pre-call/course_cases.py metadata`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
