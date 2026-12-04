<!-- node-id: 33; role: chapter -->
# A bridge into mathematics

**By the end of this unit, you can describe the same calls using a count and a fraction with named units.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Learning map** · 33 · Elementary Mathematics for ML. [Full numbered map](../docs/seven-step-coverage.md)

1. **33.1** [Count the parcels](01-arithmetic/README.md#count-the-parcels)
2. **33.2** [Use a rule with a changing input](02-algebra-functions-and-graphs/README.md#use-a-rule-with-a-changing-input)
3. **33.3** [Read a compact calculation](03-notation-and-language/README.md#read-a-compact-calculation)
4. **33.4** [Use angles and complex coordinates](04-trigonometry-complex/README.md#use-angles-and-complex-coordinates)
5. **33.5** [Check the logic behind a claim](05-reasoning-proof/README.md#check-the-logic-behind-a-claim)

[Companion files, figures and worked solutions](../docs/companion-files/33.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A count tells how many. A unit names what is being counted or measured. A fraction compares its numerator with a named denominator. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. A bridge into mathematics](#lesson-33-part-1) · [2. Work it out · Describe the same calls using a count and a fraction with named units](#lesson-33-part-2) · [3. From the saved model to the browser](#lesson-33-part-3) · [Practice and answers](#lesson-33-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 33 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 1 of 13 in this chapter**
> 📍 Course step 504 of 579 · Current chapter overview 33
>
> **[Next → 33.1 Count the parcels](01-arithmetic/README.md#count-the-parcels)**
>
> [← Previous · 32.4.1 Choose a starting lesson](../32-getting-started-from-zero/04-entry-diagnostic/01-choose-a-starting-lesson.md#choose-a-starting-lesson)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 33 top -->

</details>

<a id="lesson-33-part-1"></a>

<p class="lesson-band"><strong>Chapter 33 / Steps 1–3 · A bridge into mathematics</strong></p>

<a id="lesson-33-step-1"></a>

## 1. Introduction: build intuition

Picture four index cards, one for each call. Turn a card face up if the customer subscribed. Counting these cards will take us from ordinary arithmetic to a statement we can defend about a model.

Two of four index cards show a subscription. How do the fraction, decimal and percentage describe the same observation?

<a id="lesson-33-step-2"></a>

## 2. What it is and why it matters

Mathematics gives us ways to describe quantities and check reasoning. Start by naming the object you count. Here there are four opportunities, two distinct customers and two positive outcomes. Equal numbers can describe different things.

<a id="lesson-33-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Write units beside each number before comparing them. The same numeral can refer to calls, customers, days or a percentage.

Use the arithmetic and notation topics before fitting a model if fractions or symbols feel unfamiliar. Use the cycle topics when a question involves repeating time. The reasoning topics help you decide how much a small example actually establishes.

> [!NOTE]
> Begin with parcels and times,then move into equations,graphs and compact notation. The final two topics prepare for signal analysis and research reasoning. Complete [Chapter32](../32-getting-started-from-zero/README.md) before running code. Study estimates are given on each lesson;all examples run on CPU.

1. [Count parcels and compare units](01-arithmetic/README.md)
2. [Read algebra,functions and graphs](02-algebra-functions-and-graphs/README.md)
3. [Read mathematical notation](03-notation-and-language/README.md)
4. [Trigonometry and complex numbers](04-trigonometry-complex/README.md)
5. [Reasoning and proof](05-reasoning-proof/README.md)

The first three topics support the core path. The last two are specialization prerequisites for audio and research. At the chapter checkpoint,translate a short formula into a table,read a labeled graph,convert one unit,identify a periodic signal's frequency and disprove a false universal claim. Retry on new values tomorrow. Practical tasks and separate answers are linked from every instructional page.

[Arithmetic and notation sources](../docs/math-language-sources.md) · [New signal/reasoning sources](sources.md) · [Review](review.md) · [Home](../README.md)

<a id="lesson-33-part-2"></a>

<p class="lesson-band"><strong>Chapter 33 / Steps 4–5 · Work it out · Describe the same calls using a count and a fraction with named units</strong></p>

<a id="lesson-33-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | UTC date at midnight | Prior contacts (count) | Channel | Subscribed within 7 days (1 = yes) |
|---|---|---:|---|---:|
| call-0-00-0 | 2025-01-01 | blank | phone | 1 |
| call-0-00-1 | 2025-01-08 | blank | phone | 0 |
| call-0-01-0 | 2025-01-02 | 1 | email | 0 |
| call-0-01-1 | 2025-01-09 | 1 | email | 1 |

The first four rows mix missing counts with known outcomes. Losing the unit attached to a number could make two subscriptions look like two prior contacts. [Source CSV, original synthetic records](../projects/pre-call/data/raw.csv)

<a id="lesson-33-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two subscriptions among four opportunities give a count of two and a share of one half. Use this case to describe the same calls using a count and a fraction with named units.

**Worked reasoning.** Neither number establishes what will happen on the next four calls.

**Work it through on paper.** Two divided by four equals one half, 0.5 or 50%. The denominator is four opportunities. Keep it attached to the percentage when describing the example.

Read one outcome at a time: yes, no, no, yes. Count four opportunities and two yes answers. Two out of four means one half. Compare your two tallies with the first line of the bridge program.

Run `python projects/pre-call/math_bridge.py` from the course root. The program loads the four observed rows once. Each printed line starts with its unit ID. [Complete setup and imports](../projects/pre-call/math_bridge.py) · [Run instructions](../projects/pre-call/lesson.md)

    rows = read_calls()[:4]
    labels = [int(row["subscribed_within_7d"]) for row in rows]
    print("33   calls, subscriptions:", len(rows), sum(labels))

<a id="lesson-33-part-3"></a>

<p class="lesson-band"><strong>Chapter 33 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-33-step-6"></a>

## 6. Show how to apply the concept to a model

The toy baseline uses exactly this arithmetic on 96 training calls, with 28 positive outcomes. It predicts 28/96 for new records. The learned model also uses contact count and channel. That difference is measurable on the held-out group. [Training split, model choice, evaluation and frozen export](../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../projects/pre-call/evaluate.py)

<a id="lesson-33-step-7"></a>

## 7. Show the complete client-application-to-model flow

A probability of 0.294899 from blank/phone becomes 29.5% on the screen. A percentage, an action and an observed outcome are three different quantities. Keep their labels attached when discussing the result. [Sequence diagram and checked request and response](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Browser](../projects/pre-call/index.html) · [Backend](../projects/pre-call/browser_app.py) · [Saved preprocessing and scoring](../projects/pre-call/service.py)

<a id="lesson-33-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Mathematics gives us ways to describe quantities and check reasoning.

**Check your understanding.** What does the denominator in two out of four count?

**Try it.** Describe the first four opportunities using one count, one fraction and one sentence limiting the conclusion.

[Check the shared-project answers](shared-project-answers.md#answer-33)

**You’re ready to continue when you can describe the same calls using a count and a fraction with named units** on the closing exercise and explain how you checked your answer.

**Next unit.** [33.1 · Arithmetic, Measurement and Rates](01-arithmetic/README.md#count-the-parcels). There you will count events, positive outcomes and distinct customers separately.

<!-- learning-navigation: start 33 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 1 of 13 in this chapter**
> 📍 Course step 504 of 579 · Current chapter overview 33
>
> **[Next → 33.1 Count the parcels](01-arithmetic/README.md#count-the-parcels)**
>
> [← Previous · 32.4.1 Choose a starting lesson](../32-getting-started-from-zero/04-entry-diagnostic/01-choose-a-starting-lesson.md#choose-a-starting-lesson)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 33 bottom -->
