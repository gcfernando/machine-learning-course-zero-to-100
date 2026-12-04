<!-- node-id: 5.2.5; role: section -->
# Minimize data and control its use
<!-- learning-navigation: start 5.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 13 of 16 in this chapter**
> 📍 Course step 89 of 579 · Current lesson 5.2.5
>
> **[Next → 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)**
>
> [← Previous · 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-5)

<!-- learning-navigation: end 5.2.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Does this model need a customer's name? A count-based delivery rule can use order ID, item count and a cutoff without exposing contact details. Keep contact information in the operational system and restrict who can connect it to modeling records. Replacing a direct identifier with a reversible token is pseudonymization. Anonymization requires addressing reidentification risk and cannot be established by dropping a name alone.

Document purpose, applicable legal basis, access, retention, deletion and reuse. Consent is one possible legal basis whose applicability depends on the processing. GDPR, HIPAA and CCPA/CPRA have different scopes, people and organizations covered. The EU AI Act adds requirements according to roles and uses. These are jurisdiction-specific legal frameworks whose applicability needs assessment for the actual project. The toy check below verifies a field allowlist only.

![Raw: order, count, name. Purpose: delivery risk. Allowlist order_id, items. Protected contact linkage separate.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.5.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.5.py`.

```python
record = {"order_id": "A", "items": 2, "name": "Fictional Customer"}
allowed = {"order_id", "items"}
model_row = {key: value for key,value in record.items() if key in allowed}
print(sorted(model_row))
assert "name" not in model_row
```

Expected output

```text
['items', 'order_id']
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-5"></a>

## Practical quiz

> [!TIP]
> Add fictional email and phone fields. Show the allowlisted model keys and describe the separate access record needed. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.5.md) · [Fresh retry](practice/5.2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 13 of 16 in this chapter**
> 📍 Course step 89 of 579 · Current lesson 5.2.5
>
> **[Next → 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)**
>
> [← Previous · 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-5)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.5.png)

<!-- learning-navigation: end 5.2.5 bottom -->
