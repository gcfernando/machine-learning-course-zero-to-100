<!-- node-id: 33.5.1; role: section -->
# State assumptions in a proof
<!-- learning-navigation: start 33.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 13 of 13 in this chapter**
> 📍 Course step 516 of 579 · Current lesson 33.5.1
>
> **[Next → 34 Probabilistic ML and Uncertainty](../../34-probabilistic-ml-and-uncertainty/README.md#probabilistic-ml-and-uncertainty)**
>
> [← Previous · 33.5 Check the logic behind a claim](README.md#check-the-logic-behind-a-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-5-1)

<!-- learning-navigation: end 33.5.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Why is the sum of two even integers even? Write them as2a and2b for integers a,b. Their sum is2(a+b),and a+b is an integer. This directly proves the conclusion from the definition. Induction proves a sequence claim using a base case and a step from n to n+1. For the sum1+...+n=n(n+1)/2,start at n=1 and add n+1 to both sides to obtain the next formula.

Contradiction assumes a claim's negation and derives an impossibility. For example,if a real square were negative,it would conflict with the ordered-field fact that both a nonnegative number's square and a negative number's product with itself are nonnegative. State domains explicitly. In optimization,a stationary point can be a saddle;in linear regression,duplicated columns prevent unique coefficient identification even when predictions fit exactly.

![Base case S(1)=1. Assume S(n)=n(n+1)/2. Add n+1 to obtain S(n+1)=(n+1)(n+2)/2. The code checks n=1,2,5,10 and both sums give 1,3,15,55.](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.5.1.py), or save the following complete code at that path. Run `python 33-math-bridge/05-reasoning-proof/examples/33.5.1.py`.

```python
for n in [1,2,5,10]:
    expanded = sum(range(1,n+1))
    compact = n*(n+1)//2
    print(n,expanded,compact)
    assert expanded==compact
A = [[1,1],[2,2]]
print("duplicate columns",all(row[0]==row[1] for row in A))
```

Expected output

```text
1 1 1
2 3 3
5 15 15
10 55 55
duplicate columns True
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-33-5-1"></a>

## Practical quiz

> [!TIP]
> Verify the sum formula at n=7,then explain what the induction step adds beyond that calculation. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.5.1.md) · [Fresh retry](practice/33.5.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 33.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 13 of 13 in this chapter**
> 📍 Course step 516 of 579 · Current lesson 33.5.1
>
> **[Next → 34 Probabilistic ML and Uncertainty](../../34-probabilistic-ml-and-uncertainty/README.md#probabilistic-ml-and-uncertainty)**
>
> [← Previous · 33.5 Check the logic behind a claim](README.md#check-the-logic-behind-a-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-5-1)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.1.png)

<!-- learning-navigation: end 33.5.1 bottom -->
