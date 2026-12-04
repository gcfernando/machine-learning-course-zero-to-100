<!-- node-id: 35; role: chapter -->
# Survival and Time-to-Event Analysis
<!-- learning-navigation: start 35 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 1 of 7 in this chapter**
> 📍 Course step 530 of 579 · Current chapter overview 35
>
> **[Next → 35.1 Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation)**
>
> [← Previous · 34.4.3 Return a Set of Plausible Classes](../34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 35 top -->

> [!NOTE]
> Follow a fleet from entry until failure or the end of observation. Work through risk sets by hand before fitting the model.

- [35.1 Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md)
- [35.1.1 Define the Risk Set and Observation Window](01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md)
- [35.2 Estimation and Modeling](02-estimation-and-modeling/README.md)
- [35.2.1 Estimate Survival and Fit a Cox Model](02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md)
- [35.3 Evaluation Under Censoring](03-evaluation-under-censoring/README.md)
- [35.3.1 Compare Models at a Declared Horizon](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md)

[Fit a one-variable Cox model and compute the Kaplan–Meier curve](fleet.py).

## Sources and review

[scikit-survival evaluation guide](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

## Interpreting the fitted fleet lab

The eight-asset lab estimates an in-sample Kaplan–Meier curve and a one-covariate Cox model. It assumes common entry at day zero, distinct observed exit times, a fixed baseline maintenance indicator and non-informative censoring conditional on the modeled covariate. The Cox interpretation also assumes a proportional hazard ratio over follow-up. Its fitted curves support a calculation check on this fixture. Generalization and model comparison require separate evaluation data and a censoring model with support through the declared horizon. The maintenance indicator is an observational feature, so its fitted association alone supplies no causal treatment-effect claim.

[Evaluate two frozen predictors on80held-out machines](heldout-comparison.md),including censoring support,IPCW Brier,discrimination,calibration andindependent arithmetic checks.
<!-- learning-navigation: start 35 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 1 of 7 in this chapter**
> 📍 Course step 530 of 579 · Current chapter overview 35
>
> **[Next → 35.1 Time-to-Event Data and Observation](01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation)**
>
> [← Previous · 34.4.3 Return a Set of Plausible Classes](../34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 35 bottom -->
