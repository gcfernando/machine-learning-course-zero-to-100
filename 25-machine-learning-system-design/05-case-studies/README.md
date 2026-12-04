<!-- node-id: 25.5; role: topic -->
# Apply one design method to different use cases
<!-- learning-navigation: start 25.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 7 of 7 in this chapter**
> 📍 Course step 422 of 579 · Current lesson 25.5
>
> **[Next → 26 MLOps and Machine Learning Engineering](../../26-mlops-and-machine-learning-engineering/README.md#mlops-and-machine-learning-engineering)**
>
> [← Previous · 25.4.1 Calculate capacity and bound the queue](../04-service-requirements/01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-5)

<!-- learning-navigation: end 25.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

How does the architecture change with the decision? Recommendation feeds and search use retrieval plus ranking;ads CTR predicts a probability before an impression decision. Fraud systems face rare events,review capacity and delayed outcomes. Spam/moderation needs appeal paths and safety evaluation. ETA and demand forecasting require temporal backtests. Visual search couples embedding and index versions. RAG assistants add retrieval permissions,grounding and prompt-injection boundaries.

For each case,write the prediction cutoff,label horizon,action,baseline,metric and failure fallback. The tiny feed first retrieves three candidates,then applies a score and a category-diversity constraint. A different business objective could produce a different list. Evaluate exposure and feedback loops,not only the ranking score.

![Retrieved A.9books,B.8books,C.7food. Rank by score. One result per category. Final A,C.](../../assets/figures/25-machine-learning-system-design/05-case-studies/figures/25.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.5.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/05-case-studies/examples/25.5.py`.

```python
candidates = [("A",.9,"books"),("B",.8,"books"),("C",.7,"food")]
selected = []
seen_categories = set()
for item,score,category in sorted(candidates,key=lambda r:-r[1]):
    if category not in seen_categories:
        selected.append(item)
        seen_categories.add(category)
print(selected)
```

Expected output

```text
['A', 'C']
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-25-5"></a>

## Practical quiz

> [!TIP]
> Raise C score to.95. What list results under the same diversity policy? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.5.md) · [Fresh retry](practice/25.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 25.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 7 of 7 in this chapter**
> 📍 Course step 422 of 579 · Current lesson 25.5
>
> **[Next → 26 MLOps and Machine Learning Engineering](../../26-mlops-and-machine-learning-engineering/README.md#mlops-and-machine-learning-engineering)**
>
> [← Previous · 25.4.1 Calculate capacity and bound the queue](../04-service-requirements/01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-5)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/05-case-studies/figures/25.5.png)

<!-- learning-navigation: end 25.5 bottom -->
