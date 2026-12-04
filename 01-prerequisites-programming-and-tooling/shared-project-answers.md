# Programming and tooling · Shared-project answers

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

<a id="answer-1"></a>

## 1 · Prerequisites: Programming and Tooling

| Check your understanding | Practice |
|---|---|
| Why can a row with an unknown count still help train this model? | Write the four outcomes in order. Describe one operation performed during training that should never run when the form is submitted. |

The outcomes and channel remain available. Training can learn how to handle missing counts. The outcomes are [1, 0, 0, 1]. A request may reuse the fitted replacement of 3, but must never recompute the median.

[Return to the lesson](README.md)

<a id="answer-1-1"></a>

## 1.1 · Python for Machine Learning

| Check your understanding | Practice |
|---|---|
| Where should the accumulator be initialized? | Write the list of running totals if you process the four rows in reverse order. Then omit the last row of the original sequence and compare. |

Initialize once before the loop. The reversed sequence happens to be the same and gives [1, 1, 1, 2]. Omitting the last original row leaves [1, 1, 1] and a final total of 1.

[Return to the lesson](01-python-for-machine-learning/README.md)

<a id="answer-1-1-1"></a>

## 1.1.1 · Language Fundamentals

| Check your understanding | Practice |
|---|---|
| Why keep `call-0-01-0` as text? | Write the Python and JSON representations of an unknown count, then explain how they differ from a count of zero. |

The identifier is a name containing meaningful digits and separators. Unknown is `None` in Python and `null` in JSON. Zero is the integer 0 and asserts no prior contacts.

[Return to the lesson](01-python-for-machine-learning/01-language-fundamentals.md)

<a id="answer-1-1-2"></a>

## 1.1.2 · Writing Efficient Numerical Code

| Check your understanding | Practice |
|---|---|
| Why compare the sums before comparing the times? | Work out the expected sum after appending a constructed zero outcome. State one cost you would include if the real input arrived as CSV for every call. |

Correctness makes the timings comparable. The probe sum is still 2. Include CSV parsing and any list-to-array conversion in an end-to-end measurement.

[Return to the lesson](01-python-for-machine-learning/02-efficient-numerical-code.md)

<a id="answer-1-1-3"></a>

## 1.1.3 · Trace, Debug and Test a Python Program

| Check your understanding | Practice |
|---|---|
| Why would catching every error and substituting zero be a poor repair? | Give one accepted input and one rejected input that should be in a regression test for the count field. |

It turns missing and invalid values into a real observation of zero and can conceal unrelated defects. A null count should succeed and match the training median. A count of −3 should fail validation.

[Return to the lesson](01-python-for-machine-learning/03-trace-debug-test.md)

<a id="answer-1-2"></a>

## 1.2 · Core Scientific Libraries

| Check your understanding | Practice |
|---|---|
| Which representation would you use to look up an event by column name? | Choose a tool for each of three tasks: filter email rows, calculate the mean of an integer array, and plot the retained outcomes. |

Use a named table for lookup and filtering, such as a pandas DataFrame. Use NumPy for the array mean and Matplotlib with Seaborn for the figure.

[Return to the lesson](02-core-scientific-libraries/README.md)

<a id="answer-1-2-1"></a>

## 1.2.1 · NumPy

| Check your understanding | Practice |
|---|---|
| What do the two numbers in shape (4, 2) count? | Find the indicators for the second call. Explain what happens to their interpretation if you silently swap the headers. |

There are four call rows and two category columns. The second call is phone, giving [0, 1]. Swapping only the headers would incorrectly describe this as email.

[Return to the lesson](02-core-scientific-libraries/01-numpy.md)

<a id="answer-1-2-2"></a>

## 1.2.2 · pandas and Polars

| Check your understanding | Practice |
|---|---|
| Why keep call IDs after filtering? | Name the retained call IDs and use them to recover the two outcomes from the CSV. |

The IDs let you join each selected record back to its outcome after rows move. `call-0-01-0` has outcome 0 and `call-0-01-1` has outcome 1.

[Return to the lesson](02-core-scientific-libraries/02-pandas-and-polars.md)

<a id="answer-1-2-3"></a>

## 1.2.3 · Visualization Libraries

| Check your understanding | Practice |
|---|---|
| Which visual choice lets someone distinguish the observations without relying on color? | Read both outcomes from the rendered plot and explain why drawing a trend line would be misleading. |

Separate event rows, marker shapes and direct text labels identify the records. The outcomes are no and yes. They have the same x value, so this slice supplies no change in count from which to infer a trend.

[Return to the lesson](02-core-scientific-libraries/03-visualization-libraries.md)

<a id="answer-1-2-4"></a>

## 1.2.4 · Machine Learning Libraries

| Check your understanding | Practice |
|---|---|
| Why save the learned category order with the coefficients? | List the saved value needed for a blank count and the two indicators for a phone call. Name the data group allowed to learn them. |

Each coefficient belongs to one column, so the order is part of its meaning. The replacement is 3 and the indicators are [0, 1] in email/phone order. Learn these from the training group.

[Return to the lesson](02-core-scientific-libraries/04-machine-learning-libraries.md)

<a id="answer-1-2-5"></a>

## 1.2.5 · Reason About Array and Table Operations

| Check your understanding | Practice |
|---|---|
| If two variables refer to the same writable data, what could a trial edit do? | Make before-and-after vectors for replacing a known phone category with an unknown category in a copied probe. |

An edit through one variable can affect the other. The original phone vector stays [0, 1], while the copied hypothetical unknown vector becomes [0, 0].

[Return to the lesson](02-core-scientific-libraries/05-array-and-table-operations.md)

<a id="answer-1-3"></a>

## 1.3 · Supporting Tools

| Check your understanding | Practice |
|---|---|
| Which field needs a missing-value convention here? | Write the three-field JSON message for the blank first row and identify a similar-looking invalid representation. |

`prior_contacts` needs the convention. The valid message is `{"schema":"pre-call-v1","prior_contacts":null,"channel":"phone"}`. Quoting null would turn it into the string “null”, which the API rejects.

[Return to the lesson](03-supporting-tools/README.md)

<a id="answer-1-3-1"></a>

## 1.3.1 · Development Environment

| Check your understanding | Practice |
|---|---|
| Can the working directory change while the source CSV stays the same? | Write down the interpreter version, current folder and complete training command you would give someone reproducing this lesson. |

Yes. Anchoring the file path to the project keeps it stable. The verified interpreter was Python 3.12.10. From the course root use the environment’s Python to run `projects/pre-call/evaluate.py`; record your own absolute folder and interpreter when sharing a result.

[Return to the lesson](03-supporting-tools/01-development-environment.md)

<a id="answer-1-3-2"></a>

## 1.3.2 · Version Control and Collaboration

| Check your understanding | Practice |
|---|---|
| Could a page edit change the display without changing the model bytes? | Name one command or recorded value that distinguishes a changed CSV from a changed model file. |

Yes, a formatting edit can change the display. Compare the raw CSV digest with `data/contract-report.json`, and independently compare the model bytes with the trusted digest in `portable_approval.py`. A Git diff can identify a textual edit.

[Return to the lesson](03-supporting-tools/02-version-control.md)

<a id="answer-1-3-3"></a>

## 1.3.3 · Data Access

| Check your understanding | Practice |
|---|---|
| Why do COUNT and SUM give different answers in each group? | For the two email rows calculate event count, positive count and positive fraction. |

COUNT includes both events. SUM counts just the 1 outcomes. Email has 2 events, 1 positive and an observed fraction of 1/2, or 50%.

[Return to the lesson](03-supporting-tools/03-data-access.md)

<a id="answer-1-3-4"></a>

## 1.3.4 · Compute Environments

| Check your understanding | Practice |
|---|---|
| Why are there three numeric columns when the form has two feature fields? | Estimate the dense storage for one transformed request and list one omitted cost. |

The channel becomes two indicator columns and the count occupies one. One row of three 64-bit values takes 24 bytes for its numerical payload. JSON text, Python objects and network processing introduce further costs.

[Return to the lesson](03-supporting-tools/04-compute-environments.md)

<a id="answer-1-3-5"></a>

## 1.3.5 · Read, Exchange and Serialize Data

| Check your understanding | Practice |
|---|---|
| Why check the score after the structural round trip? | Construct a valid request from the third row and one invalid variant with a leaked target field. Predict the two outcomes of validation. |

A value can be syntactically valid yet arrive with the wrong meaning or order. The valid request is `{"schema":"pre-call-v1","prior_contacts":1,"channel":"email"}` and displays 33.0%. Adding `subscribed_within_7d` violates the exact-field contract and returns HTTP 400.

[Return to the lesson](03-supporting-tools/05-read-exchange-and-serialize.md)
