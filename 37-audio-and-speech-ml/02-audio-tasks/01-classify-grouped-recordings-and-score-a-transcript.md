<!-- node-id: 37.2.1; role: section -->
# Classify grouped recordings and score a transcript
<!-- learning-navigation: start 37.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 37 · 5 of 5 in this chapter**
> 📍 Course step 548 of 579 · Current lesson 37.2.1
>
> **[Next → 38 Research and Experimental Practice](../../38-research-and-experimental-practice/README.md#research-and-experimental-practice)**
>
> [← Previous · 37.2 Match the audio task to its outputs](README.md#match-the-audio-task-to-its-outputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-37-2-1)

<!-- learning-navigation: end 37.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can the classifier generalize to a new recording source? The CPU lab generates two tone classes in six recording groups,extracts a peak-frequency feature,fits a classifier on four groups and evaluates two unseen groups. A fixed-seed noise condition tests the same frozen model separately. Clips derived from one recording remain together. These synthetic sources are not human speakers.

For transcription,normalize case and whitespace according to a declared policy and align word sequences. Word error rate is substitutions plus deletions plus insertions divided by reference word count. Reference pack the red box and hypothesis pack red box differ by one deletion,so WER1/4=.25. Insertions can make WER exceed one. Empty-reference handling needs a convention. The companion code performs dynamic-programming alignment;the text fixture is an evaluation example without claiming an ASR run. Real speech transcription and generation need permitted audio and task-specific verification.

![Reference pack the red box. Hypothesis pack red box. Delete the:1edit. WER1/4=.25.](../../assets/figures/37-audio-and-speech-ml/02-audio-tasks/figures/37.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install numpy==2.2.3 scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/37.2.1.py), or save the following complete code at that path. Run `python 37-audio-and-speech-ml/02-audio-tasks/examples/37.2.1.py`.

```python
reference = "pack the red box".lower().split()
hypothesis = "pack red box".lower().split()
distance = [list(range(len(hypothesis)+1))]
for i, word in enumerate(reference,1):
    row = [i]
    for j, candidate in enumerate(hypothesis,1):
        row.append(min(distance[i-1][j]+1,row[j-1]+1,distance[i-1][j-1]+(word!=candidate)))
    distance.append(row)
print(distance[-1][-1],len(reference),distance[-1][-1]/len(reference))
```

Expected output

```text
1 4 0.25
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-37-2-1"></a>

## Practical quiz

> [!TIP]
> Use hypothesis pack the blue box. Identify the edit and WER. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/37.2.1.md) · [Fresh retry](practice/37.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Run the synthetic representation and grouped-classification lab](../evidence/audio_lab.py). From the course root run `python 37-audio-and-speech-ml/evidence/audio_lab.py`;inspect its [report](../evidence/audio-lab-report.json) and [figure](../../assets/figures/37-audio-and-speech-ml/evidence/audio-representations.png).

[Advanced practical application](../offline-recognition-lab.md). Decode a permitted speech recording locally andinspect word-level alignment errors.
<!-- learning-navigation: start 37.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 37 · 5 of 5 in this chapter**
> 📍 Course step 548 of 579 · Current lesson 37.2.1
>
> **[Next → 38 Research and Experimental Practice](../../38-research-and-experimental-practice/README.md#research-and-experimental-practice)**
>
> [← Previous · 37.2 Match the audio task to its outputs](README.md#match-the-audio-task-to-its-outputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-37) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-37-2-1)
> 🔎 [Open full-size figure](../../assets/figures/37-audio-and-speech-ml/02-audio-tasks/figures/37.2.1.png)

<!-- learning-navigation: end 37.2.1 bottom -->
