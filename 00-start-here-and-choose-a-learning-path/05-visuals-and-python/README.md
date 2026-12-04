<!-- node-id: 0.5; role: topic -->
# Match a picture with its calculation
<!-- learning-navigation: start 0.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 00 · 6 of 8 in this chapter**
> 📍 Course step 6 of 579 · Current lesson 0.5
>
> **[Next → 0.6 Build a skill with a small example](../06-learn-from-zero/README.md#build-a-skill-with-a-small-example)**
>
> [← Previous · 0.4 Keep evidence from each checkpoint](../04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-0-5)

<!-- learning-navigation: end 0.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

What does a reading of 40 ask you to check beside readings from 10 to 18? You need ordinary reading skills for this orientation. Allow about 10 minutes for reading and 10 for practice. These are study estimates. The small script completes in under a second after Python starts on the build machine.

A useful figure lets you inspect the same inputs as the hand calculation and the program. In this example the readings are 10, 12, 14, 16, 18 and 40 meter units. Each ordinary step rises by two. Moving from 18 to 40 takes twenty-two units. Say that difference before running the code.

The number line below uses one dot per reading, a labeled horizontal scale and the same units throughout. Read the dots between 10 and 18 first. Then look at the empty gap before 40. The gap makes 40 worth investigating. Check the original meter, timestamp, unit and operating context before deciding whether to keep, correct or flag it.

Every teaching unit has its own meaningful image and runnable example at its actual heading. The image's nearby text gives its important values for readers who cannot see the marks. A caption identifies what to inspect and what conclusion the values support. In statistical lessons the run record gives a seed or tolerance when results can vary. Labels, order, units and rounding should agree across text, image and code. Use the [outlier lesson](../../07-data-cleaning-and-preprocessing/04-handling-outliers/README.md) for the later investigation workflow.

![Each dot marks one meter reading. The dots from 10 through 18 are close together. The next dot, at 40, is twenty-two units beyond 18.](../../assets/figures/00-start-here-and-choose-a-learning-path/05-visuals-and-python/figures/example.png)

Each dot marks one meter reading. The dots from 10 through 18 are close together. The next dot, at 40, is twenty-two units beyond 18.

## Run the matching example

Read the example now or return after [Python setup](../../32-getting-started-from-zero/02-python-setup/01-verify-and-run.md). Python is a program that follows the instructions saved in a file. This example needs Python 3 and its standard library. The course was checked with Python 3.12.10 on Windows. The supplied [worked.py](examples/worked.py) contains the following lines. If you type them yourself, save that file as plain text with the `.py` ending.

```python
print(12 - 10)
print(40 - 18)
```

Open a terminal in the course folder containing the main README.md. Enter this command there, then press Enter.

```text
python 00-start-here-and-choose-a-learning-path/05-visuals-and-python/examples/worked.py
```

Expected output

```text
2
22
```

The minus sign subtracts the earlier value from the later value. The first output is 2 units and the second is 22 units. A subtraction gives the size of the gap. A correction still needs evidence from the source. If Python reports that the file cannot be found, check the current folder and the spelling of its path. If it reports SyntaxError, compare the quotation marks and round brackets with the supplied file. The shell's command prompt is supplied by the terminal. Type only the command above.

<a id="quiz-0-5"></a>

## Practical quiz

> [!TIP]
> Draw marks for readings 11, 13, 15 and 39 on a labeled scale starting at zero. Calculate the last gap in a copy of the program. Describe one source check and one decision you can support now. Produce the requested path, calculation or check and one sentence explaining your decision. Attempt it before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The final two values are fifteen and thirty-nine.

</details>

[Worked answer](solutions/answer.md) · [Fresh retry](practice/retry.md)

**Readiness check.** You are ready when your result agrees with the evidence in the answer and you can explain it using the declared inputs. If you need help, revisit this worked example, close the answer, and complete the linked fresh retry. Keep normal navigation available while you practice.

[Sources](../sources.md)
<!-- learning-navigation: start 0.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 00 · 6 of 8 in this chapter**
> 📍 Course step 6 of 579 · Current lesson 0.5
>
> **[Next → 0.6 Build a skill with a small example](../06-learn-from-zero/README.md#build-a-skill-with-a-small-example)**
>
> [← Previous · 0.4 Keep evidence from each checkpoint](../04-checkpoints-and-projects/README.md#keep-evidence-from-each-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-00) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-0-5)
> 🔎 [Open full-size figure](../../assets/figures/00-start-here-and-choose-a-learning-path/05-visuals-and-python/figures/example.png)

<!-- learning-navigation: end 0.5 bottom -->
