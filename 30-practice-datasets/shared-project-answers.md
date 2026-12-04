# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-30"></a>

## 30 · Practice Datasets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which facts would you document before deciding to use a named dataset? | A dataset name rarely tells you what one row means. Write the prediction time, units and target before opening a model library. |
| Practice | Before using a new dataset with the call project, what three definitions must agree for a meaningful comparison? | Check the unit of observation, information available at decision time, and target and outcome window. A matching column name alone does not establish comparability. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

[Return to the lesson](README.md#practice-datasets)

<a id="answer-30-1"></a>

## 30.1 · How to Use These Datasets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does one row mean in the call dataset and why check that in a new dataset? | One call row represents one pre-contact opportunity. A single customer can have several opportunities; a model evaluated on new customers must keep them together. |
| Practice | A practice file has three rows but one repeated customer ID throughout. What two counts should its description give? | Report three records and one distinct customer. Row-level and customer-level evaluation answer different questions. |

**Interpretation.** Read a dataset card alongside a few raw rows. Use the call file's count, category and delayed target as a checklist for another dataset.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-how-to-use-these-datasets/solutions/30-1.md).

[Return to the lesson](01-how-to-use-these-datasets/README.md#how-to-use-these-datasets)

<a id="answer-30-1-1"></a>

## 30.1.1 · Specify and Verify a Dataset Card

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you verify the prediction-time claim on a dataset card? | State when each label becomes available and which fields are available at prediction. Verify the statement against actual timestamps. |
| Practice | Draft the target and limitations fields of a dataset card for the shared synthetic calls. | The target is subscription within seven days of an opportunity. The rows are generated teaching data with repeated customers and delayed outcomes, so they cannot establish real-market performance. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-how-to-use-these-datasets/solutions/30-1-1.md).

[Return to the lesson](01-how-to-use-these-datasets/01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)

<a id="answer-30-2"></a>

## 30.2 · Tabular Classification Datasets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does the class labeled one mean here? | Tabular classification needs an agreed class definition. Here one means subscription within seven days of a particular opportunity. |
| Practice | For a constructed dataset with one positive among 100 cases, what accuracy and positive recall does an always-negative classifier obtain? | It is correct on 99/100 cases, giving 99% accuracy. It finds none of the positives, giving zero positive recall. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-tabular-classification-datasets/solutions/30-2.md).

[Return to the lesson](02-tabular-classification-datasets/README.md#tabular-classification-datasets)

<a id="answer-30-2-1"></a>

## 30.2.1 · Titanic Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why might two distinct rows need to be kept together in a passenger or call split? | Passenger records and call events have different observational units. Related records may still need to stay on the same side of a split. |
| Practice | In a passenger-outcome exercise, what should determine whether a field belongs in a pre-event prediction? | Check when the field became available relative to the stated decision. Exclude information collected only after the outcome, as with eventual duration in the call project. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-tabular-classification-datasets/solutions/30-2-1.md).

[Return to the lesson](02-tabular-classification-datasets/01-titanic-dataset.md#titanic-dataset)

<a id="answer-30-2-2"></a>

## 30.2.2 · UCI Adult Income Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why include denominators when comparing income-classification outcomes across groups? | An income category describes a particular dataset and population. Examine group denominators before comparing a classifier across people. |
| Practice | How would you avoid silently transferring an income-classification threshold to the subscription app? | Define the intended population, label, action and error costs for each task. Evaluate and choose thresholds separately using their own development data. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-tabular-classification-datasets/solutions/30-2-2.md).

[Return to the lesson](02-tabular-classification-datasets/02-uci-adult-income-dataset.md#uci-adult-income-dataset)

<a id="answer-30-2-3"></a>

## 30.2.3 · Bank Marketing Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why exclude call duration from the synthetic bank-marketing exercise? | The shared calls are generated locally. Like the bank-marketing teaching example, duration illustrates why a post-contact field cannot support a pre-contact prediction. |
| Practice | A marketing file includes the duration of a completed call. Why might it be unsuitable for a pre-call prediction despite its predictive value? | The operator cannot know eventual duration before calling. Retain it for an explicit leakage check or retrospective task rather than a pre-call feature. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-tabular-classification-datasets/solutions/30-2-3.md).

[Return to the lesson](02-tabular-classification-datasets/03-bank-marketing-dataset.md#bank-marketing-dataset)

<a id="answer-30-2-4"></a>

## 30.2.4 · Heart Disease Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why cannot a classroom decision threshold be transferred directly to a diagnostic task? | A diagnostic label and a seven-day subscription label lead to different error costs. The classroom probability cannot support a clinical conclusion. |
| Practice | A heart-disease practice model scores well on its held-out classroom data. What claim does that result support? | It describes the exercise’s labeled evaluation sample and metric. It does not establish suitability for clinical decisions or performance in another patient population. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-tabular-classification-datasets/solutions/30-2-4.md).

[Return to the lesson](02-tabular-classification-datasets/04-heart-disease-dataset.md#heart-disease-dataset)

<a id="answer-30-2-5"></a>

## 30.2.5 · Iris Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does a measured flower length differ from a channel indicator? | A flower measurement carries length units while a channel indicator takes values zero and one. Preserve the meaning of each feature axis. |
| Practice | A flower classifier can predict one of several species. How would its evaluation differ from measuring subscription probability error? | Inspect errors per species and the multiclass output contract. The call app instead predicts the chance of one binary outcome within a defined window. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-tabular-classification-datasets/solutions/30-2-5.md).

[Return to the lesson](02-tabular-classification-datasets/05-iris-dataset.md#iris-dataset)

<a id="answer-30-3"></a>

## 30.3 · Tabular Regression Datasets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What units would you expect from a continuous response versus a probability error? | A continuous response has units and a range. A binary subscription outcome instead makes squared error a measure of probability accuracy. |
| Practice | In a regression practice file, why record the target’s unit before interpreting an MAE of 5? | Five years, five currency units and five minutes have different meanings. MAE inherits the unit of the target. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-tabular-regression-datasets/solutions/30-3.md).

[Return to the lesson](03-tabular-regression-datasets/README.md#tabular-regression-datasets)

<a id="answer-30-3-1"></a>

## 30.3.1 · Salary and Experience Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why document raw units even when a regressor uses standardized inputs? | Salary and experience are measured on different axes. In the shared model, standardization applies to a contact count and preserves its declared raw unit. |
| Practice | Two salary records list 50,000, one yearly and one monthly. Can an experience regression combine them directly? | Normalize currency and pay period first and document the conversion. Otherwise identical numbers describe different targets. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-tabular-regression-datasets/solutions/30-3-1.md).

[Return to the lesson](03-tabular-regression-datasets/01-salary-and-experience-dataset.md#salary-and-experience-dataset)

<a id="answer-30-3-2"></a>

## 30.3.2 · House Prices Dataset (Ames, Iowa)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When would a random row split misrepresent a housing evaluation? | House measurements from related places or periods may require grouped evaluation. Repeated customer calls provide an analogous dependency to inspect. |
| Practice | A house sale’s closing price is the target. What timing question applies to features recorded during closing? | Determine whether each feature would be available at the intended valuation date. A post-decision measurement can inflate retrospective accuracy. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-tabular-regression-datasets/solutions/30-3-2.md).

[Return to the lesson](03-tabular-regression-datasets/02-house-prices-dataset-ames-iowa.md#house-prices-dataset-ames-iowa)

<a id="answer-30-3-3"></a>

## 30.3.3 · Boston Housing Dataset (Deprecated) → California Housing

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What must you revisit when replacing an older housing benchmark? | Changing housing datasets changes provenance, population and target. Record those changes before comparing results with a prior benchmark. |
| Practice | If you replace a housing dataset with another benchmark, may you interpret a lower error as an improvement of the same model? | Only after establishing comparable targets, units, populations and splits. A benchmark substitution changes what the error measures. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-tabular-regression-datasets/solutions/30-3-3.md).

[Return to the lesson](03-tabular-regression-datasets/03-boston-housing-dataset-deprecated-california-housing.md#boston-housing-dataset-deprecated-california-housing)

<a id="answer-30-3-4"></a>

## 30.3.4 · Wine Quality Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What information does an ordered quality rating carry beyond a binary flag? | A quality rating has ordered levels. The call project's binary event requires only two distinct outcomes and a defined horizon. |
| Practice | For an ordered quality rating, when might a difference of two rating levels matter more than a simple wrong-class count? | When the decision penalizes larger ranking errors. Declare how rating distances are interpreted before treating the target as continuous. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-tabular-regression-datasets/solutions/30-3-4.md).

[Return to the lesson](03-tabular-regression-datasets/04-wine-quality-dataset.md#wine-quality-dataset)

<a id="answer-30-4"></a>

## 30.4 · Image Datasets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What data and labels are required before trying an image dataset? | An image record must point to pixels and a label. A call record supplies fields rather than an image array. |
| Practice | An image split contains altered copies of one original in training and testing. What should the partition group together? | Keep the original and its derived versions together. Evaluate on independent source images when claiming generalization to new images. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-image-datasets/solutions/30-4.md).

[Return to the lesson](04-image-datasets/README.md#image-datasets)

<a id="answer-30-4-1"></a>

## 30.4.1 · MNIST Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do adjacent digit pixels have a relationship that adjacent tabular fields may lack? | Digit pixels occupy a spatial grid. Laying channel and count side by side in an array does not give them spatial locality. |
| Practice | A digit image is flattened into a vector. Which ordering information must training and inference share? | Image shape, pixel ordering, orientation and intensity scale. A different flattening convention feeds values to the wrong fitted positions. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-image-datasets/solutions/30-4-1.md).

[Return to the lesson](04-image-datasets/01-mnist-dataset.md#mnist-dataset)

<a id="answer-30-4-2"></a>

## 30.4.2 · Fashion-MNIST

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What categorical mapping needs to remain fixed for new examples? | Fashion classes name distinct items. Keep the mapping from category name to training label fixed, just as this project preserves channel order. |
| Practice | A clothing classifier and a digit classifier both accept equal-size grayscale images. Could their predicted class IDs be displayed with the same labels? | Only if their label vocabularies actually match. Store each model’s class mapping with its artifact. Equal shapes do not imply equal meanings. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-image-datasets/solutions/30-4-2.md).

[Return to the lesson](04-image-datasets/02-fashion-mnist.md#fashion-mnist)

<a id="answer-30-5"></a>

## 30.5 · Unsupervised Learning Datasets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What can you measure about inputs after hiding all outcomes? | Begin unsupervised work by hiding the target. Then describe exactly what distances or similarities between observations mean. |
| Practice | A practice dataset lacks outcome labels. How could you evaluate a grouping besides measuring agreement with classes? | Assess stability, separation under the chosen distance, and whether the grouping supports its intended use. Document limitations of any internal score. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-unsupervised-learning-datasets/solutions/30-5.md).

[Return to the lesson](05-unsupervised-learning-datasets/README.md#unsupervised-learning-datasets)

<a id="answer-30-5-1"></a>

## 30.5.1 · Customer Segmentation Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a contact-based cluster alone establish a difference in subscriptions? | A cluster of customers with similar contacts may be useful for exploration. Verify any claimed difference in subscriptions on labeled held-out calls. |
| Practice | A segmentation labels one group “loyal” solely from a cluster number. What should you inspect before using that name? | Inspect the group’s actual features, stability and independent evidence about loyalty. Cluster IDs are arbitrary and have no built-in business meaning. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-unsupervised-learning-datasets/solutions/30-5-1.md).

[Return to the lesson](05-unsupervised-learning-datasets/01-customer-segmentation-dataset.md#customer-segmentation-dataset)

<a id="answer-30-6"></a>

## 30.6 · Data Cleaning Practice Datasets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you account for deliberate damage in a cleaning dataset? | Start with a raw file and reconcile each cleaning decision. This makes deliberate damage in a teaching dataset observable. |
| Practice | A cleaning practice file has known blanks and repeated identifiers. What should a reproducible result contain besides a cleaned CSV? | Provide the source identity, rules, fitted replacements, and an audit linking accepted, duplicate and rejected rows to the originals. |

**Project check.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-data-cleaning-practice-datasets/solutions/30-6.md).

[Return to the lesson](06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets)

<a id="answer-30-6-1"></a>

## 30.6.1 · Google Play Store Apps Dataset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why check for missing values before turning strings into numbers? | Distinguish an absent value from a recorded zero before converting either app-store fields or contact counts to numbers. |
| Practice | An app-store practice field contains the text “1,000+” installs. Is converting it directly to the exact count 1,000 justified? | First check the source meaning. If it is a lower-bound band, preserve that qualifier or use a defined band encoding. An exact integer would overstate what was observed. |

**Project check.** The output includes `stored_replacement` = `3.0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-data-cleaning-practice-datasets/solutions/30-6-1.md).

[Return to the lesson](06-data-cleaning-practice-datasets/01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)

<a id="answer-30-7"></a>

## 30.7 · Additional Datasets by Domain

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which facts should be checked when a dataset is transferred to a different application? | For each new domain check row identity, units, collection time, target and permission to use the data. A familiar column name alone establishes none of them. |
| Practice | Before substituting an audio or text dataset for the call table, what does the client contract need to specify? | Define the permitted input type, representation, units or encoding, output meaning and validation. The existing two-field tabular contract cannot carry those observations. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-additional-datasets-by-domain/solutions/30-7.md).

[Return to the lesson](07-additional-datasets-by-domain/README.md#additional-datasets-by-domain)
