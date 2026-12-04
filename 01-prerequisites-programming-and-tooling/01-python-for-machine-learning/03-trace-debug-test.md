<!-- node-id: 1.1.3; role: section -->
# Trace, debug and test a Python program
<!-- learning-navigation: start 1.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 5 of 17 in this chapter**
> 📍 Course step 13 of 579 · Current lesson 1.1.3
>
> **[Next → 1.2 Trace values through a column calculation](../02-core-scientific-libraries/README.md#choose-a-tool-for-a-small-table)**
>
> [← Previous · 1.1.2 Make repeated numerical work measurable](02-efficient-numerical-code.md#make-repeated-numerical-work-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-1-3)

<!-- learning-navigation: end 1.1.3 top -->

How do you find the first wrong step when a file calculation stops? Complete [language fundamentals](01-language-fundamentals.md) first. A traceback lists the calls and lines that led to a failure. Its last line names the exception and explains what went wrong. A minimal reproduction keeps the smallest input and code that still produce the problem. A test preserves a checked example so the same defect can be detected later.

Read [counts.txt](data/counts.txt). Its lines contain 2, 4 and 6 parcels. The file reader sees characters such as `"4"`. Converting them with `int` gives the number 4. Adding one to that number gives 5. The supplied sum job adds the three original counts to get 12.

![Raw text 4 converts to the integer 4 before adding one to produce 5.](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/trace.png)

Start with the first bar's label. It describes text that looks like a number. The middle bar is the converted number. The final bar shows the result of arithmetic after conversion. Equal-looking text and numbers support different operations.

This [small reproduction](examples/bad_type.py) deliberately fails.

```python
text = "4"
print(text + 1)
```

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/bad_type.py`. Python ends its traceback with `TypeError` explaining that it cannot concatenate a string and an integer. The path and line numbers depend on where you extracted the course. Read the indicated `text + 1` line. Convert a validated count with `int(text)` before adding. The recovered calculation `int("4") + 1` gives 5.

## Validate one field and reuse the reader

The local [parcel_tools.py](examples/parcel_tools.py) module names this conversion and checks its input.

```python
def parse_count(text: str) -> int:
    """Convert one nonnegative whole count or explain its failure."""
    stripped = text.strip()
    if not stripped.isascii() or not stripped.isdigit():
        raise ValueError("Count must contain digits 0 through 9")
    return int(stripped)
```

`strip` removes surrounding whitespace. `isascii` restricts characters to the ASCII range and `isdigit` asks whether every remaining character is a digit. Together they accept digits 0 through 9 and reject signs, decimals and words. `not` reverses each answer. `or` enters the branch if either check fails. `raise` stops the conversion with a named ValueError. The triple-quoted text describes the function. Zero is a valid count. A blank is rejected under this file's contract. This lesson's file contains required counts, so it uses a different missing-value policy from the later cleaning contract.

The matching [transform script](examples/transform.py) imports the function from the neighboring module, opens the file and reports the total. The default path is found from the script's location so it continues working after extraction.

```python
import argparse
import logging
from pathlib import Path
from parcel_tools import parse_count

def read_counts(path):
    counts = []
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            counts.append(parse_count(line))
    return counts

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default=str(Path(__file__).parent.parent / "data/counts.txt"))
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    counts = read_counts(args.input)
    logging.info("accepted %s counts", len(counts))
    print("total parcels", sum(counts))

if __name__ == "__main__":
    main()
```

`with` closes the stream after its block, including when a conversion raises an exception. An `import` makes another module's names available. `Path` represents a file path, and `/` joins a directory with a child path here. `__file__` holds the script filename. `parent` moves to its containing folder. `argparse` reads terminal arguments. `nargs="?"` makes this input path optional. The `if` guard runs main when this file is executed directly and lets tests import definitions without starting the command. `sum` adds all counts. Logging reports a run event, and `len` supplies its count of accepted rows. The `%s` placeholder is replaced by that count. `INFO` is the event level. Logs go to the error stream and printed results go to the ordinary output stream, so their order can vary in a merged terminal display.

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/transform.py` from the course folder. The output stream shows `total parcels 12` and the log stream shows `INFO accepted 3 counts`. Every record counted once, and two plus four plus six equals twelve.

Try these recoveries from the same folder. First provide `not-present.txt` after the script path. It raises FileNotFoundError. Restore the documented default by removing that extra argument and rerun. Next supply `01-prerequisites-programming-and-tooling/01-python-for-machine-learning/data/bad-counts.txt`. The row containing many raises ValueError. Inspect the raw row and restore a valid source value before converting it. Preserve that raw record when doing a real data job. Run the separate [bad_import.py](examples/bad_import.py) to see ModuleNotFoundError for the misspelled module. Correct its import to `from parcel_tools import parse_count` in a personal copy. Python can find the neighboring helper when the script is launched as documented. A library installation into a different interpreter would need a separate environment check.

To keep a batch running while preserving a bad record for review, catch the specific error at the boundary that owns the decision. The [handling example](examples/handle_bad_count.py) uses the same parser.

```python
from parcel_tools import parse_count
try:
    count = parse_count("many")
except ValueError as error:
    print("review raw count", "many")
    print(str(error))
```

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/handle_bad_count.py`. It prints `review raw count many` and `Count must contain digits 0 through 9`. `try` starts work that can fail. The matching `except ValueError` branch handles this conversion failure and retains the raw text. `as error` names its error object and `str` obtains its text. A different exception continues to its caller. In a saved data pipeline the review row also needs an ID and a reason so it can be reconciled with accepted output.

## Pause where the value changes

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/debug_one.py`. Its [source](examples/debug_one.py) sets `text = "4"`, calls `breakpoint()`, converts the text and adds one. At the `(Pdb)` prompt type `p text` to display `'4'`, `n` to execute the conversion, `p count` to see `4`, and `c` to continue. The program prints 5. These commands were exercised in the build. `p` prints an expression, `n` moves over one line and `c` continues. Pressing Enter at a debugger prompt can repeat the last command, so type the intended command explicitly.

## Keep a targeted test

After installing pytest as described in the language lesson, run `python -m pytest 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/test_parcel_tools.py -q` from the course folder. The checked environment used pytest 8.3.4. The summary contains `2 passed`. Startup duration varies. The test file imports the actual parser and checks both normal and invalid inputs.

```python
import pytest
from parcel_tools import parse_count

def test_recorded_count_and_surrounding_spaces():
    assert parse_count(" 4 ") == 4
    assert parse_count("0") == 0

def test_invalid_text_and_negative_count():
    for text in ["many", "-1", "", "3.5"]:
        with pytest.raises(ValueError):
            parse_count(text)
```

`assert` requires the comparison to be true. `==` compares values. pytest discovers functions beginning with test_. `pytest.raises` requires the conversion in its block to raise that error. A failing assertion points to the exact expected behavior. If you accidentally allow negative counts, the invalid-input test should fail and prompt a correction to the parser.

For a rough resource estimate, let n mean the number of input rows. The reader visits all n rows and stores n converted counts, so work and storage grow with n for similarly sized fields. This is called linear time and linear storage, written O(n). A list search by ID may inspect n rows. A dictionary built from unique IDs provides average constant-time lookup under ordinary hashing assumptions, written O(1), after spending O(n) to build the map. It also stores keys, values and table overhead. A dictionary keyed by a repeated ID would overwrite an earlier value, so preserve identity and duplicate policy before building it. String length and integer size also affect actual work and memory. Measure the actual program before selecting a more complicated design.

**Debugging.** Reproduce a failure on one small input. Print the input type and value before the failing line, explain the mismatch, then rerun the original failing case and a nearby valid case.

**Testing.** A regression test encodes the behavior you want to keep. After fixing a missing count that lost a valid zero, test both a blank value and zero so the original fault cannot silently return.

<a id="quiz-1-1-3"></a>

## Practical quiz

> [!TIP]
> Use the fresh [quiz file](data/quiz-counts.txt) with counts 3, 5 and 7. Predict the total, then pass its repository-relative path to transform.py and run it. Report both the total and the accepted-count log. Create a personal one-row file containing three, run the same command with that file and identify the final exception and the failed conversion. Explain why changing this word to 0 without checking its source would change the data. Use the debugger example with text set to "5" and predict its final result before stepping. Run the targeted tests and explain one invalid-input case. Attempt these steps before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The input path follows the script path. Read the last traceback line, then the parser call immediately above it.

</details>

[Worked answer](solutions/1.1.3.md) · [Fresh retry](practice/1.1.3.md)

**Ready?** Continue when the normal run matches your total, you can explain the rejected row, and you can recover by supplying a verified valid input. If you need help, revisit the smallest failing example and attempt the fresh retry. Record the defect and its smallest reproducing input in your study log.

[Topic](README.md) · [Chapter](../README.md) · [Home](../../README.md) · [Sources](sources.md)

[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 5 of 17 in this chapter**
> 📍 Course step 13 of 579 · Current lesson 1.1.3
>
> **[Next → 1.2 Trace values through a column calculation](../02-core-scientific-libraries/README.md#choose-a-tool-for-a-small-table)**
>
> [← Previous · 1.1.2 Make repeated numerical work measurable](02-efficient-numerical-code.md#make-repeated-numerical-work-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-1-3)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/trace.png)

<!-- learning-navigation: end 1.1.3 bottom -->
