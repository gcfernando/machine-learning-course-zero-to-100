<!-- node-id: 17.1; role: topic -->
# Record who is accountable and how decisions can be challenged
<!-- learning-navigation: start 17.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 2 of 11 in this chapter**
> 📍 Course step 307 of 579 · Current lesson 17.1
>
> **[Next → 17.2 Compare harms using an explicit decision policy](../02-fairness/README.md#compare-harms-using-an-explicit-decision-policy)**
>
> [← Previous · 17 Responsible AI: fairness, privacy and security](../README.md#responsible-ai-fairness-privacy-and-security)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-1)

<!-- learning-navigation: end 17.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Who can explain or reverse an automated refusal? Assign an accountable owner, document the intended use and limitations, and provide a route for review. A model card records training/evaluation context; a dataset datasheet records collection and population; a system card describes components, interactions and system-level risks. An impact assessment includes affected people and foreseeable harms.

NIST AI RMF organizes risk work around Govern,Map,Measure and Manage. ISO/IEC42001 describes an AI management-system standard; a checklist alone does not establish certification. GDPR rights and EU AI Act obligations depend on the system, processing and jurisdiction. Verify current official guidance for actual use. Human oversight requires authority, information,time and a tested escalation path. A named reviewer without a usable process provides little recourse.

![Automated case record. Named accountable owner. Appeal status open. Reviewer can correct the case.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/01-governance/figures/17.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.1.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/01-governance/examples/17.1.py`.

```python
case = {"id":"fictional-1","decision":"review","owner":"operations","appeal":"open"}
required = {"id","decision","owner","appeal"}
print(required <= case.keys())
print(case["owner"], case["appeal"])
assert case["owner"] and case["appeal"]
```

Expected output

```text
True
operations open
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Regulatory awareness.** Record what data the system uses, its purpose, retention period and decision audience. Route questions about applicable obligations to the responsible reviewer and document the answer for the deployment context.

**Computational sustainability.** A run drawing 0.2 kW on average for three hours uses 0.6 kWh. Compare energy per correctly processed case at the required quality. Carbon estimates additionally require a justified electricity-intensity factor.

<a id="quiz-17-1"></a>

## Practical quiz

> [!TIP]
> Remove the owner from a copy. Which check fails and what substantive review remains beyond field presence? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.1.md) · [Fresh retry](practice/17.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 17.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 2 of 11 in this chapter**
> 📍 Course step 307 of 579 · Current lesson 17.1
>
> **[Next → 17.2 Compare harms using an explicit decision policy](../02-fairness/README.md#compare-harms-using-an-explicit-decision-policy)**
>
> [← Previous · 17 Responsible AI: fairness, privacy and security](../README.md#responsible-ai-fairness-privacy-and-security)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-1)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/01-governance/figures/17.1.png)

<!-- learning-navigation: end 17.1 bottom -->
