# Chapter 02 verification and scope

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

All five topics and fifteen sections have matching original diagrams and code, a task on changed inputs, a separately linked key, an explicit fresh retry and readiness criteria. Twenty worked script commands executed successfully. Forty-two independent calculation assertions check task and retry values. The contact sheet of all twenty diagrams was visually inspected for matching labels and clipping. Evidence is in evidence/runs.json, evidence/quiz-runs.json and evidence/figure-contact.png.

Run `python 02-mathematical-foundations/evidence/verify.py` from the course root for the changed-input calculations. Install numpy==2.2.3 and scipy==1.15.1 first. The numerical scripts use float64. Explicit tolerances accompany the finite-difference and reference calculations. Fixtures, source hashes and observed outputs identify the actual runs.

The chapter author performed ML, tutor, Python, graphics, graph and page-composition passes within one agent. This is an author review. Independent beginner review and narrow-screen browser rendering remain pending. The chapter is a compact introduction. Proofs of SVD optimality, convergence and strong duality, full autodifferentiation implementation, and empirical BFGS versus proximal performance studies require further depth. Definitions and first calculations are present, while mastery of those advanced extensions has not been demonstrated by the current quizzes. The chapter should carry a worked/draft review status until integrated review is complete.

The normal-equation example uses an SVD least-squares solve; duplicated columns are retained intentionally to show non-identification. Numerical agreement alone does not establish feature validity or evaluation integrity. Later chapters supply the prediction-time and split contracts.
