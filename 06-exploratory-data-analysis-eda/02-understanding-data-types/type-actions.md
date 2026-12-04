# Types and possible actions

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** What observation would distinguish a genuinely missing count from zero? Use [the data in lesson 6.2.2](02-issues-and-preprocessing.md#lesson-6-2-2-step-4) and [its worked reasoning](02-issues-and-preprocessing.md#lesson-6-2-2-step-5) to make a prediction. After the lab, [trace the application response](02-issues-and-preprocessing.md#lesson-6-2-2-step-7) and [try the lesson exercise](02-issues-and-preprocessing.md#lesson-6-2-2-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

| Data Type | Example Values | Common Issues | Preprocessing Techniques |
|---|---|---|---|
| Numeric (int, float) | `42`, `3.14`, `-100`, `0.001` | Missing values, outliers, differing scales, skew | Imputation, outlier treatment, scaling or standardization, power/log transforms |
| Categorical (enum, labels) | `"Red"`, `"Blue"`, `"Yes"`, `"No"` | Inconsistent labels, rare categories, high cardinality | Label cleanup; one-hot encoding (nominal); ordinal encoding (ordered); target or frequency encoding (high cardinality) |
| Text (strings) | `"Hello"`, `"Data Science!"`, `"abc123"` | Special characters, case sensitivity, typos, encoding issues | Normalization, tokenization, TF-IDF, embeddings (see [Module 20](../../docs/reference/curriculum.md#20-natural-language-processing-nlp)) |
| Boolean (True/False) | `True`, `False`, `1`, `0`, `"Yes"`, `"No"` | Inconsistent representations, missing values | Standardize to 1/0; impute or add a missing-indicator |
| Large numbers (BigInt, long float) | `123456789012345`, `9.87654321e+10` | Heavy skew, precision and overflow issues, scale mismatch | Log transform, scaling, an appropriate `dtype` (int64/float64) |
| Datetime (timestamps, dates) | `"2024-02-10"`, `"10:30 AM"`, `1676025600` (Unix seconds) | Mixed formats, time zones, missing dates | Parse to `datetime`, normalize time zones, extract features (year, month, day, weekday, hour), cyclical encoding |
| Geospatial (lat/long, addresses) | `(37.7749, -122.4194)`, `"New York, USA"` | Irregular formats, missing data, invalid coordinates | Geocoding addresses to coordinates, distance features (haversine), spatial binning (geohash, H3) |
| Complex data (JSON, XML, dictionaries) | `{"name": "John", "age": 25}` | Nested structures, missing keys, schema changes | Flatten (`pandas.json_normalize`), extract relevant fields, validate the schema |
| Images (pixels, matrices) | `RGB(255, 0, 0)`, `[[0.1, 0.2], [0.3, 0.4]]` | Large size, varying resolution, lighting variation | Resize, normalize pixel values, augmentation, features from CNNs/ViTs or pre-trained embeddings |
| Audio (waves, spectrograms) | `.wav` file, `.mp3` file | Noise, varying length and sampling rate | Resampling, (log-)mel spectrograms, MFCC features, pre-trained audio embeddings |
| Video (frames, sequences) | `.mp4` file, sequence of images | Large storage, temporal dependencies | Frame sampling, per-frame CNN features with sequence models, 3D CNNs, video transformers |


Choose an action from its objective and input contract, and fit learned transformations inside training folds. Preserve the source record. [Return to lesson](02-issues-and-preprocessing.md)


## Connection to the shared call project

A count supports arithmetic on contact units. A channel string identifies a category. Replacing email and phone with ranks would create an ordering the data dictionary never supplied.

From the course folder, run `python projects/pre-call/course_cases.py category`. [Experiment code](../../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../../projects/pre-call/lesson.md)
