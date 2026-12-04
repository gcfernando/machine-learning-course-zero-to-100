# 🎨 Read and reproduce the course figures

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

> [!TIP]
> **Open a figure at full size** from the lesson, zoom in on a label, and use your reader’s Back command to return to the same place.

## 📐 What stays consistent

All 562 published teaching images are PNGs on a **2,240 × 1,800 pixel** canvas. A clear margin separates the figure from the edge. Inside the frame, bars still use a common scale, number lines show positions, and flow diagrams show the order of steps. For a graph, start with the axis labels and units. For a diagram, start with its labeled inputs.

## 🐍 Try the plotting lesson

The [Chapter 01 visualization lesson](../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/03-visualization-libraries.md) saves a plot from two van counts. Compare these published files after you have tried the exercise.

| Use | Framed image |
|---|---|
| Inspect the worked example | [Van parcel counts](../assets/figures/outputs/van-parcels.png) |
| Check the practice case | [Practice plot](../assets/figures/outputs/quiz-van-parcels.png) |
| Check the fresh retry | [Retry plot](../assets/figures/outputs/retry-van-parcels.png) |
| Explore the plotting extension | [Seaborn count plot](../assets/figures/outputs/chapter-one/seaborn-counts.png) |

The lesson programs and notebooks save their scientific outputs at the paths printed in their examples. The Markdown pages show the uniformly framed editions under `assets/figures/`. From an extracted course with the [verification dependencies](verify.md), run `python tools/publish_course_figures.py` to rebuild those editions from the course fixtures. Run `python tools/check_published_figures.py --replay-scientific` to check the frame geometry and the two rearranged multipanel charts.

[🛤️ Return to the main route](course-route.md) · [🏠 Course home](../README.md)


## Connection to the shared call project

The observed-inputs heatmap places a written count in every cell, so an empty combination is visible even without color. The script for this chart and the candidate comparison is projects/pre-call/course_case_figures.py.

From the course folder, run `python projects/pre-call/course_cases.py support`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
