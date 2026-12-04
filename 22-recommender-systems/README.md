<!-- node-id: 22; role: chapter -->
# Recommender systems
<!-- learning-navigation: start 22 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 1 of 9 in this chapter**
> 📍 Course step 375 of 579 · Current chapter overview 22
>
> **[Next → 22.1 Distinguish a missing interaction from a rejection](01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)**
>
> [← Previous · 21.6 Preserve preprocessing through deployment](../21-computer-vision-cv/06-deployment/README.md#preserve-preprocessing-through-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 22 top -->

> [!NOTE]
> Which items can you recommend, and what feedback do you actually observe? Complete the split, evaluation and representation lessons before this specialization. You will build a popularity baseline, inspect content and embedding scores, separate retrieval from ranking and evaluate a policy on declared exposure pairs. Estimated study time is three to five hours including fresh tasks.

## Fix the temporal and exposure contract

The original synthetic training history contains five positive interactions before day five: U1 chose A and B, U2 chose A and C, and U3 chose B. Fit popularity from those events only, giving A=2, B=2 and C=1. A missing interaction remains unobserved, with no negative label inferred from the absence of an event.

At prediction time on day eight, catalog items A, B, C and E are available. D became unavailable on day seven. New item E arrived on day six and has no training interactions. Exclude items already consumed under this task's policy. The controlled evaluation records two exposed eligible items per user. U1's pair is C/E, U5's is A/C and U2's is B/E. U5 is a cold-start user. Outcomes available after exposure identify E, A and B respectively as the one positive in each audited pair.

The evaluation candidate set is the complete labeled pair logged for each user. No additional unobserved item is sampled as a negative. This makes the reported offline relevance conditional on that exposure policy. It does not identify utility over every catalog item or the effect of showing a different item. A final online or temporal test is reserved outside these examples. Clicks represent the declared event, and longer-term satisfaction needs a separate outcome contract.

## Lessons

1. [Feedback and sparsity](01-fundamentals/README.md)
2. [Popularity, content and collaboration](02-classical-approaches/README.md)
3. [Two-tower and neural interfaces](03-deep-learning-for-recommendations/README.md)
4. [Retrieval](04-candidate-retrieval-and-vector-search/README.md)
5. [Learning to rank](05-learning-to-rank/README.md)
6. [Metrics](06-evaluation/README.md)
7. [Exposure-aware policy evaluation](06-evaluation/01-audit-an-exposure-aware-popularity-policy.md)
8. [Exploration and multiple objectives](07-advanced-topics-optional/README.md)

## Read metrics as separate observations

Run `python 22-recommender-systems/check_answers.py` from the course folder with NumPy 2.2.3 installed. The binary-relevance metric fixture [0,1,1] gives Precision@2=0.5, Recall@2=0.5, reciprocal rank=0.5 and truncated AP@2=0.25 when AP divides by all two relevant items. NDCG@2 is about 0.386853. Query averages must state their aggregation rule. With no relevant candidate, this implementation reports recall, AP and NDCG as undefined and reciprocal rank zero.

Coverage is the distinct recommended catalog fraction. Diversity can be a mean pairwise feature distance. Novelty can be negative log training popularity. For two recommended items A and B from four available items, coverage is 0.5; their orthogonal feature vectors have cosine distance one. Both have training popularity 2/5, giving novelty about 1.321928 bits per item. A separate declared serendipity convention counts useful recommendations outside the expected content profile: if A was expected and B was unexpectedly relevant, the rate is one of two. These definitions are project choices and do not estimate online causal benefit.

The [metric-check report](metric-checks.json) records the exact calculations and fresh-case assertions. Precision, retrieval recall and population utility have different denominators. A reranker cannot repair a relevant item lost during candidate retrieval.

## Chapter checkpoint

Declare the prediction cutoff, eligible catalog, seen-item policy, observed-feedback mask and tie rule. Fit a training-only baseline. Evaluate the same candidate sets for every compared ranker and report user/item cold-start slices with counts. Separate retrieval quality, offline relevance and online utility. Explain one exposure limitation before proposing a randomized evaluation. Retry with a new eligible-item or user-history case without using future feedback to fit its score.

[Sources](sources.md) ? [Verification and scope](review.md) ? [Course home](../README.md)
<!-- learning-navigation: start 22 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 1 of 9 in this chapter**
> 📍 Course step 375 of 579 · Current chapter overview 22
>
> **[Next → 22.1 Distinguish a missing interaction from a rejection](01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)**
>
> [← Previous · 21.6 Preserve preprocessing through deployment](../21-computer-vision-cv/06-deployment/README.md#preserve-preprocessing-through-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 22 bottom -->
