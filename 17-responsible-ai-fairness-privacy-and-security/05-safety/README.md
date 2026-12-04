<!-- node-id: 17.5; role: topic -->
# Plan abstention, robustness and resource evidence
<!-- learning-navigation: start 17.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 11 of 11 in this chapter**
> 📍 Course step 316 of 579 · Current lesson 17.5
>
> **[Next → 18 Deep learning](../../18-deep-learning/README.md#deep-learning)**
>
> [← Previous · 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-5)

<!-- learning-navigation: end 17.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

When should a system defer? A model can route scores near .5 to human review. Report automated coverage,errors among automated decisions,remaining review queue and final resolved outcomes. Capacity matters: sending every difficult case to an unavailable reviewer does not resolve it. Distribution shift and input noise call for investigation; a drift alarm alone cannot establish performance loss.

Use safety evaluations and red-team scenarios matched to concrete intended uses and harms. Record failures,repair and regression checks. Estimate energy using measured power and elapsed hours; carbon depends on a stated emissions factor and location/time uncertainty. Include training,inference and measurement boundaries. A small desktop estimate is an educational calculation whose factor is fictional.

![Scores.1,.45,.55,.9. Automate outside[.3,.7]. Coverage2/4. Energy.2kWh; emissions.08kg.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/05-safety/figures/17.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.5.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/05-safety/examples/17.5.py`.

```python
scores = [.1,.45,.55,.9]
automated = [s for s in scores if s<.3 or s>.7]
print("automated",len(automated),"of",len(scores))
power_watts, hours, factor = 100.,2.,.4
energy_kwh = power_watts/1000*hours
print(energy_kwh,energy_kwh*factor)
```

Expected output

```text
automated 2 of 4
0.2 0.08000000000000002
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-5"></a>

## Practical quiz

> [!TIP]
> Use power50W for three hours with the same illustrative factor. Report energy and estimated emissions. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.5.md) · [Fresh retry](practice/17.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 17.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 11 of 11 in this chapter**
> 📍 Course step 316 of 579 · Current lesson 17.5
>
> **[Next → 18 Deep learning](../../18-deep-learning/README.md#deep-learning)**
>
> [← Previous · 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-5)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/05-safety/figures/17.5.png)

<!-- learning-navigation: end 17.5 bottom -->
