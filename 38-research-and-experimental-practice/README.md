<!-- node-id: 38; role: chapter -->
# Research and Experimental Practice
<!-- learning-navigation: start 38 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 1 of 9 in this chapter**
> 📍 Course step 549 of 579 · Current chapter overview 38
>
> **[Next → 38.1 Read and Plan](01-read-and-plan/README.md#read-and-plan)**
>
> [← Previous · 37.2.1 Classify grouped recordings and score a transcript](../37-audio-and-speech-ml/02-audio-tasks/01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 38 top -->

> [!NOTE]
> Design an experiment another person could disagree with and rerun. Use fixed seeds, matched evaluation rows and an alternative explanation to make the claim testable.

- [38.1 Read and Plan](01-read-and-plan/README.md)
- [38.1.1 Turn a Claim Into a Replication Protocol](01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md)
- [38.2 Execute and Report](02-execute-and-report/README.md)
- [38.2.1 Run an Ablation and Write a Negative-Results Report](02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md)
- [38.3 Advanced Electives](03-advanced-electives/README.md)
- [38.3.1 Geospatial ML](03-advanced-electives/01-geospatial-ml.md)
- [38.3.2 Scientific ML](03-advanced-electives/02-scientific-ml.md)
- [38.3.3 Neuro-Symbolic ML](03-advanced-electives/03-neuro-symbolic-ml.md)

[Run the matched ablation and negative-result report](ablation.py).

![Each pair uses identical training and test rows. The added noise sensor increases average held-out mean squared error by about 0.020, with worse performance on four of eight seeds.](../assets/figures/38-research-and-experimental-practice/figures/ablation-by-seed.png)

Each pair uses identical training and test rows. The added noise sensor increases average held-out mean squared error by about 0.020, with worse performance on four of eight seeds. The plotted values come from [ablation.py](ablation.py).

## Sources and review

[Pineau et al., Improving Reproducibility in Machine Learning Research](https://www.jmlr.org/papers/v22/20-303.html).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)
<!-- learning-navigation: start 38 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 1 of 9 in this chapter**
> 📍 Course step 549 of 579 · Current chapter overview 38
>
> **[Next → 38.1 Read and Plan](01-read-and-plan/README.md#read-and-plan)**
>
> [← Previous · 37.2.1 Classify grouped recordings and score a transcript](../37-audio-and-speech-ml/02-audio-tasks/01-classify-grouped-recordings-and-score-a-transcript.md#classify-grouped-recordings-and-score-a-transcript)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 38 bottom -->
