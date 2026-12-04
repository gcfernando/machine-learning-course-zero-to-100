# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-22"></a>

## 22 · Recommender systems

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can't the two observed channels reveal what would have happened under every alternative? | Imagine choosing a channel for a customer. The table shows channels that were recorded, without outcomes for channels never tried. |
| Practice | A customer never saw an item. Should the recommendation table record that missing interaction as rejection? | Keep exposure and feedback distinct. A missing interaction may mean the item was never offered. |

**Project check.** The output includes `count1_phone` = `0`.

[Return to the lesson](README.md#recommender-systems)

<a id="answer-22-1"></a>

## 22.1 · Distinguish a missing interaction from a rejection

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does the empty phone/count-one cell actually tell you? | Zero recorded phone events at count one means missing evidence. Treating every unshown option as a rejection changes the learning problem. |
| Practice | One displayed item was explicitly declined and another was never displayed. What extra field would distinguish those histories? | Record whether and when the item was exposed, alongside the response. A blank response without exposure information is ambiguous. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-fundamentals/solutions/22.1.md).

[Return to the lesson](01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)

<a id="answer-22-2"></a>

## 22.2 · Compare a popularity score and content similarity

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can popularity and success after exposure favor different options? | An item can appear frequently because the policy exposed it often. Estimate success conditional on being shown with the number of exposures as denominator. |
| Practice | A new item has no interaction history but has descriptive features. Which baseline can still compare it with liked items? | Content similarity can use its features. A historical popularity count starts with no direct evidence for that item. |

**Interpretation.** A popularity count can rank frequently seen options. Success conditional on exposure is a separate quantity with a different denominator.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-classical-approaches/solutions/22.2.md).

[Return to the lesson](02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity)

<a id="answer-22-3"></a>

## 22.3 · Inspect a two-tower retrieval score

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What representations are required on the two sides of a two-tower score? | A two-tower score requires both a user representation and an item representation. The channel indicator alone does not identify personalized relevance. |
| Practice | In a two-tower miniature, user vector (1, 2) is compared with items (2, 0) and (0, 2) by dot product. Which ranks first? | The scores are 2 and 4, respectively. The second item ranks first under this score and these embeddings. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-deep-learning-for-recommendations/solutions/22.3.md).

[Return to the lesson](03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)

<a id="answer-22-4"></a>

## 22.4 · Measure what candidate generation leaves out

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What happens when the only relevant candidate never reaches the ranking stage? | Inspect the candidate set before ranking it. A correct option omitted by retrieval can never appear at the top after re-ranking. |
| Practice | A relevant item was never retrieved as a candidate. Can a perfect second-stage ranker put it first? | No. It can only reorder retrieved items. Measure candidate recall before attributing the miss to ranking. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-candidate-retrieval-and-vector-search/solutions/22.4.md).

[Return to the lesson](04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)

<a id="answer-22-5"></a>

## 22.5 · State whether the objective scores items or orders

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does scoring an individual opportunity differ from scoring an ordering? | A probability estimate for one call is a pointwise score. Comparing two entire lists requires an objective defined over ordering. |
| Practice | A score predicts whether one item is clicked. Is that enough to evaluate the usefulness of a whole ordered list? | Specify the list objective, including position, relevance and any diversity constraint. Separate item predictions do not determine the quality of their ordering. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-learning-to-rank/solutions/22.5.md).

[Return to the lesson](05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)

<a id="answer-22-6"></a>

## 22.6 · Read a ranking metric with its denominator

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What reference information would make a ranking score meaningful? | A ranking metric needs a candidate set and relevance judgments. Here we observe outcomes only for the recorded channel. |
| Practice | A top-three list contains two relevant items, and five items in the catalog are relevant. Find precision@3 and recall@3. | Precision@3 is 2/3. Recall@3 is 2/5. The denominators describe different aspects of retrieval. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-evaluation/solutions/22.6.md).

[Return to the lesson](06-evaluation/README.md#read-a-ranking-metric-with-its-denominator)

<a id="answer-22-6-1"></a>

## 22.6.1 · Audit an exposure-aware popularity policy

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why inspect exposures alongside totals in a popularity audit? | Count exposure to each channel before treating raw subscription totals as a popularity policy's performance. |
| Practice | Item A has 20 clicks from 100 displays and B has 10 clicks from 20 displays. Which wins on clicks and on clicks per display? | A has more clicks. B has the larger observed rate, 50% versus 20%. Exposure and position can still bias either comparison. |

**Project check.** The output includes `positive_given_email` = `0.3125`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-evaluation/solutions/22.6.1.md).

[Return to the lesson](06-evaluation/01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)

<a id="answer-22-7"></a>

## 22.7 · Declare an exploration probability

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which number would have to be logged when exploring an alternative channel? | An exploration probability has to be logged when selecting a channel. It cannot be recovered from one unobserved action's zero row count. |
| Practice | A logging policy never displays one item. What problem does its zero exposure probability create for offline comparison? | There is no observed feedback for that action under the policy. Weighting cannot reconstruct outcomes for actions with zero logging probability. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-advanced-topics-optional/solutions/22.7.md).

[Return to the lesson](07-advanced-topics-optional/README.md#declare-an-exploration-probability)
