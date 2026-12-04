<!-- node-id: 1.1.1; role: section -->
# Language fundamentals

**By the end of this unit, you can represent an unknown count and a measured zero in Python and in a request.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.1 Python for Machine Learning](README.md#python-for-machine-learning) → 1.1.1 Language Fundamentals

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.1.1 · Language Fundamentals.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.1 · Python for Machine Learning](README.md#python-for-machine-learning) introduces how to trace a running total through a list of call outcomes.

**Before you start.** A program is a saved sequence of instructions. An input is a value it reads; an output is a value it returns or displays. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Language fundamentals](#lesson-1-1-1-part-1) · [2. Work it out · Represent an unknown count and a measured zero in Python and in a request](#lesson-1-1-1-part-2) · [3. From the saved model to the browser](#lesson-1-1-1-part-3) · [Practice and answers](#lesson-1-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 3 of 17 in this chapter**
> 📍 Course step 11 of 579 · Current lesson 1.1.1
>
> **[Next → 1.1.2 Make repeated numerical work measurable](02-efficient-numerical-code.md#make-repeated-numerical-work-measurable)**
>
> [← Previous · 1.1 Trace a running parcel total](README.md#python-for-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-1-1)

<!-- learning-navigation: end 1.1.1 top -->

</details>

<a id="lesson-1-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 1.1.1 / Steps 1–3 · Language fundamentals</strong></p>

<a id="lesson-1-1-1-step-1"></a>

## 1. Introduction: build intuition

A printed 1 could be a digit in a call ID, a contact count or a yes. Before adding it to anything, decide what kind of value it represents. You’ll convert one count while preserving its record identity.

<a id="lesson-1-1-1-step-2"></a>

## 2. What it is and why it matters

Python gives each value a type. A string holds text, an integer holds a whole number, and `None` represents an absent value. A dictionary stores named fields, so `row["prior_contacts"]` means the value under the contact-count key.

<a id="lesson-1-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a small known input when learning a command. Timing and testing on larger inputs answer different questions.

Convert a value when the field contract makes the conversion meaningful. Keep identifiers as text because their characters, including leading zeros, distinguish events. Use named fields for records and an ordered list when iterating over calls.

<a id="lesson-1-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 1.1.1 / Steps 4–5 · Work it out · Represent an unknown count and a measured zero in Python and in a request</strong></p>

<a id="lesson-1-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The first count is empty text. The third is the text digit 1. Both are strings when a CSV reader first returns them. Only the third can immediately become an integer. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A count was never recorded. Use this case to represent an unknown count and a measured zero in Python and in a request.

**Worked reasoning.** Should its value be the number 0? Use Python’s None for missing information. The corresponding request value is null. A measured zero stays 0.

Read the raw text and branch on whether it is empty. Empty becomes `None`; otherwise apply `int` to a validated whole-number token. `inputs` packages the result under the same field name. The third row changes representation from '1' to 1 without changing its count.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.1.1**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    print("1.1.1 raw and typed:", repr(rows[2]["prior_contacts"]), inputs(rows[2])["prior_contacts"])

### Miniature worked example and further practice

How can you keep an order's identity beside its count and reuse a calculation? First complete the [running-total topic](README.md). A value has a type, which describes what operations apply to it. `2` is an integer, a whole number. `2.5` is a floating-point number, used for decimal approximations. `"P1"` is a string, a piece of text. `True` and `False` are Boolean answers. `None` represents an absent value. Text `"2"` keeps a character and needs conversion before arithmetic. Preserve identifiers as text even when they contain digits, such as `"001"`.

An order contains two fields, ID P1 and count 2. A dictionary keeps each field under a key such as `"items"`. A list of counts keeps 2, 4 and 6 in order. Position numbering starts at zero, so `counts[0]` retrieves 2. Two plus four plus six gives twelve items. A review policy keeps counts at least four, producing the list 4, 6. This is a declared practice policy.

![Positions zero, one and two hold respectively 2, 4 and 6 items.](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/fundamentals.png)

Read the position labels first. The bar lengths show the number of items in each order. Filtering this list at four preserves positions one and two in their original order.

Run `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/fundamentals.py` from the course folder. The supplied [script](examples/fundamentals.py) contains the following.

```python
def add_counts(counts):
    total = 0
    for count in counts:
        total = total + count
    return total

counts = [2, 4, 6]
record = {"order_id": "P1", "items": counts[0]}
print(record["order_id"], record["items"])
print(add_counts(counts))
review = []
for count in counts:
    if count >= 4:
        review.append(count)
print(review)
```

Expected output

```text
P1 2
12
[4, 6]
```

`def` gives a calculation a reusable name, a function. Its parentheses name the input. Calling `add_counts(counts)` sends the current list into the function. Its local total starts at zero every call. `return` sends the total back to the caller. The empty line separates the definition from the main calculation. Curly braces hold a dictionary. Within it a colon connects a key to its value. This colon has a different job from the colon starting a code block. `record["items"]` retrieves the value associated with that key.

The empty brackets create a list with no entries. `if` asks whether a condition holds. `>=` reads “at least.” A block inside the loop has a second level of indentation, eight spaces here. `append` adds one entry to the end of the review list. When the test is false Python skips that append. `else` can supply an alternative action. `elif` checks another condition if an earlier one failed. A `while` loop repeats while a condition is true, so update the condition's inputs to let it finish. For a known list, `for` directly expresses the intended repetition.

Try changing 6 to 3. The total becomes 9 and the review list becomes [4]. If you get KeyError, compare the key spelling with the dictionary definition. `"Items"` and `"items"` are distinct keys. If a number appears inside quotes, convert it only after checking what the field means.

## Reuse the same ideas in larger programs

Work through this extension after you can trace the basic script. A tuple, such as `("P2", 4)`, holds positions whose references cannot be reassigned. A set keeps unique members, useful for an ID inventory. A set has no positional order, so the example sorts it before printing. A dictionary maps a key to a value and a list preserves a sequence. Choose the representation according to the question.

A class groups data and actions. Making `CountRule(4)` creates an instance with a stored review limit. Its `__init__` method initializes the instance. `self` names the instance while its method runs. A dot accesses one of its stored attributes or methods. `ManualReviewRule(CountRule)` inherits its parent's initializer and review method, then adds a text label. A dataclass generates standard initialization and display methods for named fields. `@dataclass` applies that transformation to the following class. Type hints such as `count: int` and `-> bool` describe expected input and output types to readers and checking tools. They do not automatically validate a runtime input.

```python
from dataclasses import dataclass

class CountRule:
    def __init__(self, limit: int):
        self.limit = limit

    def needs_review(self, count: int) -> bool:
        return count >= self.limit

class ManualReviewRule(CountRule):
    def label(self, count: int) -> str:
        if self.needs_review(count):
            return "review"
        return "keep"

@dataclass
class Parcel:
    order_id: str
    items: int

parcel = Parcel("P2", 4)
rule = ManualReviewRule(4)
print(parcel.order_id, rule.label(parcel.items))
pair = ("P2", 4)
print(pair[1])
seen = {"P1", "P1", "P2"}
print(sorted(seen))
counts = [2, 4, 6]
print([count + 1 for count in counts])
iterator = iter(counts)
print(next(iterator))
print(list(iterator))
def one_at_a_time(values):
    for value in values:
        yield value + 1
print(list(one_at_a_time(counts)))
```

Run the matching [extension script](examples/language_extensions.py) with `python 01-prerequisites-programming-and-tooling/01-python-for-machine-learning/examples/language_extensions.py`. It prints the following.

```text
P2 review
4
['P1', 'P2']
[3, 5, 7]
2
[4, 6]
[3, 5, 7]
```

The comprehension `[count + 1 for count in counts]` builds a new list by adding one to each count. It is the compact form of a loop with append. An iterator remembers its current place. `next` returns one value and advances it. After consuming 2, converting the remainder to a list gives 4 and 6. Calling next after it is exhausted raises StopIteration. A generator uses `yield` to return one value while retaining its place for the next request. The final conversion to a list consumes its values so we can inspect them. Keeping a generator instead of collecting a list can avoid storing all outputs at once.

A module is a `.py` file whose definitions can be imported. A package organizes modules under a shared name. The next section imports the local `parcel_tools.py` module and uses a `with` context manager to close an opened input even if conversion fails. It also introduces exceptions and logs through an actual file transform.

For project dependencies use one environment so the project has its own installed packages. The built-in `venv` tool creates one with `python -m venv .venv-python-lesson`. On Windows use `.venv-python-lesson\Scripts\python.exe -m pip install pytest==8.3.4`; on a Unix shell use `.venv-python-lesson/bin/python -m pip install pytest==8.3.4`. Run the following lesson commands with that environment's Python path. This avoids activation requirements. Package installation needs network access or a local package cache. The plain Python examples need no third-party package.

Conda can manage environments containing Python and packages including non-Python dependencies. uv manages Python project environments and dependency resolution with a project lockfile. Poetry manages project dependencies, packaging and isolated environments. These are tool choices to recognize when joining a project. Follow its existing environment and lockfile. Only venv and the stated pytest invocation are exercised in this lesson. See the [tool source record](sources.md) for official instructions.

**Operators.** For three parcels that each weigh two kilograms, multiplication gives 3 × 2 = 6 kg. The comparison `6 > 5` then returns True. One operator computes a measurement and the other returns a decision.

**Conditions.** A condition controls which branch runs. With `if count >= 4`, four parcels take the same branch as five. Three takes the other branch. Try those three boundary inputs.

**Scope.** A name assigned inside a function normally belongs to that call. If `clean(x)` computes a local variable called `total`, return it explicitly for the caller to use. This avoids dependence on a global variable left over from an earlier notebook cell.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 7 · <code>counts</code> | <code>[2, 4, 6]</code> |
| Line 8 · <code>record</code> | <code>{&#x27;order_id&#x27;: &#x27;P1&#x27;, &#x27;items&#x27;: 2}</code> |
| Terminal · final line | <code>[4, 6]</code> |

</details>

<a id="lesson-1-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 1.1.1 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

The numerical column must reach the imputer as a number or a missing marker. The fitted encoder handles categorical channel text separately. Sorting or converting an entire row as if every field were numeric would destroy that distinction. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form sends JSON number 1 for the third call. A direct request with the text string “1” fails the count validation. With a numeric 1 and email the browser displays 33.0%. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Read the raw text and branch on whether it is empty.

**Check your understanding.** Why keep `call-0-01-0` as text?

**Try it.** Write the Python and JSON representations of an unknown count, then explain how they differ from a count of zero.

[Check the shared-project answers](../shared-project-answers.md#answer-1-1-1)

<a id="quiz-1-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Create a new record for Q7 with 3 items and a count list [3, 5, 1]. Change the script to print that record, its total and all counts at least 3. Predict the output before running. Explain which container answers “what is Q7's count?” and which preserves all three input counts. Then use `ManualReviewRule(3)` on `Parcel("Q7", 3)` in the extension and explain why its label is review. Inspect an iterator over [3, 5, 1] after one call to next. Attempt all parts before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The dictionary holds a key for the count. The first list entry is at position zero. A call to next consumes exactly one item.

</details>

[Worked answer](solutions/1.1.1.md) · [Fresh retry](practice/1.1.1.md)

**Ready?** Continue when the printed values match your hand calculations and you can explain where each value was stored. If you got stuck, revisit the relevant basic or extension code, change one field, and attempt the fresh case.

[Topic](README.md) · [Chapter](../README.md) · [Home](../../README.md) · [Sources](sources.md)

[Chapter completion sources](../completion-sources.md)

**You’re ready to continue when you can represent an unknown count and a measured zero in Python and in a request** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.1.2 · Writing Efficient Numerical Code](02-efficient-numerical-code.md#make-repeated-numerical-work-measurable). There you will predict the result of a numerical operation and name the work a timing comparison should include.

<!-- learning-navigation: start 1.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 3 of 17 in this chapter**
> 📍 Course step 11 of 579 · Current lesson 1.1.1
>
> **[Next → 1.1.2 Make repeated numerical work measurable](02-efficient-numerical-code.md#make-repeated-numerical-work-measurable)**
>
> [← Previous · 1.1 Trace a running parcel total](README.md#python-for-machine-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-1-1)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/01-python-for-machine-learning/figures/fundamentals.png)

<!-- learning-navigation: end 1.1.1 bottom -->
