<!-- node-id: 7.1.3; role: section -->
# Choose a rule you can reuse tomorrow
<!-- learning-navigation: start 7.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 5 of 33 in this chapter**
> 📍 Course step 107 of 579 · Current lesson 7.1.3
>
> **[Next → 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)**
>
> [← Previous · 7.1.2 Why might values be absent?](02-understanding-missingness-mechanisms.md#why-might-values-be-absent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3)

<!-- learning-navigation: end 7.1.3 top -->

Freeze the partition before choosing replacements. Training counts 2, 4 and 9 have middle value 4. A later blank takes that saved value. A later observed count of 100 cannot retroactively change the median. Record the input scope and rule version in the artifact.

![Train: 2,4,9; Save: 4; Later: 4,100](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3.py`. [Open the script](examples/7-1-3.py).

```python
from statistics import median
replacement = median([2,4,9])
later = [None,100]
print([replacement if x is None else x for x in later])
```

Expected output

```text
[4, 100]
```



<a id="quiz-7-1-3"></a>

## Practical quiz

> [!TIP]
> Fit on 1, 5 and 7; apply to 90 and a blank. Which value may affect the saved number?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3.md) · [Fresh retry](practice/7-1-3.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)


<!-- learning-navigation: start 7.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 5 of 33 in this chapter**
> 📍 Course step 107 of 579 · Current lesson 7.1.3
>
> **[Next → 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)**
>
> [← Previous · 7.1.2 Why might values be absent?](02-understanding-missingness-mechanisms.md#why-might-values-be-absent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3.png)

<!-- learning-navigation: end 7.1.3 bottom -->
<!-- node-id: 7.1.3.1; role: subsection -->
## Count what complete-case deletion removes
<!-- learning-navigation: start 7.1.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 6 of 33 in this chapter**
> 📍 Course step 108 of 579 · Current lesson 7.1.3.1
>
> **[Next → 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)**
>
> [← Previous · 7.1.3 Choose a rule you can reuse tomorrow](#choose-a-rule-you-can-reuse-tomorrow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-1)

<!-- learning-navigation: end 7.1.3.1 top -->

An order record has two fields, price and distance. Dropping every row with either field absent keeps only one of three observations. If remote areas often lack distances, deletion changes which customers your estimate represents. Report retained counts by subgroup; consider whether a field with poor coverage is necessary.

![3 rows in; 1 complete; 2 removed](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-1.py`. [Open the script](examples/7-1-3-1.py).

```python
pairs = [(4,2),(5,None),(None,3)]
complete = [row for row in pairs if None not in row]
print(complete, len(complete))
```

Expected output

```text
[(4, 2)] 1
```



<a id="quiz-7-1-3-1"></a>

### Practical quiz

> [!TIP]
> Four rows have (2,1), (2,blank), (3,1), (blank,blank). How many remain?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-1.md) · [Fresh retry](practice/7-1-3-1.md)

Continue when you can give both the result and the reason for the action.


<!-- learning-navigation: start 7.1.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 6 of 33 in this chapter**
> 📍 Course step 108 of 579 · Current lesson 7.1.3.1
>
> **[Next → 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)**
>
> [← Previous · 7.1.3 Choose a rule you can reuse tomorrow](#choose-a-rule-you-can-reuse-tomorrow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-1.png)

<!-- learning-navigation: end 7.1.3.1 bottom -->
<!-- node-id: 7.1.3.2; role: subsection -->
## Fill a gap without looking into the future
<!-- learning-navigation: start 7.1.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 7 of 33 in this chapter**
> 📍 Course step 109 of 579 · Current lesson 7.1.3.2
>
> **[Next → 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)**
>
> [← Previous · 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-2)

<!-- learning-navigation: end 7.1.3.2 top -->

Minute zero has reading 10, minute one is blank, minute two has 16. At minute one only the earlier reading is known. Carrying 10 forward assumes persistence. Linear interpolation gives 13 and uses information available only after minute two. It can suit retrospective reconstruction. Set a maximum age for forward fills.

![Minute 0: 10; Minute 1: blank; Minute 2: 16](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-2.py`. [Open the script](examples/7-1-3-2.py).

```python
earlier, later = 10, 16
print('online',earlier)
print('retrospective',(earlier+later)/2)
```

Expected output

```text
online 10
retrospective 13.0
```



<a id="quiz-7-1-3-2"></a>

### Practical quiz

> [!TIP]
> The endpoints are 8 and 20 at equal spacing. Which estimate can be made at the middle timestamp?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-2.md) · [Fresh retry](practice/7-1-3-2.md)

Continue when you can give both the result and the reason for the action.


<!-- learning-navigation: start 7.1.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 7 of 33 in this chapter**
> 📍 Course step 109 of 579 · Current lesson 7.1.3.2
>
> **[Next → 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)**
>
> [← Previous · 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-2.png)

<!-- learning-navigation: end 7.1.3.2 bottom -->
<!-- node-id: 7.1.3.3; role: subsection -->
## Borrow information from a similar observation
<!-- learning-navigation: start 7.1.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 8 of 33 in this chapter**
> 📍 Course step 110 of 579 · Current lesson 7.1.3.3
>
> **[Next → 7.1.3.4 Distinguish observed and filled values](#distinguish-observed-and-filled-values)**
>
> [← Previous · 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-3)

<!-- learning-navigation: end 7.1.3.3 top -->

Training parcels with weights 1 and 4 kg have known costs of 3 and 9 units. A parcel weighing 3.5 kg has missing cost. A one-neighbor imputer picks the 4 kg training parcel because 0.5 kg is the smaller difference. Fit distance scaling inside training folds. An iterative imputer models each incomplete field from other fields. Multiple imputation repeats plausible fills and accounts for between-fill uncertainty in inference.

![Weight 1 → cost 3; Weight 4 → cost 9; Query 3.5 kg](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-3.py`. [Open the script](examples/7-1-3-3.py).

```python
training = [(1,3),(4,9)]
weight = 3.5
near = min(training,key=lambda row: abs(row[0]-weight))
print(near, near[1])
```

Expected output

```text
(4, 9) 9
```



<a id="quiz-7-1-3-3"></a>

### Practical quiz

> [!TIP]
> Apply the frozen one-neighbor rule to weight 1.8 kg. Explain your choice.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-3.md) · [Fresh retry](practice/7-1-3-3.md)

Continue when you can give both the result and the reason for the action.


<!-- learning-navigation: start 7.1.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 8 of 33 in this chapter**
> 📍 Course step 110 of 579 · Current lesson 7.1.3.3
>
> **[Next → 7.1.3.4 Distinguish observed and filled values](#distinguish-observed-and-filled-values)**
>
> [← Previous · 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-3.png)

<!-- learning-navigation: end 7.1.3.3 bottom -->
<!-- node-id: 7.1.3.4; role: subsection -->
## Distinguish observed and filled values
<!-- learning-navigation: start 7.1.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 9 of 33 in this chapter**
> 📍 Course step 111 of 579 · Current lesson 7.1.3.4
>
> **[Next → 7.2 Define one observation before deduplicating](../02-removing-duplicates/README.md#define-one-observation-before-deduplicating)**
>
> [← Previous · 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-4)

<!-- learning-navigation: end 7.1.3.4 top -->

A trained replacement of four makes a blank count and a recorded four look identical. An extra field can tell a model which happened. The flag must be available at prediction. Validate it on later conditions: a change to the collection form can reverse the pattern.

![4 → (4,0); blank → (4,1); 0 → (0,0)](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-4.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-4.py`. [Open the script](examples/7-1-3-4.py).

```python
for value in [4,None,0]:
    missing = value is None
    print(4 if missing else value, int(missing))
```

Expected output

```text
4 0
4 1
0 0
```



<a id="quiz-7-1-3-4"></a>

### Practical quiz

> [!TIP]
> Using replacement 7, encode 7, blank and 2.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-4.md) · [Fresh retry](practice/7-1-3-4.md)

Continue when you can give both the result and the reason for the action.
<!-- learning-navigation: start 7.1.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 9 of 33 in this chapter**
> 📍 Course step 111 of 579 · Current lesson 7.1.3.4
>
> **[Next → 7.2 Define one observation before deduplicating](../02-removing-duplicates/README.md#define-one-observation-before-deduplicating)**
>
> [← Previous · 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-4)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-4.png)

<!-- learning-navigation: end 7.1.3.4 bottom -->
