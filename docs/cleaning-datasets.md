# Cleaning fixture inventory

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

All CSV files in data/cleaning are small synthetic teaching records specified in curriculum 3.1 or original importer practice cases. No real person or production record appears. Their use is permitted as part of this generated course. Python examples need no download, credential or paid service.

train-orders.csv and evaluation-orders.csv are the immutable order fixture. Train the replacement on the first file only. The later file never changes the replacement. stock-train.csv and stock-later.csv are the separate transfer fixture with warehouse and quantity fields. import-records.csv declares each format with its source field. All CSV files use UTF-8 and a header. Identifiers remain text. Blank counts require the saved training replacement. Blank amounts in the importer remain missing.

Raw row checks are deterministic. The replacement is learned after deterministic validation on training rows. These fixtures have no timestamps or entity dependencies suitable for a real deployment split. The pre-call capstone contract supplies those additional boundaries. Synthetic successes establish the exercise contract only.


## Connection to the shared call project

Reconcile the call table as a second check on the cleaning rules. Count accepted events, repeated deliveries and rejected inputs separately before computing a replacement or a rate.

From the course folder, run `python projects/pre-call/course_cases.py intake`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
