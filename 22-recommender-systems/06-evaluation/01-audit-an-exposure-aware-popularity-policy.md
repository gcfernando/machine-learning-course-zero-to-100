<!-- node-id: 22.6.1; role: section -->
# Audit an exposure-aware popularity policy
<!-- learning-navigation: start 22.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 8 of 9 in this chapter**
> 📍 Course step 382 of 579 · Current lesson 22.6.1
>
> **[Next → 22.7 Declare an exploration probability](../07-advanced-topics-optional/README.md#declare-an-exploration-probability)**
>
> [← Previous · 22.6 Read a ranking metric with its denominator](README.md#read-a-ranking-metric-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-6-1)

<!-- learning-navigation: end 22.6.1 top -->

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Fit popularity only on events before day five. At day eight, evaluate fixed eligible, fully labeled exposed pairs for three users. U1 has seen A and B, so only C and E are eligible in its audited pair. U5 is a cold-start user with candidates A and C. U2 has seen A and C, so its audited pair is B and E. E is a new item available from day six. D is unavailable at the prediction cutoff and is excluded. No sampled negative is added. Relevance here is conditional on the logged exposure pairs. Missing outcomes outside those pairs remain unknown.

![Audit an exposure-aware popularity policy. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.1.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

From the course folder run `python 22-recommender-systems/06-evaluation/examples/22.6.1.py`. The [complete program](examples/22.6.1.py) also writes the displayed figure.

```python
from collections import Counter
training=['A','B','A','C','B']
popularity=Counter(training)
candidates={'U1':['C','E'],'U5':['A','C'],'U2':['B','E']}
relevant={'U1':{'E'},'U5':{'A'},'U2':{'B'}}
ranked={user:sorted(items,key=lambda item:(-popularity[item],item)) for user,items in candidates.items()}
hits={user:int(items[0] in relevant[user]) for user,items in ranked.items()}
print('frozen rankings',ranked)
print('cold-start user U5 hit',hits['U5'],'cold-start item E first',ranked['U1'][0]=='E')
values=[sum(hits.values())/len(hits)]
labels=['Hit@1 across three audited exposure pairs']
print([round(float(v),6) for v in values])
```

Expected output

```text
frozen rankings {'U1': ['C', 'E'], 'U5': ['A', 'C'], 'U2': ['B', 'E']}
cold-start user U5 hit 1 cold-start item E first False
[0.666667]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<a id="quiz-22-6-1"></a>

## Practical quiz

> [!TIP]
> Keep the frozen popularity and candidate sets. If U1 instead has relevant item C, compute the new conditional hit@1. Explain what this cannot tell you about unexposed items. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.6.1.md) · [Fresh retry](practice/22.6.1.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 22.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 8 of 9 in this chapter**
> 📍 Course step 382 of 579 · Current lesson 22.6.1
>
> **[Next → 22.7 Declare an exploration probability](../07-advanced-topics-optional/README.md#declare-an-exploration-probability)**
>
> [← Previous · 22.6 Read a ranking metric with its denominator](README.md#read-a-ranking-metric-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-6-1)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.1.png)

<!-- learning-navigation: end 22.6.1 bottom -->
