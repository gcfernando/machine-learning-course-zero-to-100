# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-32"></a>

## 32 · Getting started from zero

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does a saved program participate when you submit two numbers or names in a form? | Imagine entering a count in a form for the first time. Follow the saved file that turns the submitted values into a response. |
| Practice | How would you check a pre-call prediction without writing a model from scratch? | Open the lesson’s runnable client, enter a known count and channel, and compare the displayed percentage, action and version with the saved example response. |

**Project check.** The output includes `rejected` = `2`.

[Return to the lesson](README.md#getting-started-from-zero)

<a id="answer-32-1"></a>

## 32.1 · Find a saved program

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is the difference between the program file and the model artifact? | Find the program and the frozen model as separate files. The program tells the computer what to do with the saved numbers. |
| Practice | Two files are named README.md. What makes a reference to the starter program unambiguous? | Use a path relative to the course root and include the actual program filename. A basename alone does not identify a nested file. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-files-and-folders/solutions/32-1.md).

[Return to the lesson](01-files-and-folders/README.md#find-a-saved-program)

<a id="answer-32-1-1"></a>

## 32.1.1 · Open and save a course project

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which part of examples/hello.py locates the folder, and which part names the program? | The folder is `examples` and the program is `hello.py`. The slash separates the two parts of its path. |
| Practice | Save hello.py with a new message of your choice. Close and reopen the saved file. Write its path and the exact words you expect Python to print. If you see the old message, what will you check first? | For example, save `print("Hello again")` in `examples/hello.py`. The expected output is `Hello again`. Reopen the saved file to verify the text and extension. From the course folder, `python examples/hello.py` must point to that same copy. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-files-and-folders/solutions/32-1-1.md).

[Return to the lesson](01-files-and-folders/01-open-and-save.md#open-and-save-a-course-project)

<a id="answer-32-2"></a>

## 32.2 · Check that your interpreter runs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What simple test would show that an interpreter is running the intended project? | First run a tiny saved program, then list the call-table experiments using the same interpreter. |
| Practice | Why check the Python executable before investigating an import error in a lesson? | Different interpreters can have different packages. Identify the running interpreter, then check whether the required dependency was installed for it. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-python-setup/solutions/32-2.md).

[Return to the lesson](02-python-setup/README.md#check-that-your-interpreter-runs)

<a id="answer-32-2-1"></a>

## 32.2.1 · Verify the interpreter and run a script

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should you verify when a saved script runs but reports a missing package? | A correct interpreter needs the project's installed libraries. Verify its version and path before diagnosing a model-loading problem. |
| Practice | The terminal says it cannot open the lesson script. Does that establish that Python itself is missing? | No. An interpreter can run and still receive a wrong path. Check its version, working directory and the script’s relative path separately. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-python-setup/solutions/32-2-1.md).

[Return to the lesson](02-python-setup/01-verify-and-run.md#verify-the-interpreter-and-run-a-script)

<a id="answer-32-3"></a>

## 32.3 · Choose an action from an item count

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does a cutoff turn a score into an action? | A cutoff turns one number into a decision. Calculate a decision for a recorded request and compare it with the displayed action. |
| Practice | A fixed rule recommends review at three or more items. What happens for counts 2, 3 and 4? | Two stays below the cutoff. Three and four trigger review because the equality case is included. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-first-prediction/solutions/32-3.md).

[Return to the lesson](03-first-prediction/README.md#choose-an-action-from-an-item-count)

<a id="answer-32-3-1"></a>

## 32.3.1 · Predict with a threshold rule

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What action follows from a probability of 0.33 and a cutoff of 0.1? | Contact, because 0.33 exceeds 0.1. The probability stays about 33%, whether or not you choose that cutoff. |
| Practice | If the demo policy contacts at probability at least 0.1, what should happen for constructed probabilities 0.09 and 0.10? | Skip at 0.09 and contact at 0.10. Checking equality makes the threshold convention explicit. |

**Interpretation.** A score of about 0.33 exceeds the project's 0.1 threshold. Write down the comparison before trying a different threshold by hand.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-first-prediction/solutions/32-3-1.md).

[Return to the lesson](03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

<a id="answer-32-3-2"></a>

## 32.3.2 · Learn a rule from examples

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does a learned rule differ from a constant reference learned from training counts? | A learned rule uses examples to choose its numbers. Compare its final error with a rule that always uses the training fraction. |
| Practice | What makes choosing a cutoff from labeled training examples different from receiving a fixed cutoff in a specification? | A learned cutoff depends on observed training labels and needs validation on new data. A specified cutoff can be implemented directly and checked against its rule. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-first-prediction/solutions/32-3-2.md).

[Return to the lesson](03-first-prediction/02-learn-a-rule.md#learn-a-rule-from-examples)

<a id="answer-32-4"></a>

## 32.4 · Plan a useful second attempt

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why change only one form input during a retry? | Change one input at a time on a retry. A blank phone count and zero contacts make a revealing first pair of probes. |
| Practice | You can reproduce the displayed probability but cannot explain why the action is contact. Which part should your second attempt isolate? | Keep the probability fixed and compare it with the policy threshold. Repeat with an illustrative probability just below the cutoff. |

**Project check.** The output includes `stored_replacement` = `3.0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-entry-diagnostic/README.md).

[Return to the lesson](04-entry-diagnostic/README.md#plan-a-useful-second-attempt)

<a id="answer-32-4-1"></a>

## 32.4.1 · Choose a starting lesson

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How would you choose which starter lesson to revisit after an error? | Use the first failed step to choose where to restart: a file path, an input type, a prediction or its interpretation. |
| Practice | A learner can find and execute the script but mistakes 0.33 for 0.33%. What should they practice next? | Practice converting a probability to a percentage: 0.33 × 100 = 33%. The failed step is interpretation, rather than locating or running the file. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-entry-diagnostic/01-choose-a-starting-lesson.md).

[Return to the lesson](04-entry-diagnostic/01-choose-a-starting-lesson.md#choose-a-starting-lesson)
