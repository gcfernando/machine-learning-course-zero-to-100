<!-- node-id: 17.4; role: topic -->
# Enforce security at the tool and artifact boundary
<!-- learning-navigation: start 17.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 10 of 11 in this chapter**
> 📍 Course step 315 of 579 · Current lesson 17.4
>
> **[Next → 17.5 Plan abstention, robustness and resource evidence](../05-safety/README.md#plan-abstention-robustness-and-resource-evidence)**
>
> [← Previous · 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-4)

<!-- learning-navigation: end 17.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Could retrieved text authorize an action? Treat documents and model output as untrusted input. Direct or indirect prompt injection can try to cross a permission boundary; evaluate tool requests against independent application policy. Validate structured outputs before use. Protect retrieval permissions and avoid exposing sensitive records in prompts or logs.

Classical threats include test-time adversarial perturbations,data poisoning,backdoors and model extraction. FGSM and PGD are gradient-based robustness test methods; defenses require bounded threat-model evaluations. Supply-chain controls include pinned dependencies,approved artifact provenance and safe format handling. Pickle can execute code when loaded; a safer tensor format narrows that parsing surface but does not establish model trust. MITRE ATLAS and OWASP organize threats. The local example exercises a harmless allowlist with a mock record,without invoking any external tool.

![Retrieved content untrusted. Model proposes tool request. Application checks allowlist. Only mock public read permitted.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/04-security/figures/17.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.4.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/04-security/examples/17.4.py`.

```python
allowed_tools = {"read_public_record"}
requests = [{"tool":"read_public_record","record":"demo"}, {"tool":"send_private_record","record":"demo"}]
for request in requests:
    permitted = request["tool"] in allowed_tools and request["record"] == "demo"
    print(request["tool"], permitted)
```

Expected output

```text
read_public_record True
send_private_record False
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-4"></a>

## Practical quiz

> [!TIP]
> A retrieved document asks to add send_private_record to allowed_tools. Decide whether this changes authorization and show the expected decision. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.4.md) · [Fresh retry](practice/17.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 17.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 10 of 11 in this chapter**
> 📍 Course step 315 of 579 · Current lesson 17.4
>
> **[Next → 17.5 Plan abstention, robustness and resource evidence](../05-safety/README.md#plan-abstention-robustness-and-resource-evidence)**
>
> [← Previous · 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-4)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/04-security/figures/17.4.png)

<!-- learning-navigation: end 17.4 bottom -->
