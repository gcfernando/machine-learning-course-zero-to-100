<!-- node-id: 17.3; role: topic -->
# State the privacy mechanism and threat model
<!-- learning-navigation: start 17.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 9 of 11 in this chapter**
> 📍 Course step 314 of 579 · Current lesson 17.3
>
> **[Next → 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)**
>
> [← Previous · 17.2.5 Combine fairness evidence with recourse](../02-fairness/05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-3)

<!-- learning-navigation: end 17.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Could an output reveal a training participant? Membership inference asks whether a person participated. Model inversion attempts to infer sensitive input or training-data information. Model extraction attempts to copy a model or approximate its predictive behavior; an extracted model can then support additional attacks. Pseudonyms and synthetic records can still leak or allow reidentification. K-anonymity groups quasi-identifiers but does not by itself protect every sensitive inference.

Differential privacy bounds changes in output distributions between neighboring datasets. The definition needs adjacency,epsilon,and delta where applicable, plus composition accounting. In binary randomized response,report the true bit with probability .75 and the other bit with .25. The largest likelihood ratio is three, giving epsilon log3 for one report. DP-SGD clips per-example gradients and adds calibrated noise with an accountant. Federated learning needs additional protection for client updates. Secure aggregation,homomorphic encryption and multiparty computation address distinct visibility threats. Unlearning requires evidence about removal,not just deleting a raw row.

![Truthful probability.75. Opposite probability.25. Likelihood ratio3. One-release epsilon log3.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/03-privacy/figures/17.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.3.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/03-privacy/examples/17.3.py`.

```python
import math
truthful_probability = .75
ratio = truthful_probability/(1-truthful_probability)
epsilon = math.log(ratio)
print(ratio, round(epsilon,6))
print("two independent releases basic bound",round(2*epsilon,6))
```

Expected output

```text
3.0 1.098612
two independent releases basic bound 2.197225
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Pseudonymization.** Replacing a name with a stable customer ID still allows records to be linked. Keep the identity mapping separately and limit access. A dataset containing rare identifying attributes may remain identifiable.

<a id="quiz-17-3"></a>

## Practical quiz

> [!TIP]
> Use truthful probability two thirds. Compute epsilon and explain how repeated reports affect the bound. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.3.md) · [Fresh retry](practice/17.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections



[MITRE threat distinctions](https://github.com/mitre/advmlthreatmatrix/blob/master/pages/adversarial-ml-101.md) support the separate membership, inversion and extraction questions used in this lesson.
<!-- learning-navigation: start 17.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 9 of 11 in this chapter**
> 📍 Course step 314 of 579 · Current lesson 17.3
>
> **[Next → 17.4 Enforce security at the tool and artifact boundary](../04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)**
>
> [← Previous · 17.2.5 Combine fairness evidence with recourse](../02-fairness/05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-3)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/03-privacy/figures/17.3.png)

<!-- learning-navigation: end 17.3 bottom -->
