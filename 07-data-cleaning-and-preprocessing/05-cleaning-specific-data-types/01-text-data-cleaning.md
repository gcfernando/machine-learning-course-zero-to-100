<!-- node-id: 7.5.1; role: section -->
# Preserve meaning when cleaning text
<!-- learning-navigation: start 7.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 26 of 33 in this chapter**
> 📍 Course step 128 of 579 · Current lesson 7.5.1
>
> **[Next → 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)**
>
> [← Previous · 7.5 Give each field a contract](README.md#give-each-field-a-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-1)

<!-- learning-navigation: end 7.5.1 top -->

A bag of words for delay reports may normalize case and split words. In 'not late', dropping the short word 'not' reverses the intended meaning. Choose a policy for punctuation, Unicode and stop words against the task. For a pretrained model use its trained tokenizer and normalization contract.

![Raw: NOT late; Tokens: not | late](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-1.py`. [Open the script](examples/7-5-1.py).

```python
import unicodedata
raw = 'NOT late'
tokens = unicodedata.normalize('NFC',raw).lower().split()
print(tokens)
print(tokens.count('late'))
```

Expected output

```text
['not', 'late']
1
```



<a id="quiz-7-5-1"></a>

## Practical quiz

> [!TIP]
> Compare not damaged with damaged. Why would removing not be costly for a complaint classifier?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-1.md) · [Fresh retry](practice/7-5-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 26 of 33 in this chapter**
> 📍 Course step 128 of 579 · Current lesson 7.5.1
>
> **[Next → 7.5.2 Do not turn every nonempty string into true](02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)**
>
> [← Previous · 7.5 Give each field a contract](README.md#give-each-field-a-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-1.png)

<!-- learning-navigation: end 7.5.1 bottom -->
