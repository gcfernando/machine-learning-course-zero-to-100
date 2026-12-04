# Machine Learning Zero to 100 Curriculum

<!-- page-design: reference -->

> [!NOTE]
> **🟦 Source reference · Use this document to look up the supplied curriculum or its source map. The course route lists the lessons in study order.**
>
> **[📚 Chapter 00–40 route](../course-route.md)** · [🧭 How to navigate](../reading-guide.md)

<!-- /page-design -->


This course is written for someone starting from zero. You can begin even if you have never written Python, read a formula, or trained a model. Start with a familiar question and a few small numbers. Work through each skill until you can use it in a real project.

**Curriculum version 3.1.** This file defines what to teach, in what order, and what the learner must demonstrate. The companion [ML_PROMPT.txt](production-brief.md) defines how to build, review, verify, and package the course. Read both. The [source map](#c4-original-pdf-elements-preserved-in-version-20) in Appendix C preserves the historical 19-page PDF coverage for builds using only these two inputs.

## Table of Contents

Start at [§0.2](#02-exact-default-path-for-absolute-beginners). The index uses stable chapter numbers.

- [0. Start Here and Choose a Learning Path](#0-start-here-and-choose-a-learning-path)
  - [0.1 How the Course Is Organized](#01-how-the-course-is-organized)
  - [0.2 Exact Default Path for Absolute Beginners](#02-exact-default-path-for-absolute-beginners)
  - [0.3 Specialization Paths](#03-specialization-paths)
  - [0.4 Connected Checkpoints and Projects](#04-connected-checkpoints-and-projects)
  - [0.5 Visuals and Python at Every Learning Level](#05-visuals-and-python-at-every-learning-level)
  - [0.6 How to Teach Someone Who Has Never Studied Math](#06-how-to-teach-someone-who-has-never-studied-math)
  - [0.7 Course Production and Review](#07-course-production-and-review)
- [1. Prerequisites: Programming and Tooling](#1-prerequisites-programming-and-tooling)
  - [1.1 Python for Machine Learning](#11-python-for-machine-learning)
  - [1.2 Core Scientific Libraries](#12-core-scientific-libraries)
  - [1.3 Supporting Tools](#13-supporting-tools)
- [2. Mathematical Foundations](#2-mathematical-foundations)
  - [2.1 Linear Algebra](#21-linear-algebra)
  - [2.2 Calculus](#22-calculus)
  - [2.3 Optimization Foundations](#23-optimization-foundations)
  - [2.4 Information Theory](#24-information-theory)
  - [2.5 Numerical Computing](#25-numerical-computing)
- [3. Probability and Statistics](#3-probability-and-statistics)
  - [3.1 Probability Theory](#31-probability-theory)
  - [3.2 Descriptive Statistics](#32-descriptive-statistics)
  - [3.3 Inferential Statistics](#33-inferential-statistics)
  - [3.4 Bayesian Statistics](#34-bayesian-statistics)
  - [3.5 Causal Inference (Optional / Advanced)](#scope-causal-inference)
- [4. Machine Learning Fundamentals](#4-machine-learning-fundamentals)
  - [4.1 What Is Machine Learning?](#41-what-is-machine-learning)
  - [4.2 Learning Paradigms](#42-learning-paradigms)
  - [4.3 Supervised Task Types](#43-supervised-task-types)
  - [4.4 Core Concepts of Learning](#44-core-concepts-of-learning)
  - [4.5 The Machine Learning Lifecycle](#45-the-machine-learning-lifecycle)
- [5. Problem Framing and Data Collection](#5-problem-framing-and-data-collection)
  - [5.1 Problem Definition](#51-problem-definition)
  - [5.2 Data Collection](#52-data-collection)
- [6. Exploratory Data Analysis (EDA)](#6-exploratory-data-analysis-eda)
  - [6.1 Goals of EDA](#61-goals-of-eda)
  - [6.2 Understanding Data Types](#62-understanding-data-types)
  - [6.3 Univariate Analysis](#63-univariate-analysis)
  - [6.4 Bivariate and Multivariate Analysis](#64-bivariate-and-multivariate-analysis)
  - [6.5 Specialized EDA](#65-specialized-eda)
  - [6.6 EDA Tooling](#66-eda-tooling)
- [7. Data Cleaning and Preprocessing](#7-data-cleaning-and-preprocessing)
  - [7.1 Handling Missing Values](#71-handling-missing-values)
  - [7.2 Removing Duplicates](#72-removing-duplicates)
  - [7.3 Fixing Inconsistent Data](#73-fixing-inconsistent-data)
  - [7.4 Handling Outliers](#74-handling-outliers)
  - [7.5 Cleaning Specific Data Types](#75-cleaning-specific-data-types)
  - [7.6 Handling Imbalanced Data](#76-handling-imbalanced-data)
- [8. Feature Engineering and Feature Selection](#8-feature-engineering-and-feature-selection)
  - [8.1 Encoding Categorical Data](#81-encoding-categorical-data)
  - [8.2 Feature Scaling and Transformation](#82-feature-scaling-and-transformation)
  - [8.3 Feature Construction](#83-feature-construction)
  - [8.4 Choosing a Transformation Technique](#84-choosing-a-transformation-technique)
  - [8.5 Feature Selection](#85-feature-selection)
  - [8.6 Dimensionality Reduction as Feature Engineering](#86-dimensionality-reduction-as-feature-engineering)
  - [8.7 Preprocessing Pipelines](#87-preprocessing-pipelines)
- [9. Data Splitting, Validation Strategy, and Data Leakage](#9-data-splitting-validation-strategy-and-data-leakage)
  - [9.1 Purpose of Each Split](#91-purpose-of-each-split)
  - [9.2 Hold-Out Splitting](#92-hold-out-splitting)
  - [9.3 Cross-Validation](#93-cross-validation)
  - [9.4 Data Leakage](#94-data-leakage)
  - [9.5 Distribution Considerations](#95-distribution-considerations)
- [10. Supervised Learning](#10-supervised-learning)
  - [10.1 Baselines](#101-baselines)
  - [10.2 Linear Models for Regression](#102-linear-models-for-regression)
  - [10.3 Linear Models for Classification](#103-linear-models-for-classification)
  - [10.4 Instance-Based Learning](#104-instance-based-learning)
  - [10.5 Probabilistic Models](#105-probabilistic-models)
  - [10.6 Support Vector Machines (SVM)](#106-support-vector-machines-svm)
  - [10.7 Decision Trees](#107-decision-trees)
  - [10.8 Multi-Class and Multi-Label Strategies](#108-multi-class-and-multi-label-strategies)
  - [10.9 Algorithm Selection Guide (Classical Supervised Learning)](#109-algorithm-selection-guide-classical-supervised-learning)
- [11. Ensemble Learning](#11-ensemble-learning)
  - [11.1 Ensemble Principles](#111-ensemble-principles)
  - [11.2 Bagging](#112-bagging)
  - [11.3 Boosting](#113-boosting)
  - [11.4 Stacking and Blending](#114-stacking-and-blending)
  - [11.5 Practical Considerations](#115-practical-considerations)
- [12. Unsupervised Learning](#12-unsupervised-learning)
  - [12.1 Clustering](#121-clustering)
  - [12.2 Dimensionality Reduction](#122-dimensionality-reduction)
  - [12.3 Anomaly and Outlier Detection](#123-anomaly-and-outlier-detection)
  - [12.4 Association Rule Mining](#124-association-rule-mining)
  - [12.5 Density Estimation](#125-density-estimation)
  - [12.6 Unsupervised Algorithm Summary](#126-unsupervised-algorithm-summary)
- [13. Semi-Supervised and Self-Supervised Learning](#13-semi-supervised-and-self-supervised-learning)
  - [13.1 Semi-Supervised Learning](#131-semi-supervised-learning)
  - [13.2 Self-Supervised Learning](#132-self-supervised-learning)
  - [13.3 Related Learning Settings](#133-related-learning-settings)
- [14. Model Training and Optimization](#14-model-training-and-optimization)
  - [14.1 Loss Functions](#141-loss-functions)
  - [14.2 Optimization Algorithms](#142-optimization-algorithms)
  - [14.3 Regularization Techniques](#143-regularization-techniques)
  - [14.4 Hyperparameter Optimization](#144-hyperparameter-optimization)
  - [14.5 Training Workflow and Diagnostics](#145-training-workflow-and-diagnostics)
- [15. Model Evaluation, Selection, and Comparison](#15-model-evaluation-selection-and-comparison)
  - [15.1 Classification Metrics](#151-classification-metrics)
  - [15.2 Regression Metrics](#152-regression-metrics)
  - [15.3 Metrics for Other Tasks](#153-metrics-for-other-tasks)
  - [15.4 Visualization for Model Evaluation](#154-visualization-for-model-evaluation)
  - [15.5 Error Analysis](#155-error-analysis)
  - [15.6 Model Selection and Comparison](#156-model-selection-and-comparison)
  - [15.7 Robustness and Reliability Testing](#157-robustness-and-reliability-testing)
  - [15.8 Offline vs. Online Evaluation](#158-offline-vs-online-evaluation)
- [16. Interpretability and Explainable AI (XAI)](#16-interpretability-and-explainable-ai-xai)
  - [16.1 Foundations](#161-foundations)
  - [16.2 Intrinsically Interpretable Models](#162-intrinsically-interpretable-models)
  - [16.3 Global Model-Agnostic Methods](#163-global-model-agnostic-methods)
  - [16.4 Local Explanation Methods](#164-local-explanation-methods)
  - [16.5 Deep Learning Interpretability](#165-deep-learning-interpretability)
  - [16.6 Limitations and Good Practice](#166-limitations-and-good-practice)
- [17. Responsible AI: Fairness, Privacy, and Security](#17-responsible-ai-fairness-privacy-and-security)
  - [17.1 Ethics and Governance](#171-ethics-and-governance)
  - [17.2 Fairness and Bias](#172-fairness-and-bias)
  - [17.3 Privacy](#173-privacy)
  - [17.4 Security of ML Systems](#174-security-of-ml-systems)
  - [17.5 Safety and Robustness](#175-safety-and-robustness)
- [18. Deep Learning](#18-deep-learning)
  - [18.1 Neural Network Fundamentals](#181-neural-network-fundamentals)
  - [18.2 Deep Learning Frameworks](#182-deep-learning-frameworks)
  - [18.3 Training Deep Networks](#183-training-deep-networks)
  - [18.4 Convolutional Neural Networks (CNNs)](#184-convolutional-neural-networks-cnns)
  - [18.5 Sequence Models](#185-sequence-models)
  - [18.6 Autoencoders and Representation Learning](#186-autoencoders-and-representation-learning)
  - [18.7 Graph Neural Networks (GNNs) (Specialized)](#187-graph-neural-networks-gnns-specialized)
  - [18.8 Transfer Learning and Fine-Tuning](#188-transfer-learning-and-fine-tuning)
  - [18.9 Deep Learning for Tabular Data (Specialized)](#189-deep-learning-for-tabular-data-specialized)
- [19. Time Series Analysis and Forecasting](#19-time-series-analysis-and-forecasting)
  - [19.1 Time Series Fundamentals](#191-time-series-fundamentals)
  - [19.2 Statistical Forecasting Methods](#192-statistical-forecasting-methods)
  - [19.3 Machine Learning for Forecasting](#193-machine-learning-for-forecasting)
  - [19.4 Deep Learning for Time Series](#194-deep-learning-for-time-series)
  - [19.5 Evaluation for Time Series](#195-evaluation-for-time-series)
  - [19.6 Time Series Anomaly Detection and Other Tasks](#196-time-series-anomaly-detection-and-other-tasks)
  - [19.7 Tools](#197-tools)
- [20. Natural Language Processing (NLP)](#20-natural-language-processing-nlp)
  - [20.1 Text Preprocessing](#201-text-preprocessing)
  - [20.2 Text Representation](#202-text-representation)
  - [20.3 Classical NLP Methods](#203-classical-nlp-methods)
  - [20.4 Neural and Transformer-Based NLP](#204-neural-and-transformer-based-nlp)
  - [20.5 Core NLP Tasks](#205-core-nlp-tasks)
  - [20.6 NLP Evaluation](#206-nlp-evaluation)
  - [20.7 Speech and Audio Processing (Optional)](#207-speech-and-audio-processing-optional)
  - [20.8 NLP Libraries](#208-nlp-libraries)
- [21. Computer Vision (CV)](#21-computer-vision-cv)
  - [21.1 Image Fundamentals](#211-image-fundamentals)
  - [21.2 Image Preprocessing and Augmentation](#212-image-preprocessing-and-augmentation)
  - [21.3 Core Vision Tasks](#213-core-vision-tasks)
  - [21.4 Video Understanding](#214-video-understanding)
  - [21.5 Multimodal Vision](#215-multimodal-vision)
  - [21.6 Deploying Vision Models](#216-deploying-vision-models)
- [22. Recommender Systems](#22-recommender-systems)
  - [22.1 Fundamentals](#221-fundamentals)
  - [22.2 Classical Approaches](#222-classical-approaches)
  - [22.3 Deep Learning for Recommendations](#223-deep-learning-for-recommendations)
  - [22.4 Candidate Retrieval and Vector Search](#224-candidate-retrieval-and-vector-search)
  - [22.5 Learning to Rank](#225-learning-to-rank)
  - [22.6 Evaluation](#226-evaluation)
  - [22.7 Advanced Topics (Optional)](#227-advanced-topics-optional)
- [23. Generative AI and Foundation Models](#23-generative-ai-and-foundation-models)
  - [23.1 Generative Modeling Foundations](#231-generative-modeling-foundations)
  - [23.2 Large Language Models (LLMs)](#232-large-language-models-llms)
  - [23.3 Adapting Foundation Models](#233-adapting-foundation-models)
  - [23.4 Multimodal Foundation Models](#234-multimodal-foundation-models)
  - [23.5 Evaluating Generative Models](#235-evaluating-generative-models)
  - [23.6 Other Generative Model Families](#236-other-generative-model-families)
  - [23.7 LLM Engineering and Operations (LLMOps)](#237-llm-engineering-and-operations-llmops)
  - [23.8 Risks and Responsible Use](#238-risks-and-responsible-use)
- [24. Reinforcement Learning](#24-reinforcement-learning)
  - [24.1 Key Concepts](#241-key-concepts)
  - [24.2 Mathematical Framework](#242-mathematical-framework)
  - [24.3 Dynamic Programming (Known Model)](#243-dynamic-programming-known-model)
  - [24.4 Model-Free Methods](#244-model-free-methods)
  - [24.5 Model-Based Methods](#245-model-based-methods)
  - [24.6 Advanced Topics (Optional)](#246-advanced-topics-optional)
  - [24.7 Applications and Tools](#247-applications-and-tools)
- [25. Machine Learning System Design](#25-machine-learning-system-design)
  - [25.1 System Design Process](#251-system-design-process)
  - [25.2 Architectural Patterns](#252-architectural-patterns)
  - [25.3 Data Infrastructure](#253-data-infrastructure)
  - [25.4 Non-Functional Requirements](#254-non-functional-requirements)
  - [25.5 Classic System Design Case Studies](#255-classic-system-design-case-studies)
- [26. MLOps and Machine Learning Engineering](#26-mlops-and-machine-learning-engineering)
  - [26.1 MLOps Foundations](#261-mlops-foundations)
  - [26.2 Software Engineering for ML](#262-software-engineering-for-ml)
  - [26.3 Versioning and Reproducibility](#263-versioning-and-reproducibility)
  - [26.4 ML Pipelines and Orchestration](#264-ml-pipelines-and-orchestration)
  - [26.5 CI/CD for Machine Learning](#265-cicd-for-machine-learning)
  - [26.6 Containers and Infrastructure](#266-containers-and-infrastructure)
  - [26.7 Governance and Documentation](#267-governance-and-documentation)
- [27. Model Deployment and Serving](#27-model-deployment-and-serving)
  - [27.1 Deployment Patterns](#271-deployment-patterns)
  - [27.2 Model Packaging and Serialization](#272-model-packaging-and-serialization)
  - [27.3 Serving Models via APIs](#273-serving-models-via-apis)
  - [27.4 Deployment Platforms](#274-deployment-platforms)
  - [27.5 Model Optimization for Inference](#275-model-optimization-for-inference)
  - [27.6 Safe Rollout Strategies](#276-safe-rollout-strategies)
  - [27.7 Serving Concerns](#277-serving-concerns)
- [28. Monitoring and Maintenance](#28-monitoring-and-maintenance)
  - [28.1 What to Monitor](#281-what-to-monitor)
  - [28.2 Drift Detection Methods](#282-drift-detection-methods)
  - [28.3 Alerting and Response](#283-alerting-and-response)
  - [28.4 Model Maintenance and Retraining](#284-model-maintenance-and-retraining)
  - [28.5 Visualization for Monitoring](#285-visualization-for-monitoring)
  - [28.6 Monitoring Tools](#286-monitoring-tools)
- [29. Distributed and Scalable Machine Learning](#29-distributed-and-scalable-machine-learning)
  - [29.1 Scaling Data Processing](#291-scaling-data-processing)
  - [29.2 Distributed Training](#292-distributed-training)
  - [29.3 Scaling Inference](#293-scaling-inference)
  - [29.4 Efficiency and Cost](#294-efficiency-and-cost)
- [30. Practice Datasets](#30-practice-datasets)
  - [30.1 How to Use These Datasets](#301-how-to-use-these-datasets)
  - [30.2 Tabular Classification Datasets](#302-tabular-classification-datasets)
  - [30.3 Tabular Regression Datasets](#303-tabular-regression-datasets)
  - [30.4 Image Datasets](#304-image-datasets)
  - [30.5 Unsupervised Learning Datasets](#305-unsupervised-learning-datasets)
  - [30.6 Data Cleaning Practice Datasets](#306-data-cleaning-practice-datasets)
  - [30.7 Additional Datasets by Domain](#307-additional-datasets-by-domain)
- [31. Practical Projects and Real-World Applications](#31-practical-projects-and-real-world-applications)
  - [31.1 Beginner Projects](#311-beginner-projects)
  - [31.2 Intermediate Projects](#312-intermediate-projects)
  - [31.3 Advanced / Production Projects](#scope-production-projects)
  - [31.4 Real-World Application Areas](#314-real-world-application-areas)
  - [31.5 Building a Portfolio and Professional Practice](#315-building-a-portfolio-and-professional-practice)
- [32. Getting Started From Zero](#32-getting-started-from-zero)
  - [32.1 Files, Folders and the Working Directory](#321-files-folders-and-the-working-directory)
  - [32.2 Python and Editor Setup](#322-python-and-editor-setup)
  - [32.3 First Prediction Exercise](#323-first-prediction-exercise)
  - [32.4 Entry Diagnostics and Study Planning](#324-entry-diagnostics-and-study-planning)
- [33. Elementary Mathematics for ML](#33-elementary-mathematics-for-ml)
  - [33.1 Arithmetic, Measurement and Rates](#331-arithmetic-measurement-and-rates)
  - [33.2 Algebra, Functions and Graphs](#332-algebra-functions-and-graphs)
  - [33.3 Notation and Mathematical Language](#333-notation-and-mathematical-language)
  - [33.4 Trigonometry and Complex Numbers](#334-trigonometry-and-complex-numbers)
  - [33.5 Reasoning and Proof](#335-reasoning-and-proof)
- [34. Probabilistic ML and Uncertainty](#34-probabilistic-ml-and-uncertainty)
  - [34.1 Uncertainty and Decisions](#341-uncertainty-and-decisions)
  - [34.2 Probabilistic Regression](#342-probabilistic-regression)
  - [34.3 Probabilistic Graphical Models](#343-probabilistic-graphical-models)
  - [34.4 Predictive Uncertainty Methods](#344-predictive-uncertainty-methods)
- [35. Survival and Time-to-Event Analysis](#35-survival-and-time-to-event-analysis)
  - [35.1 Time-to-Event Data and Observation](#351-time-to-event-data-and-observation)
  - [35.2 Estimation and Modeling](#352-estimation-and-modeling)
  - [35.3 Evaluation Under Censoring](#353-evaluation-under-censoring)
- [36. Search and Information Retrieval](#36-search-and-information-retrieval)
  - [36.1 Lexical Retrieval](#361-lexical-retrieval)
  - [36.2 Dense and Hybrid Retrieval](#362-dense-and-hybrid-retrieval)
  - [36.3 Retrieval Evaluation](#363-retrieval-evaluation)
- [37. Audio and Speech ML](#37-audio-and-speech-ml)
  - [37.1 Audio Signals and Representations](#371-audio-signals-and-representations)
  - [37.2 Audio and Speech Tasks](#372-audio-and-speech-tasks)
- [38. Research and Experimental Practice](#38-research-and-experimental-practice)
  - [38.1 Read and Plan](#381-read-and-plan)
  - [38.2 Execute and Report](#382-execute-and-report)
  - [38.3 Advanced Electives](#383-advanced-electives)
- [39. Mastery Assessments and Capstones](#39-mastery-assessments-and-capstones)
  - [39.1 Readiness and Spaced Review](#391-readiness-and-spaced-review)
  - [39.2 Reference Lessons](#392-reference-lessons)
  - [39.3 Required Capstones](#393-required-capstones)
  - [39.4 Specialization Projects](#394-specialization-projects)
- [40. Clean Your First Dataset](#40-clean-your-first-dataset)
  - [40.1 Read the Raw Order Files](#401-read-the-raw-order-files)
  - [40.2 Clean the Training File](#402-clean-the-training-file)
  - [40.3 Use the Same Rules on Later Orders](#403-use-the-same-rules-on-later-orders)
  - [40.4 Try One Without Copying the Walkthrough](#404-try-one-without-copying-the-walkthrough)
- [Appendix A: Machine Learning Algorithm Taxonomy](#appendix-a-machine-learning-algorithm-taxonomy)
- [Appendix B: Recommended Learning Resources](#appendix-b-recommended-learning-resources)
- [Appendix C: Changes from the Original Notes](#appendix-c-changes-from-the-original-notes)
- [Appendix D: Required Starter Fixtures](#appendix-d-required-starter-fixtures)
- [Appendix E: Beginner Glossary](#appendix-e-beginner-glossary)
- [Appendix F: Adoption of the Gap Reviews](#appendix-f-adoption-of-the-gap-reviews)

---

## 0. Start Here and Choose a Learning Path

Welcome. You can start this course if algebra, statistics, Python, and machine learning are all new to you. You only need to be able to open a file and follow the setup steps. The first example asks a familiar question about an order. You will count a few values by hand, run a small program, and see what it got right. Later you will learn how a model chooses a rule from examples, how to check it, and how to use it in a real project.

### 0.1 How the Course Is Organized

- The root `README.md` is the course welcome page. It explains the idea, shows Start Here, and links to every chapter, the default path, and the glossary.
- **Every chapter, topic, and section starts on its own Markdown page.** Chapter and topic directories open with `README.md`. The chapter page explains the whole chapter and links its topics. A topic README groups its subtopics under local headings. Each section is its own Markdown file and places its subsections under local headings. The manifest links every node to its file and anchor.
- In this syllabus, numbered H2 headings are chapters, H3 headings are topics, H4 headings are sections, and lower numbered instructional headings identify subsections. In generated documents, use the node heading and ID convention in `ML_PROMPT.txt` so coverage can be checked. Supporting captions, hints, and navigation do not count as additional curriculum nodes.
- Existing IDs stay stable. Chapters 32–33 come early in the beginner path. Chapter 40 is the shared data-cleaning project. Chapters 34–38 extend particular learning paths. Numeric chapter order is an inventory. Follow §0.2 for the study order.
- Every topic, subtopic, section, and subsection in the generated course must show a teaching image and a complete runnable Python example using the same data and results. Match images and runnable code to the local objective. A shared project can provide longer integration practice.
- Every instructional unit has an observable outcome, an exact prerequisite or short bridge, and a way to check understanding. Use estimates for study time and label them as estimates.

### 0.2 Exact Default Path for Absolute Beginners

Follow the sections in the stated order. A reference such as §7.1 means the topic introduction. When a named core section contains advanced material, give it a clearly labeled extension after the required worked example. Other syllabus material remains available through the chapter navigation and named specializations. Each core phase includes its practice, solution, and a reassessment on different inputs.

| Phase | Required teaching order | Evidence that the learner can continue |
|---|---|---|
| 1. Set up and make a first prediction | §§32.1.1, 32.2.1, 33.1.1, 32.3.1, 32.3.2; use §32.4.1 for placement | Find the folder, run a script, count correct predictions out of the total, and explain how a hand-written rule differs from one chosen using training rows. |
| 2. Read a table, formula, and program | §§33.2.1, 33.3.1, 1.1.1, 1.1.3, 1.2.1–1.2.3, 1.3.2, 1.3.3, 1.3.5. Begin with the file and array examples. | Read a row, column, graph, and simple expression; explain a loop and a function; load a table; recover from a file or interpreter error. |
| 3. Clean data without seeing the answers | §§4.1, 4.3, 4.4.1–4.4.2, 4.5.1, 5.1.1–5.1.5, 5.2.4, 5.2.6, 5.2.8, 9.1, 9.2.1–9.2.2, 9.3.2, 9.3.4, 9.3.5, 9.4.1–9.4.2, 6.1.1, 6.2.1, 6.3, 7.1.1–7.1.3, 7.2.1–7.2.2, 7.3.1, 7.3.1.1, 7.3.2–7.3.3, 7.4.1–7.4.3, 7.5.2–7.5.3, 8.1.1–8.1.2, 8.2.1–8.2.2, 8.7.1; complete Chapter 40 | Compare raw and cleaned rows, validate a join, lock the right split for the task, preserve a real unusual reading, and reuse the saved cleaning rules on new input. |
| 4. Fit, compare, and evaluate | §§2.1.1, 2.1.4, 3.1.1–3.1.2, 3.2, 3.3.1–3.3.6, 9.3.1, 9.3.6, 9.4.3, 10.1, 10.2.1, 10.2.6, 10.3.1, 10.7, 11.2.2, 12.1.1, 14.1.1–14.1.2, 14.4.2, 14.5.1, 7.6.1, 15.1.1–15.1.6, 15.2.1, 15.5, 15.6.1, 15.7, 15.8, 15.8.1; complete §39.3.1 | Compare a baseline, a model and a decision rule. Keep fitting, calibration, threshold selection and final evaluation on the right data. Check experiment records, explain which outcomes are visible, and account for a human review queue. |
| 5. Explain and check a neural model | §§16.1, 16.3, 16.6.1, 17.1, 17.2.1, 17.2.5, 17.3, 2.2.1–2.2.2, 2.2.5, 2.3.2, 18.1.1–18.1.5, 18.3.6 | Read a small fairness slice, explain what a model explanation can support, trace one neural update, and verify that a saved model still gives the same prediction. |
| 6. Serve and maintain a local model | §§25.1, 25.2, 25.4.1, 26.2.1, 26.3, 26.4, 26.4.1, 26.5.1, 27.1, 27.1.1, 27.2–27.3, 27.6, 27.7.1, 28.1.1–28.1.4, 28.3.1, 28.4; complete §39.3.2 | Run the local service, diagnose invalid input, check a schema change, reconcile a retried batch and its later labels, distinguish drift from a confirmed performance problem, and demonstrate rollback. |

Use §39.1 at the end of each phase. A required safety or validity check must pass even if the total exercise score is high. A learner with experience may demonstrate the earlier outcome instead of rereading it. No learner needs prior algebra, calculus, or Python to start Phase 1. Teach only the arithmetic and notation needed at the point of use before asking for formal reasoning.

### 0.3 Specialization Paths

- **Data science and experimentation.** After Phase 4, take Chapters 3, 19, 34, and 35 at the desired depth. Compare experiments, forecasts, predictive ranges, and time-to-event decisions. For specialization work, compare split conformal intervals with classification sets in §34.4 and complete the partial-pooling exercise in §34.2.3. After the corresponding modeling lessons, try counts with many zeros in §10.2.7 and ordered-class errors in §15.3.1.
- **ML engineering and systems.** After Phase 6, take the remaining systems and production lessons in Chapters 25–29. Measure throughput, latency, memory, or recovery before choosing infrastructure.
- **Deep learning and domain ML.** Finish Phase 5, then choose Chapter 20 (text), 21 (vision), 37 (audio, with §33.4), §18.7 (graphs), or Chapter 24 (reinforcement learning).
- **Search, recommendations, and generative AI.** Take §20.2 and Chapter 36 before §23.3.3, and §22.5 before the recommendations project. Finish core attention in §18.5 before advanced generation.
- **Research.** Take §33.5 and Chapter 38 after Phase 4. Add uncertainty in Chapter 34 and one domain to support a reproducible study.

### 0.4 Connected Checkpoints and Projects

Use Appendix D’s tiny first runnable fixtures for the opening lessons. Chapter 40 turns a small messy CSV into a checked set of inputs. Use Appendix D’s separate synthetic pre-call dataset contract for the main classical and local deployment capstones; do not make results from the little cleaning table do double duty as evidence about model quality.

| Checkpoint | Canonical evidence |
|---|---|
| START | Independent first run and small change, §§32.3.1–32.3.2 |
| CLEAN | Raw, accepted, quarantined, and evaluation records plus a saved rule, Chapter 40 |
| FIT | Stable least-squares or simple classifier exercise and a split proof, §§2.1.4, 9.4.3, 10.1–10.3 |
| DECIDE | One decision made under realistic class rates and costs, §§7.6.1, 15.1.5, 39.3.1 |
| EXPLAIN | A correctly scoped explanation and a checked model update, §§16.6.1, 18.1.5, 18.3.6 |
| SERVE | Two required capstones including schema failure, trusted reload, alerts, and rollback, §39.3 |

Record every checkpoint’s input, expected output, valid alternatives, execution evidence, and one independent transfer task. Before generating chapters in bulk, review the first run, one complete outlier/cleaning lesson, and an unfamiliar transfer task against the pilot rubric in the prompt.

### 0.5 Visuals and Python at Every Learning Level

Embed a locally stored image and a visible Python example under the actual heading for each topic, subtopic, section, and subsection. A topic page starts with its own pair. The referenced script or notebook may provide the full implementation. Reuse shared fixtures or helpers where helpful and give each node its own teaching purpose. A link to a child does not fulfill the parent’s pair.

Use one small set of values for the explanation, code, output, diagram and exercise demonstration. For a first outlier example, introduce a meter reading of 40 next to readings from 10 to 18. Plot those numbers with readable units. Run a small comparison and show which reading the rule asks the learner to review. Explain how to check the source before acting. Introduce the statistical terms only when the learner has a reason to use them.

A chart needs a readable scale, units, labels, and a sentence saying where to look. A diagram needs an order to follow and plain names for arrows and shapes. Captions describe the result and provide a text equivalent when the picture carries meaning. Use distinct shapes or marks as well as color. Python examples give the filename, folder, exact command, inputs, and expected output. Explain each new symbol and meaningful line, check an intermediate value, and show one change the learner can try. The node stays incomplete until code, figure, explanation, and expected values agree.

### 0.6 How to Teach Someone Who Has Never Studied Math

Ask a familiar question. Walk through a few numbers by hand, then show a picture using those same numbers. Use a short Python script to repeat the calculation. State what the result means and let the learner change one input. Only then introduce the exact technical term, symbol or formula if it helps. Explain necessary words at their first use. When a later lesson needs formal math, point to the exact earlier lesson and provide a small worked bridge. A beginner may understand why a model works before learning a proof.

Review each meaningful symbol, line, paragraph, example, image, and rendered page. Use natural English, familiar verbs, and one primary idea at a time. Explain paths, command prompts, syntax, inputs, outputs, units, and likely errors as they become relevant. Keep worked arithmetic and the matching code and figure close together. Split dense explanations into manageable steps and keep the full project code in linked runnable files.

At the end of an instructional unit, ask the learner to explain what happened, use the idea on a different small example, and check one likely failure. Before claiming practical readiness, ask them to choose a method in a fresh case, run it without hints, interpret the result, and justify the next step. Offer hints and a worked solution after the attempt and a new fixture for reassessment.

### 0.7 Course Production and Review

Use the six collaborating roles defined in the prompt. The ML Expert leads and resolves technical and scope questions. The ML Expert Tutor checks the language, learning order, and transfer exercise. The Graphics Expert Designer checks diagrams, captions, and visual concepts. The Graphs Expert Designer checks scales, data labels, calculations, and interpretation. The Python Expert verifies straightforward code and publishes its outputs. The Page Design Expert checks the integrated page and route through it. Share the verified fixture before making code, visuals, and prose. If it changes, recheck all dependent content and assessments. The prompt specifies how to record authentic multi-agent work or single-agent role reviews.

---

## 1. Prerequisites: Programming and Tooling

**Level:** Core · Beginner

**Chapter outcome.** Run, read, and debug a small Python program, then load a clean table.

### 1.1 Python for Machine Learning

#### 1.1.1 Language Fundamentals

- Data types, control flow, functions, and comprehensions
- Data structures: lists, tuples, dictionaries, sets
- Object-oriented programming: classes, inheritance, dataclasses
- Modules, packages, and virtual environments (`venv`, `conda`, `uv`, `poetry`)
- Error handling, logging, and type hints
- Iterators, generators, and context managers
- Writing tests with `pytest`

#### 1.1.2 Writing Efficient Numerical Code

- Vectorization rather than Python loops
- Memory layout, `dtype` choice, and numerical precision (float32 vs. float64)
- Profiling (`cProfile`, `line_profiler`) and basic parallelism (`multiprocessing`, `joblib`)

#### 1.1.3 Trace, Debug and Test a Python Program

- Run a short data transform from a file, inspect a traceback, and fix a path, import or type error. Use debugger breakpoints, a minimal reproduction, a targeted unit test, and basic logging. Compare lists and dictionaries as data structures and give simple time and memory complexity estimates.

### 1.2 Core Scientific Libraries

#### 1.2.1 NumPy

- `ndarray`, shapes, indexing, slicing, broadcasting
- Linear algebra (`numpy.linalg`) and random number generation (`numpy.random.default_rng`)

#### 1.2.2 pandas and Polars

- `Series` and `DataFrame`; selection, filtering, `groupby`, `merge`/`join`, `pivot`, and reshaping
- Missing-value handling, string methods, and datetime operations
- Polars as a fast, columnar, lazily evaluated alternative for large tables

#### 1.2.3 Visualization Libraries

- Matplotlib (figure/axes model), Seaborn (statistical plots), Plotly (interactive plots)

#### 1.2.4 Machine Learning Libraries

- **scikit-learn:** estimator API (`fit`/`predict`/`transform`), `Pipeline`, `ColumnTransformer`, model selection utilities
- **Gradient boosting:** XGBoost, LightGBM, CatBoost
- **Deep learning:** PyTorch, TensorFlow/Keras, JAX
- **Statistics:** SciPy, statsmodels
- **NLP and foundation models:** Hugging Face `transformers`, `datasets`, `tokenizers`

#### 1.2.5 Reason About Array and Table Operations

- Trace shapes and dtypes across indexing and broadcasting, estimate dense versus sparse memory, and benchmark a loop and a vectorized implementation. Explain copying, views, and the difference between concurrency and parallelism.

### 1.3 Supporting Tools

#### 1.3.1 Development Environment

- Jupyter notebooks and their limits for production code
- An IDE (VS Code, PyCharm), linters and formatters (`ruff`, `black`)
- Command line basics: shell, file system, SSH

#### 1.3.2 Version Control and Collaboration

- Git: branching, merging, pull requests, code review
- Reproducibility: pinned dependencies, random seeds, configuration files

#### 1.3.3 Data Access

- SQL: `SELECT`, joins, aggregations, window functions, CTEs
- File formats: CSV, JSON, Parquet, Avro; databases (relational, NoSQL) and data warehouses

#### 1.3.4 Compute Environments

- CPUs vs. GPUs vs. TPUs; CUDA basics
- Cloud notebooks and managed ML platforms (AWS SageMaker, Google Vertex AI, Azure ML)

#### 1.3.5 Read, Exchange and Serialize Data

- Use a small local HTTP or mock API, a CSV/JSON round trip, and a SQL aggregation before feature engineering. Check relative paths, data schemas, encoding and interpreter selection. Introduce serialization boundaries and trusted input handling.

---

## 2. Mathematical Foundations

**Level:** Core · Beginner to Intermediate (items marked *Advanced* are optional)

**Chapter outcome.** Use rows, columns, and tiny diagrams to calculate what a model does before introducing formal notation.

### 2.1 Linear Algebra

#### 2.1.1 Vectors and Matrices

- Scalars, vectors, matrices, tensors
- Vector operations: addition, scalar multiplication, dot product, norms ($L_1$, $L_2$, $L_\infty$)
- Matrix operations: multiplication, transpose, inverse, trace, determinant
- Special matrices: identity, diagonal, symmetric, orthogonal, positive (semi-)definite

#### 2.1.2 Vector Spaces

- Linear combinations, span, linear independence, basis, dimension
- Rank, column space, null space
- Projections and orthogonality; Gram–Schmidt process

#### 2.1.3 Matrix Decompositions

- Eigenvalues and eigenvectors; eigendecomposition
- Singular Value Decomposition (SVD): the basis of PCA, low-rank approximation, and latent factor models
- LU, QR, and Cholesky decompositions (solving linear systems, numerical stability)

#### 2.1.4 Linear Algebra in ML

- Data as a design matrix $X \in \mathbb{R}^{n \times d}$
- The normal equations for linear regression are $X^\top X\hat{\beta}=X^\top y$. The inverse formula $\hat{\beta}=(X^\top X)^{-1}X^\top y$ requires full column rank. Compare a full-rank and a duplicated-column design by hand, then solve with QR or SVD using a stable least-squares solver. Use the pseudoinverse for the minimum-norm solution when coefficients are underdetermined. [NumPy least squares](https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html)
- Covariance matrices, distance computations, embeddings

### 2.2 Calculus

#### 2.2.1 Single-Variable Calculus

- Limits, continuity, derivatives, chain rule
- Common derivatives (polynomials, exponentials, logarithms, sigmoid)

#### 2.2.2 Multivariable Calculus

- Partial derivatives, gradients, directional derivatives
- Jacobian and Hessian matrices
- Multivariable chain rule: the mathematical basis of backpropagation
- Taylor series approximation (first- and second-order)

#### 2.2.3 Integral Calculus

- Definite and indefinite integrals; integrals for expectations and probability densities

#### 2.2.4 Matrix Calculus

- Gradients of linear and quadratic forms: $\nabla_x (a^\top x) = a$, $\nabla_x (x^\top A x) = (A + A^\top)x$
- Automatic differentiation: forward mode vs. reverse mode

#### 2.2.5 Verify a Derivative Numerically

- Use an elementary loss to compute a finite difference, derivative and chain-rule gradient by hand, then reproduce all three with code. Check parameter and gradient shapes, and explain step-size trade-offs in a finite-difference check.

### 2.3 Optimization Foundations

#### 2.3.1 Optimization Problems

- Objective functions, decision variables, constraints
- Local vs. global minima, saddle points
- For a convex objective over a convex feasible set, every local minimizer is global. Existence and uniqueness require additional conditions. Give a convex example with an unattained infimum and a convex example with several minimizers. [Boyd and Vandenberghe, Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/)

#### 2.3.2 Gradient-Based Methods

- Gradient descent and the learning rate
- Stochastic and mini-batch gradient descent (covered in depth in [Module 14](#14-model-training-and-optimization))
- Second-order methods: Newton's method, quasi-Newton methods (BFGS, L-BFGS)

#### 2.3.3 Constrained Optimization

- Lagrange multipliers; KKT conditions (used in the SVM derivation)
- *Advanced:* duality, linear and quadratic programming

#### 2.3.4 Coordinate, Proximal and Stopping Methods

- Compare gradient descent, coordinate descent and a proximal update on a small objective with an L1 penalty. Explain convergence assumptions, poor conditioning, stopping criteria and diagnostic plots for progress or divergence.

### 2.4 Information Theory

- Entropy: $H(X) = -\sum_x p(x)\log p(x)$
- Cross-entropy: the standard classification loss
- Kullback–Leibler (KL) divergence: used in VAEs, knowledge distillation, and RLHF regularization
- Mutual information: used for feature selection and representation learning
- Information gain: the split criterion in decision trees

#### 2.4.1 Compute Information From a Small Joint Table

- Calculate joint and conditional entropy, information gain, and Jensen–Shannon divergence from small discrete distributions. Interpret mutual information, log units, and the KL convention for zero probabilities.

### 2.5 Numerical Computing

- Floating-point representation, overflow and underflow
- Numerically stable computation: the log-sum-exp trick, stable softmax
- Conditioning and numerical stability of matrix operations

#### 2.5.1 Check Stability With a Reference Calculation

- Compare naive and stable softmax or log-sum-exp on large magnitudes, and a conditioned and an ill-conditioned least-squares problem. State dtype and tolerance, and inspect numerical approximation errors.

---

## 3. Probability and Statistics

**Level:** Core · Beginner to Intermediate

**Chapter outcome.** Count outcomes, reason about variation, and explain what a comparison does or does not show.

### 3.1 Probability Theory

#### 3.1.1 Fundamentals

- Sample spaces, events, axioms of probability
- Conditional probability, independence, and conditional independence
- Law of total probability
- Bayes' theorem: $P(A \mid B) = \dfrac{P(B \mid A)\,P(A)}{P(B)}$

#### 3.1.2 Random Variables

- Discrete vs. continuous random variables
- PMF, PDF, CDF
- Expectation, variance, covariance, correlation
- Joint, marginal, and conditional distributions

#### 3.1.3 Common Probability Distributions

- **Discrete:** Bernoulli, binomial, categorical, multinomial, Poisson, geometric
- **Continuous:** uniform, normal (Gaussian), multivariate normal, exponential, gamma, beta, Student's t, chi-square
- Choosing a distribution to model data (counts, durations, proportions)

#### 3.1.4 Limit Theorems

- Law of large numbers
- Central limit theorem

#### 3.1.5 Conditional Expectation and Transformed Variables

- Compute conditional expectation from a table, apply the laws of total expectation and total variance, and introduce transformations and change of variables after the calculus prerequisites.

### 3.2 Descriptive Statistics

- Central tendency: mean, median, mode
- Dispersion: range, variance, standard deviation, interquartile range (IQR), median absolute deviation (MAD)
- Shape: skewness, kurtosis
- Percentiles and quantiles
- Correlation: Pearson (linear), Spearman and Kendall (rank-based, monotonic)

### 3.3 Inferential Statistics

#### 3.3.1 Sampling and Estimation

- Population vs. sample; sampling methods (simple random, stratified, cluster, systematic)
- Sampling bias and selection bias
- Point estimation: maximum likelihood estimation (MLE), maximum a posteriori (MAP)
- Bias and variance of estimators
- Confidence intervals; bootstrap resampling

#### 3.3.2 Hypothesis Testing

- Null and alternative hypotheses; p-values; significance level
- Type I and Type II errors; statistical power
- Common tests: t-tests, chi-square test of independence, ANOVA, Mann–Whitney U, Kolmogorov–Smirnov
- Multiple-comparison corrections (Bonferroni, Benjamini–Hochberg)
- Effect size vs. statistical significance

#### 3.3.3 Experimentation and A/B Testing

- Experiment design, randomization, sample-size calculation
- Online metrics, guardrail metrics, novelty effects
- *Advanced:* sequential testing, CUPED variance reduction, multi-armed bandits

#### 3.3.4 Sampling Distributions, Intervals and Resampling

- Simulate repeated samples and report coverage of a confidence-interval procedure. Compare paired, row-level and cluster-aware resampling, plus a permutation test with justified exchangeability. Link Chapter 34 for credible and prediction intervals.

#### 3.3.5 Design a Randomized Experiment

- Specify the randomization unit, clustering, interference, outcome horizon, guardrail, minimum detectable effect, sample size, and stopping protocol. Compare practical and statistical significance and explain consequences of repeated peeking.

#### 3.3.6 Check That an A/B Test Ran as Planned

- Run an A/A test by giving both assigned groups the same experience. Follow the records from assignment through exposure to outcome. Count distinct assigned units, compare the observed assignment ratio with the planned ratio, and check for losses or duplicate IDs at later steps.
- In a synthetic 50/50 experiment with 1,000 assignments, show why 620 versus 380 warrants investigation. Separately show an example with 500 assignments per group and missing exposure logs in only one arm. An A/A result without a detectable difference is a diagnostic. Report what you checked, whether an imbalance remains unexplained, and whether the effect estimate can be used. Teach the count check first and put the optional chi-square calculation after it. [Research on sample ratio mismatch](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/)

### 3.4 Bayesian Statistics

- Prior, likelihood, posterior; conjugate priors
- Bayesian inference vs. frequentist inference
- *Advanced:* Markov chain Monte Carlo (MCMC), variational inference, probabilistic programming (PyMC, Stan, NumPyro)

<a id="scope-causal-inference"></a>

### 3.5 Causal Inference (Optional / Advanced)

- Correlation vs. causation; confounding
- Potential outcomes framework; average treatment effect (ATE)
- Directed acyclic graphs (DAGs)
- Methods: randomized experiments, propensity score matching, difference-in-differences, instrumental variables, regression discontinuity
- Uplift modeling

#### 3.5.1 Identification, Estimation and Sensitivity

- Draw confounder, mediator and collider cases and explain Simpson's paradox, regression to the mean and pseudoreplication where appropriate. State identification, overlap and measurement assumptions. Teach backdoor adjustment, propensity weighting, doubly robust estimation, and sensitivities for difference-in-differences and instrumental variables. Include a case where observed data cannot identify the intended effect.

---

## 4. Machine Learning Fundamentals

**Level:** Core · Beginner

**Chapter outcome.** Recognize a prediction problem, separate learning from checking, and decide whether a simple rule is enough.

### 4.1 What Is Machine Learning?

- Definition: algorithms that improve their performance on a task through experience (data), rather than being explicitly programmed
- AI vs. ML vs. deep learning vs. data science
- When to use ML, and when rules or heuristics are better
- Typical applications: prediction, classification, ranking, clustering, generation, control

### 4.2 Learning Paradigms

This is an overview. Each paradigm has its own module later.

| Paradigm | Data | Goal | Example Algorithms | Module |
|---|---|---|---|---|
| Supervised learning | Labeled $(x, y)$ pairs | Predict $y$ from $x$ (regression or classification) | Linear/logistic regression, decision trees, random forest, SVM, KNN, Naive Bayes, gradient boosting (XGBoost, LightGBM) | [10](#10-supervised-learning) |
| Unsupervised learning | Unlabeled $x$ | Find structure: clusters, low-dimensional representations, anomalies, associations | K-Means, DBSCAN, hierarchical clustering, GMM, PCA, t-SNE, Isolation Forest, One-Class SVM, Apriori | [12](#12-unsupervised-learning) |
| Semi-supervised learning | Few labels plus many unlabeled examples | Use unlabeled data to improve a supervised model | Self-training, co-training, label propagation, S3VM | [13](#13-semi-supervised-and-self-supervised-learning) |
| Self-supervised learning | Unlabeled data with labels derived from the data itself | Learn general representations (pre-training) | Masked language modeling, next-token prediction, contrastive learning | [13](#13-semi-supervised-and-self-supervised-learning) |
| Reinforcement learning | Interaction with an environment (states, actions, rewards) | Learn a policy that maximizes cumulative reward | Q-learning, DQN, policy gradients, actor–critic, MCTS-based planning | [24](#24-reinforcement-learning) |

Related settings:

- **Online vs. batch learning:** incremental updates vs. training on a fixed dataset
- **Transfer learning:** reusing knowledge from a source task
- **Multi-task learning:** learning several related tasks jointly
- **Active learning:** the model chooses which examples to label
- **Federated learning:** training across decentralized data without centralizing it

### 4.3 Supervised Task Types

- **Regression:** continuous target (price, temperature)
- **Classification:** binary, multi-class, multi-label
- **Ordinal regression:** ordered categories (ratings)
- **Ranking:** ordering items (search, recommendations)
- **Structured prediction:** sequences, trees, segmentation masks

### 4.4 Core Concepts of Learning

#### 4.4.1 Formal Setup

- Features (inputs), targets (labels), instances (samples)
- Hypothesis space, model, parameters vs. hyperparameters
- Loss function, empirical risk minimization (ERM), the i.i.d. assumption

#### 4.4.2 Generalization

- Training error vs. generalization (test) error
- Underfitting and overfitting
- Bias–variance trade-off: expected error = bias² + variance + irreducible noise (for squared loss)
- Model capacity and complexity
- *Modern view:* double descent and the behavior of over-parameterized models

#### 4.4.3 Fundamental Limits and Principles

- No Free Lunch theorem: no algorithm is best for every problem
- Curse of dimensionality
- Occam's razor and inductive bias
- *Advanced:* PAC learning, VC dimension

#### 4.4.4 Parametric vs. Non-Parametric Models

- Parametric: fixed number of parameters (linear regression, logistic regression)
- Non-parametric: complexity grows with the data (KNN, decision trees, kernel methods)
- Discriminative models ($P(y \mid x)$) vs. generative models ($P(x, y)$ or $P(x)$)

#### 4.4.5 Expected Risk, Decisions and Learning Theory

- Compute empirical and expected risk for a simple hypothesis class. Compare Bayes decision rules under two error-cost matrices. Use examples to separate generalization, identifiability and consistency, and label sample complexity and generalization bounds as advanced depth.

### 4.5 The Machine Learning Lifecycle

The end-to-end workflow below follows the "Data Science Pipeline" from the original notes, reordered to prevent data leakage. Each stage is covered in detail in the module listed.

| # | Stage | Key Activities | Module |
|---|---|---|---|
| 1 | Problem definition | Business objective, ML task, metrics, constraints | [5](#5-problem-framing-and-data-collection) |
| 2 | Data collection | Sources, storage, metadata, privacy | [5](#5-problem-framing-and-data-collection) |
| 3 | Integrity checks and partitioning | Check schema, unit, identifiers, times and duplication semantics. Freeze the split that represents deployment | [9](#9-data-splitting-validation-strategy-and-data-leakage) |
| 4 | Development-data EDA | Investigate target behavior, distributions and quality on training or approved development data | [6](#6-exploratory-data-analysis-eda) |
| 5 | Data cleaning and preprocessing | Missing values, duplicates, inconsistencies, outliers | [7](#7-data-cleaning-and-preprocessing) |
| 6 | Feature engineering and selection | Encoding, scaling, transformations, new features, selection | [8](#8-feature-engineering-and-feature-selection) |
| 7 | Model selection and training | Baselines, candidate algorithms, hyperparameter tuning, cross-validation | [10](#10-supervised-learning)–[14](#14-model-training-and-optimization) |
| 8 | Model evaluation | Metrics, error analysis, comparison, final test | [15](#15-model-evaluation-selection-and-comparison) |
| 9 | Deployment | Packaging, APIs, serving infrastructure | [27](#27-model-deployment-and-serving) |
| 10 | Monitoring and maintenance | Drift detection, alerting, retraining | [28](#28-monitoring-and-maintenance) |

> **Evaluation boundary.** Apply predeclared integrity checks and deterministic schema rules as needed to construct the split. Reserve decision-driving EDA, feature selection, imputation, resampling, and model selection for development data. Fit learned preprocessing on the applicable training partition in each fold, then reuse it on validation or test rows. A predeclared stratified sampling procedure may use labels for allocation. That does not permit inspecting held-out outcomes to tune the workflow. [scikit-learn on leakage](https://scikit-learn.org/stable/common_pitfalls.html)

- The lifecycle is **iterative**, not linear: evaluation and monitoring feed back into data collection, features, and problem framing.
- Related process frameworks: CRISP-DM, Microsoft TDSP.

#### 4.5.1 Decide Whether ML Is Needed

- Frame a measurable decision, compare with a rule or current process, and choose a prediction horizon and review capacity. Record when data are insufficient, when a rule is adequate, and what evidence would justify deploying or retiring a model.

---

## 5. Problem Framing and Data Collection

**Level:** Core · Beginner

**Chapter outcome.** Turn a real question into a measurable decision and identify what could be known when the model acts.

### 5.1 Problem Definition

#### 5.1.1 Understanding the Problem

- Understand the **business problem** or **use case**: who uses the output, and what decision does it support?
- Understand the **domain knowledge** related to the data.
- Decide whether ML is needed at all, and establish a non-ML baseline (rules, heuristics, current process).

#### 5.1.2 Framing the ML Task

- Define the **objective** and map it to an ML task (classification, regression, clustering, ranking, forecasting, generation).
- Define the prediction target precisely, including the time at which a prediction is made and the information available at that time.
- Identify the unit of prediction (user, transaction, image, session).

#### 5.1.3 Success Metrics

- Identify **key performance metrics** (e.g., accuracy, RMSE, F1-score). Choosing metrics is covered in [Module 15](#15-model-evaluation-selection-and-comparison).
- Separate **business metrics** (revenue, churn, time saved) from **model metrics** (AUC, RMSE), and state how one is expected to drive the other.
- Define the minimum acceptable performance and the cost of each error type (false positives vs. false negatives).

#### 5.1.4 Constraints and Assumptions

- Set **constraints and assumptions**: available computing power, required accuracy, latency, throughput, budget, interpretability requirements, regulatory limits.
- Decide between offline (batch) and online (real-time) prediction.

#### 5.1.5 Draw the Prediction and Label Timeline

- Identify entity, observation, event time, feature availability, prediction cutoff, outcome horizon and label arrival. Check a concrete feature list at the cutoff and distinguish a prediction task from a decision or causal question.
- Mark the action that determines whether an outcome can ever be observed. Carry that timeline into the evaluation example in §15.8.1.

### 5.2 Data Collection

#### 5.2.1 Data Sources

- Identify **data sources**: databases, APIs, web scraping, files, logs, sensors, third-party vendors, public datasets.
- Gather **structured** (tables, CSVs), **semi-structured** (JSON, XML), and **unstructured** (text, images, audio, video) data.
- Respect website terms of service and `robots.txt` when scraping.

#### 5.2.2 Data Storage and Management

- Store data in a **centralized location**: local storage, cloud object storage, databases, data warehouses, data lakes and lakehouses.
- Track **metadata**: data type, size, collection method, source, owner, collection date.
- Data versioning and lineage (DVC, lakeFS, Delta Lake). See [Module 26](#26-mlops-and-machine-learning-engineering).
- Data catalogs and documentation (datasheets for datasets).

#### 5.2.3 Data Labeling and Annotation

- Labeling strategies: in-house experts, crowdsourcing, programmatic or weak supervision (labeling functions), model-assisted labeling
- Annotation guidelines; inter-annotator agreement (Cohen's kappa, Fleiss' kappa)
- Label noise and how to handle it
- Active learning to reduce labeling cost
- Synthetic data generation and data augmentation

#### 5.2.4 Data Quality Dimensions

- Accuracy, completeness, consistency, timeliness, validity, uniqueness
- Representativeness, sampling bias, and coverage of rare cases

#### 5.2.5 Data Privacy, Security, and Governance

- Handle **data privacy and security** concerns. Examples: GDPR (EU), HIPAA (US healthcare), CCPA/CPRA (California), and the EU AI Act for AI systems.
- Personally identifiable information (PII): minimization, anonymization, pseudonymization
- Consent, purpose limitation, retention policies, access control
- Privacy-enhancing techniques are covered in [Module 17](#17-responsible-ai-fairness-privacy-and-security).

#### 5.2.6 Build a Point-in-Time Dataset

- Give an example of event time versus arrival time, enforce a data contract, and check as-of joins, duplicates, late-arriving labels and data lineage. Explain idempotent ingestion and label revision where relevant.

#### 5.2.7 Audit Labels and Annotation Quality

- Design an annotation guide, record disagreements, adjudicate ambiguous cases, and perform a small label audit. Interpret agreement apart from label validity and plan acquisition based on coverage, bias and cost.

#### 5.2.8 Join Tables Without Changing What a Row Means

- Draw two small tables and say what one row in each represents. Start with one row per order and one expected row per store ID in the lookup table. Predict which rows will match and keep unmatched orders visible. Check key uniqueness and missing keys before the join, validate the expected match pattern, and reconcile row counts and unmatched keys afterward.
- In the worked fixture, three orders refer to stores `S1`, `S1`, and `S9`. A valid lookup has one row for `S1` and none for `S9`. A left join keeps three orders, two matched and one unmatched. An extra lookup row for `S1` can turn the same join into five rows. Make the unsafe join fail its many-to-one check. Include a separate missing-key case and a justified resolution for conflicting lookup rows. [pandas merge reference](https://pandas.pydata.org/pandas-docs/stable/generated/pandas.merge.html)

---

## 6. Exploratory Data Analysis (EDA)

**Level:** Core · Beginner

**Chapter outcome.** Use small tables and charts to understand training data and document what you choose to investigate.

### 6.1 Goals of EDA

- Understand **data distributions** (mean, median, skewness, etc.).
- Identify **trends, correlations, and patterns**.
- Detect **outliers and anomalies**.
- Check **feature relationships** and **multicollinearity**.
- Assess data quality: missing values, duplicates, inconsistent labels, impossible values.
- Understand the target: class balance, target distribution, label noise.
- Form hypotheses for feature engineering and modeling.

> **Note:** EDA and cleaning are iterative. A first pass of EDA reveals what needs cleaning. Further EDA after cleaning guides feature engineering. Do detailed, decision-driving EDA on the **training split**, so the test set stays truly unseen.

#### 6.1.1 Profile Development Data

- Run a train-only EDA notebook. Explain what each plot can support, document decisions and compare subgroup counts with uncertainty. Distinguish split-construction integrity checks from feature or model decisions influenced by outcomes.

### 6.2 Understanding Data Types

#### 6.2.1 Statistical Data Types

- **Numerical:** continuous (height) or discrete (counts)
- **Categorical:** nominal (color) or ordinal (low/medium/high)
- **Binary / Boolean**
- **Temporal:** dates, timestamps, durations
- **Text, image, audio, video, geospatial, graph, nested (JSON/XML)**

#### 6.2.2 Data Types, Common Issues, and Preprocessing Techniques

Expanded and corrected from the original reference table:

| Data Type | Example Values | Common Issues | Preprocessing Techniques |
|---|---|---|---|
| Numeric (int, float) | `42`, `3.14`, `-100`, `0.001` | Missing values, outliers, differing scales, skew | Imputation, outlier treatment, scaling or standardization, power/log transforms |
| Categorical (enum, labels) | `"Red"`, `"Blue"`, `"Yes"`, `"No"` | Inconsistent labels, rare categories, high cardinality | Label cleanup; one-hot encoding (nominal); ordinal encoding (ordered); target or frequency encoding (high cardinality) |
| Text (strings) | `"Hello"`, `"Data Science!"`, `"abc123"` | Special characters, case sensitivity, typos, encoding issues | Normalization, tokenization, TF-IDF, embeddings (see [Module 20](#20-natural-language-processing-nlp)) |
| Boolean (True/False) | `True`, `False`, `1`, `0`, `"Yes"`, `"No"` | Inconsistent representations, missing values | Standardize to 1/0; impute or add a missing-indicator |
| Large numbers (BigInt, long float) | `123456789012345`, `9.87654321e+10` | Heavy skew, precision and overflow issues, scale mismatch | Log transform, scaling, an appropriate `dtype` (int64/float64) |
| Datetime (timestamps, dates) | `"2024-02-10"`, `"10:30 AM"`, `1676025600` (Unix seconds) | Mixed formats, time zones, missing dates | Parse to `datetime`, normalize time zones, extract features (year, month, day, weekday, hour), cyclical encoding |
| Geospatial (lat/long, addresses) | `(37.7749, -122.4194)`, `"New York, USA"` | Irregular formats, missing data, invalid coordinates | Geocoding addresses to coordinates, distance features (haversine), spatial binning (geohash, H3) |
| Complex data (JSON, XML, dictionaries) | `{"name": "John", "age": 25}` | Nested structures, missing keys, schema changes | Flatten (`pandas.json_normalize`), extract relevant fields, validate the schema |
| Images (pixels, matrices) | `RGB(255, 0, 0)`, `[[0.1, 0.2], [0.3, 0.4]]` | Large size, varying resolution, lighting variation | Resize, normalize pixel values, augmentation, features from CNNs/ViTs or pre-trained embeddings |
| Audio (waves, spectrograms) | `.wav` file, `.mp3` file | Noise, varying length and sampling rate | Resampling, (log-)mel spectrograms, MFCC features, pre-trained audio embeddings |
| Video (frames, sequences) | `.mp4` file, sequence of images | Large storage, temporal dependencies | Frame sampling, per-frame CNN features with sequence models, 3D CNNs, video transformers |

> **Correction:** For video, the original listed only "CNNs/LSTMs". These are still valid, but 3D CNNs and transformer-based video models are now standard as well.

### 6.3 Univariate Analysis

- Summary statistics (`describe()`), unique counts, value frequencies
- Distribution shape: skewness, modality, heavy tails
- **Histograms and KDE plots:** check the data distribution
- **Box plots:** detect outliers
- **Bar charts / count plots:** categorical frequencies

### 6.4 Bivariate and Multivariate Analysis

- **Scatter plots:** see relationships between numerical features
- **Heatmaps:** visualize correlation matrices
- **Pair plots:** see how features interact
- Grouped box and violin plots (numeric vs. categorical)
- Cross-tabulations and stacked bar charts (categorical vs. categorical)
- Correlation measures: Pearson, Spearman, Cramér's V (categorical), point-biserial
- Multicollinearity diagnostics: correlation matrix, Variance Inflation Factor (VIF)

### 6.5 Specialized EDA

- **Time series:** line plots, seasonal decomposition, autocorrelation (ACF/PACF)
- **Text:** document length distributions, token frequencies, n-grams
- **Images:** sample grids, class balance, resolution and aspect-ratio distributions
- **Geospatial:** maps, density plots
- **High-dimensional data:** projections with PCA, t-SNE, or UMAP

### 6.6 EDA Tooling

- pandas, Seaborn, Plotly
- Automated profiling: ydata-profiling (formerly pandas-profiling), Sweetviz
- Data validation: Great Expectations, Pandera

---

## 7. Data Cleaning and Preprocessing

**Level:** Core · Beginner

**Chapter outcome.** Practice each cleaning technique in small examples, then combine the rules in Chapter 40.

Follow [Chapter 40](#40-clean-your-first-dataset) as the practical companion. The lab starts with raw order rows, reasons about each repair or flag, and applies the same saved rules to new rows.

> **Leakage reminder:** Every technique in this module that **learns from data** (means, medians, modes, KNN neighbors, outlier thresholds) must be fitted on the training set and applied to the validation and test sets. See [Module 9](#9-data-splitting-validation-strategy-and-data-leakage).

### 7.1 Handling Missing Values

Missing data can lead to **biased models** and incorrect analysis.

#### 7.1.1 Identifying Missing Values

- Check for missing values using `null` / `NaN` indicators (`df.isna().sum()`).
- Detect **disguised missing values**: placeholder codes such as `"?"`, `"unknown"`, `-999`, `0`, or empty strings.
- Visualize missingness patterns (e.g., the `missingno` library).

#### 7.1.2 Understanding Missingness Mechanisms

- **MCAR (Missing Completely At Random):** missingness is unrelated to any data.
- **MAR (Missing At Random):** conditional on observed information, the missingness mechanism does not additionally depend on the missing information.
- **MNAR (Missing Not At Random):** missingness can depend on unobserved values even after conditioning on observed data. For example, income may influence whether a person reports it even at fixed observed covariates.
- **Structural missingness:** the value does not exist, which is not the same as unrecorded (e.g., "pool quality" for a house without a pool).
- Observed data alone generally cannot identify the mechanism. Discuss how the estimand, modeling assumptions and sensitivity analyses affect the choice of strategy.

#### 7.1.3 Handling Strategies

##### 7.1.3.1 Removal

- **Listwise deletion:** drop rows with missing values. Safe mainly under MCAR with few missing rows.
- **Column removal:** drop columns with too many missing values that carry little information.

##### 7.1.3.2 Simple Imputation

- **Numerical data:** mean, median (robust to outliers), mode
- **Categorical data:** mode, or an `"Unknown"` / `"Missing"` placeholder category
- **Time-series data:** forward fill (`ffill`), backward fill (`bfill`), interpolation
  - Backward fill uses *future* values. Avoid it when the model must predict in real time.

##### 7.1.3.3 Advanced Imputation

- **KNN Imputer:** fills values from the nearest neighbors
- **Iterative / multivariate imputation** (MICE, `IterativeImputer`): models each feature from the others
- Model-based imputation; multiple imputation (for statistical inference)

##### 7.1.3.4 Missing-Indicator Features

- Add a binary `is_missing` flag. This is useful when missingness itself is informative (MNAR or structural).
- Some models handle missing values natively, for example XGBoost, LightGBM, and scikit-learn's `HistGradientBoosting*`.

### 7.2 Removing Duplicates

#### 7.2.1 Exact Duplicates

- Detect and **drop duplicate rows while keeping the first occurrence** (`df.drop_duplicates(keep="first")`).
- Check first that duplicates are errors and not legitimate repeated events (e.g., two identical purchases).

#### 7.2.2 Near-Duplicates

- **Standardize text case, remove extra spaces, and use fuzzy matching** if needed (Levenshtein distance, `rapidfuzz`).
- Record linkage and entity resolution for matching records across sources.
- Near-duplicate detection for text and images: MinHash/LSH, perceptual hashing, embedding similarity.

> **Split integrity.** Remove confirmed duplicate records using declared observation semantics and a deterministic rule. Preserve legitimate repeated events. If related records could leak entity identity or future information, group or partition them appropriately. Document how near-duplicate detection was fitted and what information it used.

### 7.3 Fixing Inconsistent Data

#### 7.3.1 Standardizing Formats

- **Convert date formats** (e.g., `MM/DD/YYYY` → ISO 8601 `YYYY-MM-DD`).
- **Convert text to lowercase and trim extra whitespace** (leading, trailing, repeated).
- **Make sure numerical values have consistent units** (e.g., kg vs. lb, Celsius vs. Fahrenheit, currency).
- Fix data types (numbers stored as strings, e.g., `"$4.99"` or `"10,000+"`).

##### 7.3.1.1 Import Values That Look Like Numbers or Dates

- Read a raw identifier such as `00123` as text. Use a named source format to interpret `1,25` as 1.25 in a numeric field, and a declared date format to distinguish day-first and month-first input. Keep a literal code such as `NA` when the source says it is valid. Convert a blank or another token to missing only where the field contract says to do so.
- Keep original values and parsing decisions in a row-level audit. Send uncertain formats or invalid values for review. Compare a default import with a declared import on the same tiny file and assert identifiers, numeric values, dates, and the total rows recovered. Use the independent fixture in §40.3.3. [pandas CSV reference](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)

#### 7.3.2 Fixing Typos and Spelling Variations

- **Standardize categorical variables** (e.g., `"Male"` vs. `"M"` → `"Male"`).
- Use mapping dictionaries, fuzzy matching, and controlled vocabularies.

#### 7.3.3 Validating Data

- Range and constraint checks (age ≥ 0, percentages between 0 and 100)
- Cross-field consistency (end date ≥ start date)
- Schema validation (Pandera, Great Expectations)

### 7.4 Handling Outliers

Outliers can distort statistics and predictions, especially for models sensitive to squared error or distances.

#### 7.4.1 Detection Methods

##### 7.4.1.1 Visual Methods

- **Box plots, histograms, and scatter plots:** inspect anomalies visually.

##### 7.4.1.2 Statistical Methods

- **Z-score method:** flag values more than 3 standard deviations from the mean: $|z| = \left|\frac{x - \mu}{\sigma}\right| > 3$.
  - Assumes a roughly normal distribution.
  - Outliers inflate $\mu$ and $\sigma$ themselves (masking). For the data `[10, 15, 20, 1000]`, the z-score of `1000` is only about 1.73, so the 3σ rule misses it.
- **Modified Z-score (median and MAD):** $M_i = \frac{0.6745\,(x_i - \tilde{x})}{\text{MAD}}$; flag $|M_i| > 3.5$. Robust to the outliers it is looking for.
- **Interquartile Range (IQR) rule:** flag values outside $[Q_1 - 1.5 \cdot \text{IQR},\; Q_3 + 1.5 \cdot \text{IQR}]$, where $\text{IQR} = Q_3 - Q_1$.

> **Correction:** The original said "remove values outside 1.5 × IQR". The fences are measured **from the quartiles**: below $Q_1 - 1.5\,\text{IQR}$ or above $Q_3 + 1.5\,\text{IQR}$.

##### 7.4.1.3 Model-Based Methods

- Isolation Forest, Local Outlier Factor (LOF), One-Class SVM, autoencoder reconstruction error. See [Module 12](#12-unsupervised-learning).

#### 7.4.2 Handling Strategies

- **Remove:** if outliers are data errors (impossible or corrupted values)
- **Cap / clip (winsorize):** set a maximum and minimum limit (e.g., the 1st and 99th percentiles)
- **Transform:** log or power transforms for skewed distributions (see [8.2](#82-feature-scaling-and-transformation))
- **Use robust methods:** robust scaling, median-based statistics, robust losses (Huber, MAE), tree-based models
- **Keep and model separately:** when outliers are genuine and important (e.g., fraud)

> **Caution:** Do not remove outliers just because they are extreme. Investigate them first. Genuine rare events often carry the most important signal.

#### 7.4.3 Choose a Robust Response to an Extreme Value

- Check the cause and unit, handle zero MAD or IQR explicitly, and compare a cap, robust model, and retention. Keep verified rare cases where they represent the target population, and fit any thresholds within each training partition.

### 7.5 Cleaning Specific Data Types

#### 7.5.1 Text Data Cleaning

Text data is **messy** and needs preprocessing. Classical pipeline:

- **Convert to lowercase and remove punctuation**
- **Remove stop words** (e.g., `"the"`, `"and"`, `"is"`)
- **Tokenization and lemmatization** (or stemming)
- Handle HTML, URLs, emojis, and Unicode normalization
- **Convert text to a numerical representation:** CountVectorizer (bag of words), TF-IDF, word embeddings (Word2Vec, GloVe, fastText), contextual embeddings (BERT and other transformer models)

> **Correction and context:** Aggressive cleaning (lowercasing, stop-word removal, stemming) suits bag-of-words and TF-IDF models. For **transformer models** such as BERT, use the model's own tokenizer on raw text. Removing stop words or punctuation usually *hurts* them, because word order and function words carry meaning. Also, BERT produces **contextual** embeddings, unlike static word embeddings such as Word2Vec. Full coverage is in [Module 20](#20-natural-language-processing-nlp).

#### 7.5.2 Boolean Data

- **Convert Boolean values to a standard format (1 or 0)**, mapping variants such as `"Yes"`/`"No"`, `"Y"`/`"N"`, `True`/`False`.
- **Fill missing values** with the mode, or keep "missing" as its own state or indicator when missingness may be informative.

#### 7.5.3 Date and Time Data

- **Convert to `datetime` format** (`pd.to_datetime`) and normalize time zones.
- **Extract useful features:** year, month, day, weekday, hour, week of year, is-weekend, is-holiday, time since an event.
- Encode cyclical features with sine and cosine (e.g., hour of day, month).
- **Handle missing dates:** interpolate only for ordered (time-series) data. Otherwise impute or flag.

#### 7.5.4 Large Numbers

- **Apply a log transformation** if the data is highly skewed.
- Use scaling to bring magnitudes into a range suited to the model.
- Choose appropriate data types (`int64`, `float64`) to avoid overflow and loss of precision.
- Treat very large integer identifiers (IDs, phone numbers) as **categorical or string** values, not numeric.

> **Correction:** The original suggested "convert to scientific notation". Scientific notation only changes how a number is **displayed**. It does not change the stored value or help a model. Use transformations, scaling, or correct data types instead.

#### 7.5.5 Image, Audio, and Video Data

- Corrupt-file detection, deduplication, resolution and format standardization
- Label verification (mislabeled examples are common in vision datasets)
- See Modules [20](#20-natural-language-processing-nlp)–[21](#21-computer-vision-cv) for domain-specific preprocessing.

#### 7.5.6 Prepare Spatial and Graph Records

- Validate coordinates and coordinate reference systems, spatial joins, and stable graph node and edge identifiers. Check whether data splitting must account for locations or observed graph connectivity. For time series, show when a forward fill is permitted and how interpolation can use future values.

### 7.6 Handling Imbalanced Data

- Diagnose the class distribution and choose suitable metrics (precision, recall, PR-AUC). See [Module 15](#15-model-evaluation-selection-and-comparison).
- **Resampling:** random oversampling, random undersampling, SMOTE and its variants (`imbalanced-learn`). Apply them **only to the training data**, inside cross-validation.
- **Algorithm-level methods:** class weights, cost-sensitive learning, focal loss
- **Decision threshold tuning** and probability calibration
- Collect more minority-class data where possible

#### 7.6.1 Check Probabilities After Resampling

Start with a tiny example in which 2 of 20 real observations are positive. Compare the original class mix with training data after oversampling. Explain why the two proportions describe different data. Fit the original and the resampled pipeline on the allowed training rows only. Calibrate or choose a threshold using separate development data with a realistic class mix and report alert volume, precision, recall and probability reliability. Evaluate the frozen decision on the final untouched test set. Preserve the test mixture and label whether a separate stress-test sample intentionally changes it.

---

## 8. Feature Engineering and Feature Selection

**Level:** Core · Beginner to Intermediate

**Chapter outcome.** Turn raw inputs into features and check that the fitted transformations behave the same way after reload.

### 8.1 Encoding Categorical Data

Most ML algorithms need numerical input, so categorical data must be **encoded**. (Some models, such as CatBoost, LightGBM, and certain decision tree implementations, handle categories natively.)

#### 8.1.1 One-Hot Encoding (Unordered / Nominal Categories)

- Converts `"Red"`, `"Blue"`, `"Green"` → `[1, 0, 0]`, `[0, 1, 0]`, `[0, 0, 1]`.
- Dummy encoding (drop one column) avoids perfect multicollinearity in unregularized linear models (the "dummy variable trap").
- Drawback: high dimensionality for high-cardinality features. Handle unseen categories with `handle_unknown="ignore"`.

#### 8.1.2 Ordinal Encoding (Ordered Categories)

- Converts `"Low"`, `"Medium"`, `"High"` → `[0, 1, 2]`, with the mapping set **explicitly** so it follows the true order.

> **Correction:** The original called this "Label Encoding". In common usage (and in scikit-learn), `LabelEncoder` is meant for encoding the **target** variable, and it assigns integers in alphabetical order (`High=0, Low=1, Medium=2`), which breaks the intended order. Use `OrdinalEncoder` with an explicit category order for ordered features. Applying integer codes to **nominal** features imposes a false order on linear and distance-based models, though tree-based models are less affected.

#### 8.1.3 Target Encoding (High-Cardinality Categories)

- Replaces each category with the **mean target value** for that category (for classification, the class proportion).
- **Leakage risk:** computing the encoding on the same rows used for training leaks the target. Use:
  - Out-of-fold encoding. scikit-learn's `TargetEncoder.fit_transform` cross-fits training representations. Calling `fit(X, y).transform(X)` on those same rows uses full-training encodings. For grouped or time-dependent data, verify that both the outer evaluation and the encoding's own folds or custom implementation respect the required boundaries. [scikit-learn TargetEncoder](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_target_encoder_cross_val.html)
  - smoothing toward the global mean for rare categories

#### 8.1.4 Other Encodings

- **Frequency / count encoding:** replace each category with its frequency
- **Binary and hashing encoding:** compact representations for very high cardinality
- **Learned embeddings:** dense vectors learned by neural networks (entity embeddings)
- **Rare-category grouping:** merge infrequent categories into `"Other"`

### 8.2 Feature Scaling and Transformation

Many algorithms are sensitive to feature scale, including distance-based methods (KNN, K-Means, SVM with RBF kernel), gradient-descent-trained models, regularized linear models, PCA, and neural networks. Scaling stops features with large ranges from dominating.

> **Correction:** The original said scaling "ensures numerical features contribute equally to the model". Scaling puts features on comparable ranges. It does not guarantee equal contribution. **Tree-based models** (decision trees, random forests, gradient boosting) split on thresholds and are essentially **unaffected** by monotonic scaling.

#### 8.2.1 Min-Max Scaling (Normalization)

- **Definition:** maps the fitted minimum and maximum of a nonconstant feature to a chosen range, usually `[0, 1]`. With fitted minimum $m$, maximum $M$, and output endpoints $a<b$, use $a+(b-a)(x-m)/(M-m)$ when $M>m$.
- **Formula:**

$$X' = \frac{X - X_{\min}}{X_{\max} - X_{\min}}$$

- **Use case:** compare features on a specified scale. When inference requires hard bounds, explicitly choose and test clipping or another domain rule.
- **Example:** `[20, 30, 50, 80, 100]` becomes `[0, 0.125, 0.375, 0.75, 1.0]` after min-max scaling to `[0, 1]`.
- **Caveat:** very sensitive to outliers. A single extreme value squeezes all other values into a narrow band.
- **Edge cases and checkpoint.** For fitted values `[20, 100]`, the default mapping gives `50 → 0.375` and `120 → 1.25` without clipping. With clipping the latter becomes `1`, and inverse transformation cannot recover `120`. Define zero-range handling explicitly. Compare the selected library's constant-feature behavior for fitted and novel values. [scikit-learn MinMaxScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.MinMaxScaler.html)

#### 8.2.2 Z-Score Standardization (Standardization)

- **Definition:** with centering and scaling enabled, a fitted nonconstant training column has mean 0 and standard deviation 1 under the chosen variance convention. A constant column has no positive standard deviation to divide by. Check the library policy for constant and sparse columns. Use the training statistics on new rows, whose values can have a different mean and spread. [scikit-learn StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html)
- **Formula:**

$$X' = \frac{X - \mu}{\sigma}$$

- **Use case:** the default choice for most linear models, SVMs, PCA, and neural networks.
- **Example:** with `mean = 50` and `std dev = 10`, `X = 70` becomes $X' = \frac{70 - 50}{10} = 2.0$, so the value is now in **standard deviation units**.

> **Correction:** The original said to use standardization "when data follows a normal distribution" and normalization "when values are on different scales". Both methods address differing scales, and **standardization does not require normality** (it also does not *make* data normal; the distribution's shape is unchanged). Choose based on the algorithm and the data: standardization is the usual default; min-max scaling suits bounded inputs; robust scaling suits data with outliers.

#### 8.2.3 Log Transformation (Log Scaling)

- **Definition:** compresses large values to reduce **right skew**, often making the distribution closer to normal.
- **Formula:**

$$X' = \log(X + 1)$$

- Adding 1 (`log1p`) avoids $\log(0)$. Requires $X > -1$; typically used for non-negative data.
- **Use case:** right-skewed, multiplicative, or exponential-growth data such as **income, population, prices, or web traffic**.
- **Example:** for `X = [1, 10, 100, 1000]`:
  - $\log_{10}(X)$ gives `[0, 1, 2, 3]`
  - $\log_{10}(X + 1)$ gives approximately `[0.301, 1.041, 2.004, 3.000]`
  - $\ln(X + 1)$ (NumPy's `np.log1p`) gives approximately `[0.693, 2.398, 4.615, 6.909]`

> **Correction:** The original stated that $\log(X + 1)$ of `[1, 10, 100, 1000]` gives `[0, 1, 2, 3]`. That result is for $\log_{10}(X)$ **without** the +1. The corrected values are listed above.

#### 8.2.4 Robust Scaling (Median and IQR Scaling)

- **Definition:** uses the **median** and **interquartile range (IQR)** instead of the mean and standard deviation.
- **Formula:**

$$X' = \frac{X - \text{median}(X)}{\text{IQR}(X)}$$

- **Use case:** works well when the **data contains outliers**, because the median and IQR are **less sensitive** to extreme values than the mean and standard deviation.
- **Example:** for `[10, 15, 20, 1000]`, the mean (261.25) and standard deviation (about 427) are dominated by `1000`. The median (17.5) is not. Robust scaling keeps the typical values distinguishable while the outlier stays clearly extreme.

> **Correction:** The original claimed robust scaling "will not" be affected by the outlier. Robust scaling is *less* affected, not unaffected. It also does **not** remove outliers: they remain extreme after scaling. In very small samples like this one, the IQR itself is still influenced by the outlier (with linear interpolation, $Q_3 = 265$).

#### 8.2.5 Power Transformations (Box-Cox and Yeo-Johnson)

- **Definition:** a parametric family of transforms (with parameter $\lambda$ estimated from the data) that makes data **more Gaussian-like** and stabilizes variance.
- **Use case:** **highly skewed** distributions where a plain log transform is **not enough** or over-corrects.
- **Variants:**
  - **Box-Cox transformation:** requires **strictly positive** values ($X > 0$). The log transform is the special case $\lambda = 0$.
  - **Yeo-Johnson transformation:** works with zero and **negative values** too.

#### 8.2.6 Quantile Transformation (Rank Scaling)

- **Definition:** maps data, through its empirical quantiles (ranks), onto a **uniform** or **normal** distribution.
- **Use case:** strongly **non-normal** data that needs to be forced into a specific distribution shape. It is also robust to outliers.
- **Example:** converts skewed data into **percentile ranks**, then optionally maps them to normal quantiles.
- **Caveat:** non-linear and distorts distances and linear relationships. Needs enough samples to estimate quantiles reliably.

#### 8.2.7 Other Scalers

- **MaxAbs scaling:** divides by the maximum absolute value and preserves sparsity (useful for sparse matrices)
- **Unit-norm (vector) normalization:** scales each **sample** (row) to unit $L_2$ norm, used for text vectors and cosine similarity

> **Terminology note:** "Normalization" is ambiguous. It can mean min-max scaling, row-wise unit-norm scaling (scikit-learn's `Normalizer`), or layer and batch normalization in neural networks. Say which one you mean.

### 8.3 Feature Construction

#### 8.3.1 Binning (Discretization)

- **Definition:** converts continuous values into discrete bins or categories.
- **Strategies:** equal-width, equal-frequency (quantile), domain-defined, model-based (tree-derived) bins.
- **Use case:** capturing non-linear threshold effects in linear models, building interpretable features or scorecards, or reducing noise.
- **Example:** Age `[5, 12, 25, 40, 60]` → binned into Child (0–12), Teen (13–19), Adult (20–60).
- **Caveat:** binning discards information within each bin. Tree-based models usually don't need it.

#### 8.3.2 Polynomial Features (Feature Expansion)

- **Definition:** adds **higher-degree terms** (squared, cubed values) and **interaction terms** to capture non-linear relationships.
- **Formula (single feature):**

$$X' = [X, X^2, X^3, \dots]$$

- For two features of degree 2: $[x_1, x_2, x_1^2, x_1 x_2, x_2^2]$.
- **Use case:** when the relationship is **non-linear** and linear models underperform.
- **Caveat:** the feature count grows combinatorially with degree. Combine with scaling and regularization.

#### 8.3.3 Domain-Driven Features

- **Create new features**, e.g., age from date of birth, family size from siblings plus parents, price per square foot, ratios, differences.
- Text-derived features: keyword extraction, length, sentiment scores.
- Aggregation features: counts, means, and recency per entity (e.g., a customer's average purchase in the last 30 days).
- Time-based features: lags, rolling windows, time since the last event (point-in-time correct; see [9.4](#94-data-leakage)).
- Geospatial features: distances to points of interest, clustering of locations.

#### 8.3.4 Automated Feature Engineering

- Deep feature synthesis (Featuretools), `tsfresh` for time series
- Learned representations: embeddings from pre-trained models used as features

#### 8.3.5 Construct Spline and Point-in-Time Features

- Build a small spline basis with explicit knots and boundary behavior. Compute lagged and windowed aggregates only from records known at the prediction cutoff. Explain feature age, missing histories and extrapolation.

### 8.4 Choosing a Transformation Technique

Expanded from the original summary table:

| Technique | Best Use Case | Caveats |
|---|---|---|
| Min-max scaling | Features need a fixed, bounded range (e.g., pixel values) | Sensitive to outliers |
| Z-score standardization | General default for linear models, SVMs, PCA, neural networks | Does not change the distribution's shape; sensitive to outliers |
| Log transformation | Highly right-skewed, non-negative data (income, population, counts) | Requires $X > -1$ for $\log(X + 1)$ |
| Robust scaling | Outliers are present | Outliers remain extreme after scaling |
| Power transformations | Skew that log scaling does not fix (Box-Cox: positive only; Yeo-Johnson: any sign) | Parameter must be fitted on training data |
| Quantile transformation | Strongly non-normal data that should be uniform or normal | Distorts linear relationships; needs many samples |
| Binning (discretization) | Turning continuous data into categories or capturing thresholds | Loses information |
| Polynomial features | Adding non-linear effects and interactions to linear models | Feature explosion; overfitting risk |

### 8.5 Feature Selection

Goals: remove **irrelevant or redundant features**, reduce overfitting, speed up training, and improve interpretability.

#### 8.5.1 Filter Methods

- Variance threshold (remove near-constant features)
- Correlation filtering (remove highly correlated, redundant features)
- **Statistical tests:**
  - **ANOVA F-test:** numerical features vs. a categorical target
  - **Chi-square test:** non-negative (count or frequency, or one-hot) features vs. a categorical target
  - Pearson or F-regression: numerical features vs. a numerical target
- **Mutual information:** captures non-linear dependence

#### 8.5.2 Wrapper Methods

- Forward selection, backward elimination
- Recursive Feature Elimination (RFE, RFECV)
- Exhaustive and genetic search (expensive)

#### 8.5.3 Embedded Methods

- $L_1$ (Lasso) regularization drives coefficients to zero
- Tree-based feature importance (impurity-based; biased toward high-cardinality features)

#### 8.5.4 Model-Agnostic Importance

- **Permutation importance** (computed on validation data)
- SHAP values (see [Module 16](#16-interpretability-and-explainable-ai-xai))

> **Leakage reminder:** Feature selection that uses the target must be done **inside** cross-validation (as part of the pipeline). Selecting features on the full dataset and then cross-validating gives optimistically biased results.

#### 8.5.5 Visualization for Feature Engineering and Selection

- **Bar plots:** analyze feature importance
- **Pair plots:** check feature relationships
- Correlation heatmaps; partial dependence plots

#### 8.5.6 Measure Feature Stability Across Development Folds

- Compare selected features and coefficients under valid resampling. Use held-out permutation importance, account for correlated features, and keep selection and fit within development folds.

### 8.6 Dimensionality Reduction as Feature Engineering

- PCA, truncated SVD (for sparse text matrices), autoencoders
- Supervised: Linear Discriminant Analysis (LDA)
- Details in [Module 12](#12-unsupervised-learning).

### 8.7 Preprocessing Pipelines

- scikit-learn `Pipeline` and `ColumnTransformer`: apply different transforms to numeric, categorical, and text columns
- `fit` on train data; `transform` on validation and test data, and in production
- Persist the fitted pipeline together with the model so training and serving apply the same transformations (avoiding **training–serving skew**)
- Feature stores for reusable features (see [Module 26](#26-mlops-and-machine-learning-engineering))

#### 8.7.1 Verify a Fitted Transformation at Inference

- Trace raw and transformed schema, column order, feature names, unknown categories and missing data through a pipeline. Use a fixed one-hot fixture, test train/serve parity and prove prediction equivalence on reload.

---

## 9. Data Splitting, Validation Strategy, and Data Leakage

**Level:** Core · Beginner to Intermediate

**Chapter outcome.** Choose a split that matches the real prediction question. Keep future answers out of training and show a reproducible check.

### 9.1 Purpose of Each Split

- **Training set:** used for model learning (fitting parameters)
- **Validation set:** used for hyperparameter tuning, model selection, early stopping, and threshold selection
- **Test set:** reserve an untouched sample for the final evaluation of the frozen workflow. Its estimate describes the population and conditions represented by the sampling design. Report uncertainty, dependencies, and limits under shift.

### 9.2 Hold-Out Splitting

#### 9.2.1 Common Split Ratios

- **80% / 20%** (train / test)
- **70% / 20% / 10%** or **60% / 20% / 20%** (train / validation / test)
- With very large datasets, smaller validation and test fractions (e.g., 98% / 1% / 1%) can still be big enough.
- These ratios are conventions, not rules. Make sure the validation and test sets are big enough to measure the metric precisely.

#### 9.2.2 Stratified Sampling

- Preserves class proportions across splits. Use it for **imbalanced classes** and for small datasets.

### 9.3 Cross-Validation

#### 9.3.1 Standard Methods

- **K-fold cross-validation** (typically $k = 5$ or $10$)
- **Stratified K-fold:** for classification
- **Leave-one-out (LOOCV):** for very small datasets (high variance, expensive)
- **Repeated K-fold:** reduces variance of the estimate

#### 9.3.2 Structure-Aware Methods

- **Group K-fold:** keeps all samples from one group (patient, user, device) in the same fold to prevent identity leakage
- **Time-series split** (forward chaining / rolling or expanding window): train on the past, validate on the future, never shuffle
- **Blocked / purged cross-validation:** adds gaps to avoid temporal overlap leakage (common in finance)
- **Spatial cross-validation:** for geographically autocorrelated data

#### 9.3.3 Nested Cross-Validation

- Inner loop for hyperparameter tuning, outer loop for performance estimation. Avoids optimistic bias from tuning and evaluating on the same folds.

#### 9.3.4 Choose Grouped, Temporal or Spatial Validation

- Compare random, group, temporal and spatial partitions on fixed examples. Define embargoes or purging where windows overlap, assert entity and time boundaries, and store split IDs or cutoffs for reuse.

#### 9.3.5 Compare Existing and New Customers Over Time

Use these four example rows to decide which performance claim to test.

| Month | Customer | Previously seen by the model? |
|---|---|---|
| January | A | Training example |
| January | B | Training example |
| February | A | Yes |
| February | C | No |

For predictions on existing customers, fit on January and test on later records for known customers. Check that any customer history was available at prediction time. For future new customers, keep customer IDs disjoint and evaluate the February row for C. A February split that mixes A and C measures a different population. State the target population, check time order and label availability, and use the matching split before choosing a model. Use Appendix D for a larger frozen new-customer example.

#### 9.3.6 Use an Evaluation Sample That Represents the Intended Population

- Compare a sample drawn for the target population with one that intentionally contains equal numbers from two groups. Separate weights used for training from weights used to estimate performance. State the target mix, the sampling design or assumptions that justify the weights, and which groups have enough observations for the claim.
- In a deliberately balanced sample of five from group A and five from group B, A has one error and B has three. The sample error is 4 out of 10, or 40%. If the target mix is 90% A and 10% B, the estimate is 24% when the sample also represents each group: 90% of 20% plus 10% of 60%. Print both totals, the group denominators, and the weighted result. Report uncertainty and explain why weights cannot supply evidence for an unobserved group.

### 9.4 Data Leakage

#### 9.4.1 Types of Leakage

- **Target leakage:** features that would not be available at prediction time, or that are derived from the target (e.g., "call duration" when predicting whether a call results in a sale; see [30.2.3](#3023-bank-marketing-dataset))
- **Train–test contamination:** preprocessing fitted on all data; duplicates or the same entity across splits
- **Temporal leakage:** using future information to predict the past
- **Leakage through feature selection or tuning** on the test set

#### 9.4.2 Prevention

- Split first; fit all transformers on training data only (pipelines)
- Use point-in-time correct feature computation
- Use group-aware and time-aware splits
- Be suspicious of unexpectedly high scores, and inspect the most important features

#### 9.4.3 Allocate Data for Selection and Final Evaluation

- Reserve an immutable holdout before modeling. Tune hyperparameters and generate out-of-fold predictions on development data. Use appropriate held-out or cross-fitted predictions to calibrate and choose thresholds. Keep the final test outside these choices and document any refit and recalibration strategy. Evaluate a deliberately contaminated comparison as a separate teaching demonstration.

### 9.5 Distribution Considerations

- Validation and test data should reflect the **production distribution**
- Covariate shift between train and test; adversarial validation to detect it
- Out-of-distribution (OOD) evaluation sets


---

## 10. Supervised Learning

**Level:** Core · Beginner to Intermediate

**Chapter outcome.** Fit a baseline and simple supervised models. Explain the target, score, and the units of the prediction.

Supervised learning trains models on **labeled data** (input–output pairs) to predict outcomes for new inputs. It covers **regression** (continuous targets) and **classification** (discrete targets). For each algorithm, study: the model's assumptions, its objective/loss, how it is trained, its key hyperparameters, its strengths and weaknesses, and when to use it.

### 10.1 Baselines

- Always start with a simple baseline: mean or median prediction (regression), majority class (classification), last value or seasonal naive (forecasting)
- scikit-learn `DummyRegressor` and `DummyClassifier`

### 10.2 Linear Models for Regression

#### 10.2.1 Linear Regression

- **Simple linear regression** (one feature) and **multiple linear regression** (several features)
- Ordinary Least Squares (OLS): minimize the sum of squared residuals. Use a stable least-squares solver and compare with gradient descent or a manual calculation. State full-column-rank requirements for the inverse expression and distinguish unique fitted values from potentially nonunique coefficients.
- Assumptions: linearity, independence of errors, homoscedasticity, normality of residuals (for inference), no perfect multicollinearity
- Interpreting coefficients; statistical inference (standard errors, p-values) with statsmodels

> **Terminology correction:** The original algorithm diagram lists "Multivariate Regression". Strictly, *multivariate* regression means predicting **several target variables** at once. A model with several **input features** and one target is **multiple** linear regression. The two terms are often confused.

#### 10.2.2 Polynomial Regression

- Linear regression on polynomial features (see [8.3.2](#832-polynomial-features-feature-expansion)). It is still linear in the parameters.

#### 10.2.3 Regularized Linear Regression

- **Ridge ($L_2$):** shrinks coefficients and handles multicollinearity
- **Lasso ($L_1$):** shrinks some coefficients exactly to zero (feature selection)
- **Elastic Net:** combines $L_1$ and $L_2$
- Regularization strength $\alpha$ / $\lambda$, chosen by cross-validation. Standardize features first.

#### 10.2.4 Robust and Generalized Linear Models

- Robust regression: Huber, RANSAC, quantile regression
- Generalized Linear Models (GLMs): link functions; Poisson regression (counts), Gamma and Tweedie regression (insurance, positive skewed targets)

#### 10.2.5 Count, Multi-Output and Uncertainty-Aware Regression

- Compare Poisson with negative binomial for overdispersed count data. Distinguish one outcome with several input features from multiple outcomes, and show residual and prediction diagnostics. Bayesian regression and Gaussian processes are taught in Chapter 34 and censored outcomes in Chapter 35.

#### 10.2.6 Transform a Target and Return to Its Original Units

Start with a price example where the final user wants an answer in currency. Compare fitting to original prices with fitting to log prices. Transform the target inside the training workflow, keep the same development splits for comparison, and convert predicted log prices back with the matching inverse before reporting a currency error, such as MAE in SEK. For `log1p` the matching inverse is `expm1`. A log-scale objective and a currency-scale objective answer different questions. Check that the documented scoring rule uses the intended scale and explain any bias considerations when interpreting a back-transformed mean. [scikit-learn target transformation](https://scikit-learn.org/stable/modules/generated/sklearn.compose.TransformedTargetRegressor.html)

#### 10.2.7 Model Counts With Many Zeros

- Compare a count baseline with a two-part hurdle model. First estimate whether a count is positive. Then estimate the size of a positive count using a model appropriate for positive integers. If an event has a 25% chance of occurring and the average count when it occurs is 8, the expected count is 2. Verify this by hand and in Python before fitting.
- On the same held-out rows compare a simple count baseline and the two-part approach. Check the predicted zero share, performance on positive counts and error across all counts. Explain the difference between a hurdle model and a zero-inflated model where the count component can itself produce zeros. Put count-distribution fitting in the specialization path after §10.2.5.

### 10.3 Linear Models for Classification

#### 10.3.1 Logistic Regression

- Sigmoid function $\sigma(z) = \frac{1}{1 + e^{-z}}$; log-odds interpretation
- Binary cross-entropy (log loss); trained by gradient-based or quasi-Newton optimization
- Multinomial (softmax) regression for multi-class problems
- $L_1$ / $L_2$ regularization; well-calibrated probabilities as a baseline

#### 10.3.2 Other Linear Classifiers

- Perceptron (historical precursor to neural networks)
- Linear SVM (see [10.6](#106-support-vector-machines-svm))
- Linear Discriminant Analysis as a classifier (see [10.5](#105-probabilistic-models))

### 10.4 Instance-Based Learning

#### 10.4.1 K-Nearest Neighbors (KNN)

- Classification (majority vote) and regression (average of the neighbors)
- Distance metrics: Euclidean, Manhattan, Minkowski, cosine
- Choosing $k$; distance weighting
- Requires feature scaling; suffers from the curse of dimensionality
- Efficient search: KD-trees, ball trees, approximate nearest neighbors (see [22.4](#224-candidate-retrieval-and-vector-search))

### 10.5 Probabilistic Models

#### 10.5.1 Naive Bayes

- Bayes' theorem with the "naive" assumption that features are conditionally independent given the class
- Variants: Gaussian (continuous), Multinomial (counts, text), Bernoulli (binary), Complement (imbalanced text)
- Laplace (additive) smoothing
- Fast, strong baseline for text classification; probability estimates are often poorly calibrated

#### 10.5.2 Discriminant Analysis

- Linear Discriminant Analysis (LDA) and Quadratic Discriminant Analysis (QDA) as generative classifiers with Gaussian class-conditional densities

### 10.6 Support Vector Machines (SVM)

- Maximum-margin hyperplane; support vectors
- Hard margin vs. soft margin; hinge loss; regularization parameter $C$
- The **kernel trick:** linear, polynomial, RBF (Gaussian), and sigmoid kernels; kernel parameter $\gamma$
- **Support Vector Regression (SVR):** $\varepsilon$-insensitive loss
- Requires feature scaling; training scales poorly to very large datasets (consider linear SVMs or kernel approximations)

### 10.7 Decision Trees

- Recursive partitioning; root, internal nodes, leaves
- Split criteria:
  - Classification: Gini impurity, entropy / information gain
  - Regression: variance reduction (MSE), MAE
- Algorithms: ID3, C4.5, CART
- Controlling overfitting: maximum depth, minimum samples per split or leaf, cost-complexity pruning
- Strengths: interpretable, handle mixed feature types, no scaling needed. Weaknesses: high variance and instability.
- Used for both **classification and regression**, and as the base learner for ensembles (see [Module 11](#11-ensemble-learning))

### 10.8 Multi-Class and Multi-Label Strategies

- One-vs-Rest (OvR), One-vs-One (OvO)
- Native multi-class models (softmax regression, trees, neural networks)
- Multi-label classification: binary relevance, classifier chains

#### 10.8.1 Choose a Structured Prediction Formulation

- Use ordered classes, a hierarchical taxonomy, several labels, a multi-output example, and a sequence. Explain ordinal thresholds, hierarchy-aware errors and multi-task learning versus the shape of the outputs.

### 10.9 Algorithm Selection Guide (Classical Supervised Learning)

| Algorithm | Task | Strengths | Limitations |
|---|---|---|---|
| Linear / Ridge / Lasso regression | Regression | Fast, interpretable, strong baseline | Assumes linearity (unless features are engineered) |
| Logistic regression | Classification | Interpretable, calibrated probabilities | Linear decision boundary |
| KNN | Both | Simple, no training phase | Slow at prediction; needs scaling; poor in high dimensions |
| Naive Bayes | Classification | Very fast; good for text | Independence assumption; poor calibration |
| SVM / SVR | Both | Effective in high dimensions; flexible kernels | Scales poorly to large $n$; needs scaling and tuning |
| Decision tree | Both | Interpretable; handles non-linearity | High variance; overfits |
| Random forest | Both | Robust, little tuning | Larger and slower; less interpretable |
| Gradient boosting (XGBoost, LightGBM, CatBoost) | Both | Usually the strongest on tabular data | More hyperparameters; can overfit |

> **Correction:** The original "Model Selection" section implied that SVM is for classification only. SVMs also do regression (SVR). Decision trees, random forests, and gradient boosting handle **both** tasks.

> **Correction:** The original classification list included a "K-Means Classifier". **K-Means is an unsupervised clustering algorithm**, not a classifier. It has been moved to [Module 12](#12-unsupervised-learning). (Cluster assignments can be used as features, and *nearest centroid* is a distinct supervised classifier.)

---

## 11. Ensemble Learning

**Level:** Core · Intermediate

**Chapter outcome.** Compare several models with a single baseline before deciding whether the extra machinery pays off.

### 11.1 Ensemble Principles

- Combining several models reduces variance, bias, or both
- Model diversity; the wisdom-of-crowds intuition
- Bias–variance view: bagging mainly reduces variance; boosting mainly reduces bias

### 11.2 Bagging

#### 11.2.1 Bootstrap Aggregating

- Train models on bootstrap samples; average (regression) or vote (classification)
- Out-of-bag (OOB) error estimation

#### 11.2.2 Random Forest

- Bagged decision trees plus random feature subsets at each split
- Hyperparameters: number of trees, `max_features`, depth, minimum samples per leaf
- Feature importance (impurity-based vs. permutation)
- Extremely Randomized Trees (Extra Trees)

### 11.3 Boosting

#### 11.3.1 AdaBoost

- Sequentially reweights misclassified samples; weighted vote of weak learners

#### 11.3.2 Gradient Boosting Machines (GBM)

- Fits each new tree to the negative gradient of the loss (pseudo-residuals)
- Learning rate (shrinkage), number of estimators, tree depth, subsampling
- Early stopping on a validation set

#### 11.3.3 Modern Gradient Boosting Libraries

- **XGBoost:** regularized objective, second-order gradients, sparsity-aware splits
- **LightGBM:** histogram-based, leaf-wise growth, fast on large data
- **CatBoost:** ordered boosting, native categorical handling
- scikit-learn `HistGradientBoostingClassifier` / `HistGradientBoostingRegressor`
- Gradient-boosted trees remain a leading approach for **tabular** data

### 11.4 Stacking and Blending

- **Stacking:** a meta-model trained on out-of-fold predictions of base models
- **Blending:** a meta-model trained on a hold-out set
- Simple, weighted, and rank averaging; hard vs. soft voting

#### 11.4.1 Build and Verify an Out-of-Fold Stack

- Generate base predictions without crossing entity or time boundaries. Fit the stack on development predictions and evaluate a frozen stack against one model while recording inference latency and operating cost.

### 11.5 Practical Considerations

- Gains vs. complexity, latency, and maintenance cost
- Diversity through different algorithms, features, or random seeds

---

## 12. Unsupervised Learning

**Level:** Core · Intermediate

**Chapter outcome.** Look for structure without labels and check whether the patterns hold for different settings or samples.

Unsupervised learning trains models on **unlabeled data** to find hidden patterns or structure. Common tasks: **clustering**, **dimensionality reduction**, **anomaly detection**, **association rule mining**, and **density estimation**.

### 12.1 Clustering

#### 12.1.1 Partition-Based Clustering

- **K-Means:** groups data into a predefined number of clusters ($k$) by minimizing within-cluster squared distances to centroids
  - Lloyd's algorithm; K-Means++ initialization
  - Assumes roughly spherical, similarly sized clusters; requires scaling
  - Choosing $k$: elbow method, silhouette score
  - Variants: Mini-Batch K-Means, K-Medoids (PAM), K-Modes and K-Prototypes (categorical data)

#### 12.1.2 Hierarchical Clustering

- Builds a tree of clusters (dendrogram) based on data similarity
- Agglomerative (bottom-up) vs. divisive (top-down)
- Linkage criteria: single, complete, average, Ward

#### 12.1.3 Density-Based Clustering

- **DBSCAN (Density-Based Spatial Clustering of Applications with Noise):** finds clusters of arbitrary shape and labels low-density points as noise; parameters `eps` and `min_samples`
- **HDBSCAN:** hierarchical extension that handles clusters of varying density
- **OPTICS**, Mean Shift

#### 12.1.4 Probabilistic Clustering

- **Gaussian Mixture Models (GMM):** model the data as a mixture of several Gaussian distributions; soft (probabilistic) assignments
- Expectation-Maximization (EM) algorithm; model selection with AIC/BIC

#### 12.1.5 Other Clustering Methods

- Spectral clustering (graph Laplacian), affinity propagation, BIRCH (large datasets)

#### 12.1.6 Evaluating Clusters

- **Internal metrics:** silhouette score, Davies–Bouldin index, Calinski–Harabasz index
- **External metrics** (when labels exist): Adjusted Rand Index (ARI), Normalized Mutual Information (NMI)
- Stability analysis and domain validation

#### 12.1.7 Inspect Soft Assignments and Clustering Stability

- Compare fuzzy memberships and mixture responsibilities with hard assignments. Hand-trace one EM iteration and inspect instability across seeds and resamples.

### 12.2 Dimensionality Reduction

#### 12.2.1 Linear Methods

- **Principal Component Analysis (PCA):** projects data onto orthogonal directions of maximum variance
  - Computed via eigendecomposition of the covariance matrix or via SVD
  - Explained variance ratio; choosing the number of components
  - Requires centering (and usually scaling)
  - Variants: Incremental PCA, Kernel PCA (non-linear), Sparse PCA
- **Truncated SVD / Latent Semantic Analysis (LSA):** works on sparse matrices such as TF-IDF
- **Independent Component Analysis (ICA):** separates signals into statistically independent sources (e.g., audio source separation)
- **Non-negative Matrix Factorization (NMF):** parts-based, interpretable decompositions (topics, images)
- **Factor analysis**

#### 12.2.2 Manifold Learning and Visualization

- **t-SNE (t-Distributed Stochastic Neighbor Embedding):** visualizes high-dimensional data in 2D or 3D by preserving local neighborhoods
  - Sensitive to perplexity; distances between clusters and cluster sizes are not meaningful
  - No native transform for new data, so it is mainly a **visualization** tool, not a general preprocessing step
- **UMAP:** faster; often preserves more global structure; supports transforming new data
- Isomap, Locally Linear Embedding (LLE), MDS

#### 12.2.3 Neural Methods

- Autoencoders (see [18.6](#186-autoencoders-and-representation-learning))

#### 12.2.4 Supervised Dimensionality Reduction

- **Linear Discriminant Analysis (LDA):** projects data to maximize between-class separation relative to within-class variance; at most $C - 1$ components for $C$ classes

> **Correction:** The original listed LDA under *Unsupervised* dimensionality reduction. LDA **uses class labels**, so it is a **supervised** technique. It is listed here for contrast with PCA. (Don't confuse it with *Latent Dirichlet Allocation*, a topic model also abbreviated LDA; see [20.3](#203-classical-nlp-methods).)

> **Correction:** The original algorithm diagram placed PCA and ICA under *Clustering*. They are **dimensionality reduction** (matrix factorization) methods, not clustering algorithms, though they are often used before clustering.

#### 12.2.5 Compare Random Projections With PCA

- Generate a reproducible projection, compare pairwise distance preservation and compute cost, and inspect how a projection differs from a learned variance-maximizing basis.

### 12.3 Anomaly and Outlier Detection

#### 12.3.1 Statistical Methods

- Z-score and modified Z-score, IQR rule (see [7.4](#74-handling-outliers))
- Gaussian / multivariate Gaussian density, Mahalanobis distance

#### 12.3.2 Machine Learning Methods

- **Isolation Forest:** isolates anomalies with random splits; anomalies need fewer splits. Efficient on high-dimensional data.
- **One-Class SVM:** learns a boundary around normal data
- **Local Outlier Factor (LOF):** compares local density to that of neighbors
- **Autoencoder reconstruction error** (see [18.6](#186-autoencoders-and-representation-learning))
- Time-series anomaly detection (see [19.6](#196-time-series-anomaly-detection-and-other-tasks))

#### 12.3.3 Evaluating Anomaly Detectors

- Precision@k, PR-AUC; the challenge of scarce labels

#### 12.3.4 Evaluate Novelty Detection Under an Alert Budget

- Compare robust covariance and isolation baselines. Clarify novelty and outlier detection settings, account for delayed or selectively observed labels, and evaluate precision and queue volume on a separate sample.

### 12.4 Association Rule Mining

- Market-basket analysis; itemsets
- Metrics: support, confidence, lift
- **Apriori algorithm:** level-wise candidate generation with pruning
- **FP-Growth (Frequent Pattern Growth):** compresses data into an FP-tree with no candidate generation, so it is usually faster than Apriori
- Eclat; sequential pattern mining

### 12.5 Density Estimation

- Histograms, Kernel Density Estimation (KDE), bandwidth selection
- GMMs as density estimators; normalizing flows (see [23.6](#236-other-generative-model-families))

### 12.6 Unsupervised Algorithm Summary

| Task | Algorithms | Typical Use |
|---|---|---|
| Clustering | K-Means, hierarchical, DBSCAN/HDBSCAN, GMM, spectral | Customer segmentation, grouping documents or images |
| Dimensionality reduction | PCA, truncated SVD, ICA, NMF, t-SNE, UMAP, autoencoders | Compression, visualization, denoising, preprocessing |
| Anomaly detection | Z-score/IQR, Isolation Forest, One-Class SVM, LOF, autoencoders | Fraud, intrusion detection, equipment faults |
| Association rules | Apriori, FP-Growth, Eclat | Market-basket analysis, cross-selling |
| Density estimation | KDE, GMM, normalizing flows | Likelihood estimation, novelty detection |

---

## 13. Semi-Supervised and Self-Supervised Learning

**Level:** Core (concepts) · Specialized (methods)

**Chapter outcome.** Compare ways to learn when labels are scarce, noisy, or collected over time.

### 13.1 Semi-Supervised Learning

Semi-supervised learning sits between supervised and unsupervised learning. It uses a **small amount of labeled data** and a **large amount of unlabeled data**. It is useful when labeling is expensive or slow but unlabeled data is plentiful.

#### 13.1.1 Underlying Assumptions

- Smoothness, cluster, and manifold assumptions: nearby points or points in the same cluster tend to share labels

#### 13.1.2 Classical Methods

- **Self-training (pseudo-labeling):** train on the labeled data, predict labels for unlabeled data, add high-confidence predictions to the training set, and repeat. Watch for confirmation bias.
- **Co-training:** train two models on two different **views** (feature subsets) of the data; each labels unlabeled examples for the other
- **Label propagation / label spreading:** graph-based methods that propagate labels from labeled points to nearby unlabeled points
- **Semi-Supervised Support Vector Machines (S3VM / Transductive SVM):** extend SVMs to place the decision boundary in low-density regions using both labeled and unlabeled data

#### 13.1.3 Modern Deep Semi-Supervised Methods

- Consistency regularization: Π-model, Mean Teacher
- Hybrid methods: MixMatch, FixMatch

#### 13.1.4 Semi-Supervised Regression

- Distinguish classification and regression with unlabeled inputs. Compare a labeled-only regressor with continuous pseudo-labeling or co-training on a reproducible fixture. Measure when uncertainty or distribution mismatch causes degradation. The original source taxonomy on PDF p. 19 includes regression. A regression-specific variant is COREG. [Zhou and Li on semi-supervised regression](https://ijcai.org/proceedings/2005/66)

### 13.2 Self-Supervised Learning

Self-supervised learning creates supervisory signals **from the data itself** (pretext tasks), enabling pre-training on huge unlabeled datasets. It is the basis of modern foundation models.

#### 13.2.1 Pretext Tasks

- **Language:** next-token prediction (GPT-style), masked language modeling (BERT-style)
- **Vision:** masked image modeling (MAE), rotation prediction, jigsaw puzzles

#### 13.2.2 Contrastive and Non-Contrastive Learning

- Contrastive learning: SimCLR, MoCo; InfoNCE loss; positive and negative pairs
- Non-contrastive methods: BYOL, SimSiam, DINO
- Multimodal contrastive learning: CLIP (image–text)

#### 13.2.3 Using Self-Supervised Representations

- Linear probing, fine-tuning, transfer learning (see [18.8](#188-transfer-learning-and-fine-tuning))

### 13.3 Related Learning Settings

- **Weak supervision:** noisy, programmatic labels (labeling functions)
- **Active learning:** uncertainty sampling, query-by-committee, diversity sampling
- **Few-shot and zero-shot learning**
- **Positive-unlabeled (PU) learning**

#### 13.3.1 Online, Incremental and Continual Learning

- Evaluate then update under prequential evaluation, simulate delayed labels and drift, and compare replay with a simple baseline. Explain catastrophic forgetting and the difference between incremental fitting and continual adaptation.

#### 13.3.2 Meta-Learning, Domain Generalization and Federated Learning

- Separate one-shot, meta-learning, multiple-instance and domain generalization by evaluation unit and assumptions. For federated learning, simulate uneven client distributions, client/server updates and aggregate evaluation under privacy assumptions.

#### 13.3.3 Teach a Model in Order of Difficulty

Curriculum learning changes the order in which the model sees training examples. Compare easy-first with random training order on the same small set, using the same allowed training rows, budget and final evaluation. Define difficulty first and explain why a helpful order in one task might not help another. Link this idea to the original training-data setup.

---

## 14. Model Training and Optimization

**Level:** Core · Intermediate

**Chapter outcome.** Follow what changes during training and use development examples to choose settings and catch mistakes.

### 14.1 Loss Functions

#### 14.1.1 Regression Losses

- Mean Squared Error (MSE): sensitive to outliers
- Mean Absolute Error (MAE): robust; non-differentiable at zero
- Huber loss: quadratic near zero, linear in the tails
- Quantile (pinball) loss: predicts conditional quantiles and prediction intervals
- Poisson, Gamma, and Tweedie deviance (counts, positive skewed targets)

#### 14.1.2 Classification Losses

- Binary cross-entropy (log loss); categorical cross-entropy
- Hinge loss (SVMs)
- Focal loss (class imbalance)
- Label smoothing

#### 14.1.3 Other Losses

- Ranking losses: pairwise (RankNet), listwise (LambdaRank / LambdaMART)
- Contrastive and triplet losses (metric learning)
- KL divergence

### 14.2 Optimization Algorithms

#### 14.2.1 Gradient Descent Variants

- Batch, stochastic (SGD), and mini-batch gradient descent
- Batch size trade-offs: gradient noise, generalization, hardware use

#### 14.2.2 Momentum and Adaptive Methods

- Momentum, Nesterov accelerated gradient
- AdaGrad, RMSProp
- Adam, and AdamW (decoupled weight decay; the standard for transformers)
- *Advanced:* LAMB / LARS (large batch), Lion, Shampoo and other second-order-inspired optimizers

#### 14.2.3 Learning Rate Strategies

- Learning rate as the most important hyperparameter
- Schedules: step decay, exponential decay, cosine annealing, one-cycle policy
- Warmup (critical for transformers)
- Learning-rate range test

#### 14.2.4 Training Challenges

- Vanishing and exploding gradients; gradient clipping
- Poor conditioning, saddle points, plateaus
- Numerical instability; mixed precision (see [18.3](#183-training-deep-networks))

### 14.3 Regularization Techniques

#### 14.3.1 Parameter-Norm Penalties

- $L_2$ (ridge), $L_1$ (lasso), Elastic Net. An $L_2$ penalty contributes to the objective gradient. AdamW applies decay as a separate optimizer operation. Compare their one-step updates for an adaptive optimizer. [Decoupled Weight Decay Regularization](https://arxiv.org/abs/1711.05101)

#### 14.3.2 Training-Procedure Regularization

- Early stopping
- Data augmentation
- Dropout (neural networks)
- Batch normalization and layer normalization (with regularizing side effects)
- Label smoothing, mixup, CutMix
- Noise injection

#### 14.3.3 Model-Specific Regularization

- Tree constraints: depth, minimum leaf size, pruning
- Boosting: shrinkage (learning rate), subsampling, column sampling
- Ensembling as variance reduction

### 14.4 Hyperparameter Optimization

#### 14.4.1 Search Strategies

- Manual tuning guided by learning curves
- **Grid search**
- **Random search** (often more efficient than grid search in high-dimensional spaces)
- **Bayesian optimization:** Gaussian processes, Tree-structured Parzen Estimators (TPE)
- Multi-fidelity methods: Successive Halving, Hyperband, ASHA
- Population-based training (PBT); evolutionary methods

#### 14.4.2 Practice

- Always tune on validation data or with cross-validation, never on the test set
- Search spaces: log-uniform for learning rates and regularization strength
- Tools: scikit-learn (`GridSearchCV`, `RandomizedSearchCV`, `HalvingGridSearchCV`), Optuna, Ray Tune, Hyperopt, KerasTuner
- Experiment tracking (MLflow, Weights & Biases)

#### 14.4.3 Automated Machine Learning (AutoML)

- Automated model selection and tuning: AutoGluon, auto-sklearn, FLAML, H2O AutoML
- Neural Architecture Search (NAS) (*Advanced*)

### 14.5 Training Workflow and Diagnostics

- Train the model on the **training dataset**; validate on the **validation dataset**
- Learning curves (performance vs. training-set size) and validation curves (performance vs. a hyperparameter)
- Diagnosing underfitting vs. overfitting from training vs. validation error
- Sanity checks: overfit a tiny batch; check that the loss starts at the expected value
- Reproducibility: seeds, deterministic operations, logging configuration and data versions

#### 14.5.1 Instrument Optimization and Tuning

- Check loss gradients, shapes, seed sensitivity and stalled or unstable training. Compare learning rate and optimizer choices within a predefined budget and monitor validation overfitting. Keep training loss, selection metric and decision utility separate.

---

## 15. Model Evaluation, Selection, and Comparison

**Level:** Core · Intermediate

**Chapter outcome.** Measure errors, probabilities, and decisions separately. Explain the cost of the mistakes you found.

### 15.1 Classification Metrics

#### 15.1.1 Confusion-Matrix-Based Metrics

- Confusion matrix: TP, FP, TN, FN
- **Accuracy** $= \frac{TP + TN}{TP + TN + FP + FN}$. Misleading for imbalanced data.
- **Precision** $= \frac{TP}{TP + FP}$: of predicted positives, how many are correct
- **Recall (sensitivity, TPR)** $= \frac{TP}{TP + FN}$: of actual positives, how many are found
- **Specificity (TNR)** $= \frac{TN}{TN + FP}$
- **F1-score** $= 2 \cdot \frac{\text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}}$; the general $F_\beta$ score
- Balanced accuracy, Matthews Correlation Coefficient (MCC), Cohen's kappa
- Multi-class averaging: macro, micro, weighted

#### 15.1.2 Threshold-Independent Metrics

- **ROC curve and ROC-AUC:** TPR vs. FPR across thresholds
- **Precision–Recall curve:** inspect precision at relevant recall levels and state the positive class and prevalence. Average precision is a recall-increment-weighted sum of precisions. Trapezoidal area under the PR curve uses a different integration convention. State the convention explicitly and report ties and zero-denominator behavior. [scikit-learn average precision](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html)
- **Log loss (cross-entropy)**, **Brier score:** evaluate predicted probabilities

#### 15.1.3 Probability Calibration

- Reliability diagrams; Expected Calibration Error (ECE)
- Calibration methods: Platt scaling (sigmoid), isotonic regression, temperature scaling (neural networks)

#### 15.1.4 Decision Thresholds

- Choosing a threshold from business costs, a target precision or recall, or by maximizing $F_1$
- Cost-sensitive evaluation and expected-value curves

#### 15.1.5 Measure Calibration and Choose a Decision

- Show a fixed score ranking before and after a probability transformation. Compare ranking, probability quality and decision utility. Define calibration data and select thresholds from approved development data, using costs and review constraints. Report undefined-metric policies and class labels.

#### 15.1.6 Evaluate a Policy That Sends Some Cases to People

- Decide which cases the model handles and which go to review. Record the capacity, tie rule, and what happens when the queue is full. Compare model-only decisions, the model's automatic decisions under the review policy, and outcomes for the combined model and review workflow on the same eligible cases. Show automation coverage, errors on automatically handled cases, review load, pending work, and outcome coverage.
- In a 12-case fixture, automate eight decisions and make one error. Send the remaining four to a queue with three slots. Review three and make one more error. Report 8 of 12 automated, 1 error on 8 automatic decisions, 2 errors on 11 resolved decisions, and 1 still pending. Show why all four figures matter. Choose the policy on development data and assess it on separate cases. Link the risk-versus-coverage plot in §34.1.1.

### 15.2 Regression Metrics

- **MAE:** average absolute error, in target units
- **MSE** and **RMSE:** penalize large errors; RMSE is in target units
- **R² (coefficient of determination):** compares squared errors with the constant benchmark formed from the mean of the evaluated targets. For nonconstant targets, $R^2 = 1 - 	ext{SSE}/	ext{SST}$ and values below zero are possible when errors exceed that benchmark. Treat adjusted R² separately and state edge cases.
- MAPE (undefined at zero; asymmetric), sMAPE, RMSLE (relative errors; skewed targets)
- Median absolute error; quantile loss for interval predictions

#### 15.2.1 Check Regression Metric Edge Cases

- Compute MAE and RMSE by hand and inspect constant-target R², zero denominators in relative errors, unit changes and outliers. Compare residual diagnostics and the uncertainty appropriate to the observation unit. [scikit-learn R² reference](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html)

### 15.3 Metrics for Other Tasks

- **Ranking / recommendation:** Precision@k, Recall@k, MAP, MRR, NDCG, hit rate (see [Module 22](#22-recommender-systems))
- **Clustering:** silhouette, ARI, NMI (see [12.1.6](#1216-evaluating-clusters))
- **Forecasting:** MASE, WAPE, pinball loss, interval coverage (see [Module 19](#19-time-series-analysis-and-forecasting))
- **NLP / generation:** perplexity, BLEU, ROUGE, BERTScore, human and LLM-as-judge evaluation (see [Modules 20](#20-natural-language-processing-nlp) and [23](#23-generative-ai-and-foundation-models))
- **Computer vision:** IoU, mAP, Dice coefficient (see [Module 21](#21-computer-vision-cv))

#### 15.3.1 Measure Mistakes on Ordered Ratings

- For two true ratings of 5, compare predictions of 4 and 1. Both miss the exact class. Under an agreed equal-step cost, the first is one step away and the second is four steps away. Compare exact accuracy, the distribution of step distances, and mean absolute error in steps. Explain when equal steps are unsuitable and use a declared cost table in that case. Link to the ordered-class modeling lesson in §10.8.

### 15.4 Visualization for Model Evaluation

- **Confusion matrix:** classification performance
- **ROC curve:** evaluate binary classifiers across thresholds
- **Precision–recall curve:** imbalanced classification
- **Calibration (reliability) curve:** probability quality
- **Residual plots** (residuals vs. predictions, Q–Q plots): check regression errors for patterns and heteroscedasticity
- **Predicted vs. actual plots**
- **Feature importance plots:** understand model decisions (see [Module 16](#16-interpretability-and-explainable-ai-xai))
- **Learning curves:** diagnose bias and variance

### 15.5 Error Analysis

- Inspect misclassified and high-error examples
- Slice-based evaluation: performance by segment (region, device, demographic group)
- Find label errors (e.g., confident learning with `cleanlab`)
- Prioritize improvements: data, features, or model

### 15.6 Model Selection and Comparison

#### 15.6.1 Selection Principles

- **Compare multiple models and select the best one** on validation or cross-validation performance, then confirm **once** on the test set
- Weigh accuracy against latency, memory, cost, interpretability, robustness, fairness, and maintainability
- Occam's razor: prefer the simpler model when performance is comparable

#### 15.6.2 Statistical Comparison

- Variability across CV folds and random seeds; confidence intervals via bootstrapping
- Paired tests: McNemar's test, the 5×2 cv paired t-test, corrected resampled t-test
- Avoid "leaderboard overfitting" from repeatedly evaluating on the same test set

#### 15.6.3 Information Criteria (Statistical Models)

- AIC, BIC for likelihood-based models

#### 15.6.4 Compare Paired Results and Practical Effects

- Pair model differences on the same observations, distinguish sample variability and run variability, and resample at the appropriate cluster or temporal unit. Document validation decisions and account for dependence across cross-validation folds.

### 15.7 Robustness and Reliability Testing

- Performance under distribution shift and on out-of-distribution data
- Stress tests, invariance and directional tests (behavioral testing, e.g., CheckList for NLP)
- Uncertainty quantification: prediction intervals, conformal prediction, ensembles, Monte Carlo dropout

### 15.8 Offline vs. Online Evaluation

- Offline metrics vs. business impact
- Online evaluation: A/B tests, interleaving (ranking), shadow deployment (see [Module 27](#27-model-deployment-and-serving))

#### 15.8.1 Check Which Outcomes You Can Observe

- Extend the prediction timeline in §5.1.5. Record what earlier action determined which outcomes could be measured. Distinguish a confirmed outcome, a label that is still due, and a label that the current policy never observes.
- In a warehouse fixture, staff flag and inspect five of twenty parcels. Three inspection outcomes are recorded and two are still due. The fifteen uninspected parcels have unknown outcomes. Show the inspection and observed-outcome counts. Explain why the records cannot establish a miss rate for all twenty parcels and why marking uninspected parcels as error-free would bias the evaluation. Design a small independently selected inspection sample in the synthetic exercise and show what claim that sample can support. [Selective Labels research paper](https://www.kdd.org/kdd2017/papers/view/the-selective-labels-problem-evaluating-algorithmic-predictions-in-the-pres)

---

## 16. Interpretability and Explainable AI (XAI)

**Level:** Core (concepts) · Intermediate

**Chapter outcome.** Check how an explanation changes when the data or model changes and communicate what the result supports.

### 16.1 Foundations

- Interpretability vs. explainability; why they matter (debugging, trust, regulation, scientific insight)
- Intrinsically interpretable models vs. post-hoc explanations
- Global vs. local explanations
- Model-specific vs. model-agnostic methods

### 16.2 Intrinsically Interpretable Models

- Linear and logistic regression coefficients (on standardized features); odds ratios
- Decision trees and rule lists
- Generalized Additive Models (GAMs), Explainable Boosting Machines (EBMs)
- Scorecards (credit risk)

### 16.3 Global Model-Agnostic Methods

- Permutation feature importance
- Partial Dependence Plots (PDP)
- Accumulated Local Effects (ALE): more reliable with correlated features
- Global surrogate models

### 16.4 Local Explanation Methods

- **SHAP (SHapley Additive exPlanations):** game-theoretic attributions; TreeSHAP, KernelSHAP, DeepSHAP; summary, dependence, and waterfall plots
- **LIME (Local Interpretable Model-agnostic Explanations):** local surrogate models
- Individual Conditional Expectation (ICE) plots
- Counterfactual explanations ("what would need to change for a different outcome?")
- Anchors (rule-based local explanations)

### 16.5 Deep Learning Interpretability

- Saliency maps, Integrated Gradients, Grad-CAM
- Attention visualization (with caution: attention weights are not necessarily explanations)
- Concept-based explanations (TCAV)
- *Advanced:* mechanistic interpretability (circuits, features, sparse autoencoders, probing)

### 16.6 Limitations and Good Practice

- Correlated features distort importance scores
- Explanations can be unstable or manipulated
- Explanations show what the model relies on, not causal effects in the real world
- Tools: SHAP, LIME, InterpretML, Captum (PyTorch), Alibi, scikit-learn `inspection`

#### 16.6.1 Test Explanation Stability

- Vary model seed, background sample and correlated features. Explain uncertainty and leakage risks, and require a non-causal interpretation and a versioned explanation report.

---

## 17. Responsible AI: Fairness, Privacy, and Security

**Level:** Core · Intermediate

**Chapter outcome.** Use realistic checks for fairness, privacy, and reliability and record the decisions you can justify.

### 17.1 Ethics and Governance

- Principles: fairness, accountability, transparency, privacy, safety, human oversight
- Documentation: model cards, datasheets for datasets, system cards
- Risk assessment and impact assessments
- Regulation and standards: EU AI Act, GDPR (including rights related to automated decision-making), NIST AI Risk Management Framework, ISO/IEC 42001
- Human-in-the-loop design; contestability and recourse

### 17.2 Fairness and Bias

#### 17.2.1 Sources of Bias

- Historical bias, representation and sampling bias, measurement bias, label bias, aggregation bias, deployment and feedback-loop bias

#### 17.2.2 Fairness Definitions

- Group fairness: demographic parity, equalized odds, equal opportunity, predictive parity, calibration within groups
- Individual fairness; counterfactual fairness
- Impossibility results: several fairness criteria generally cannot all hold at once when base rates differ

#### 17.2.3 Mitigation Strategies

- Pre-processing: reweighing, resampling, removing proxy features (with care; proxies are often hard to remove)
- In-processing: fairness constraints, adversarial debiasing
- Post-processing: group-specific thresholds, reject-option classification
- Tools: Fairlearn, AIF360

#### 17.2.4 Fairness Auditing

- Disaggregated (slice-based) evaluation across groups
- Intersectional analysis

#### 17.2.5 Audit Fairness and Document Recourse

- Define relevant groups, denominators, sample counts, uncertainty and selection effects. Compare metrics using a stated decision policy. Document privacy, small-group limitations, incomplete labels, recourse and model-card evidence.

### 17.3 Privacy

- Threats: membership inference, model inversion, training-data extraction (including memorization in large language models)
- **Differential privacy:** the $\varepsilon$ privacy budget; DP-SGD (Opacus, TensorFlow Privacy)
- **Federated learning:** decentralized training; secure aggregation
- Anonymization limits (re-identification risk); k-anonymity
- Cryptographic approaches: homomorphic encryption, secure multi-party computation (*Advanced*)
- Synthetic data for privacy, and its limitations
- Machine unlearning (*Advanced*)

### 17.4 Security of ML Systems

- **Adversarial examples:** evasion attacks (FGSM, PGD); adversarial training
- **Data poisoning** and backdoor attacks
- **Model extraction / stealing**
- **LLM-specific threats:** prompt injection (direct and indirect), jailbreaks, insecure output handling, data leakage through prompts and retrieval (see the OWASP Top 10 for LLM Applications)
- Supply-chain security: untrusted model files (e.g., pickle deserialization risks; prefer `safetensors`), dependency vulnerabilities
- Threat modeling for ML systems (MITRE ATLAS)

### 17.5 Safety and Robustness

- Robustness to distribution shift and noise
- Uncertainty-aware decisions and abstention
- Red-teaming and safety evaluations for generative models
- Environmental impact: energy and carbon cost of training and inference


---

## 18. Deep Learning

**Level:** Core (18.1–18.4, 18.8) · Specialized (remaining topics)

**Chapter outcome.** Build one small neural model, inspect what each step changes, and reload the saved result.

### 18.1 Neural Network Fundamentals

#### 18.1.1 From Perceptrons to Multilayer Networks

- Biological inspiration and its limits; the perceptron
- Multilayer Perceptrons (MLPs): layers, weights, biases
- Universal approximation theorem
- Depth vs. width

#### 18.1.2 Activation Functions

- Sigmoid, tanh (saturation and vanishing gradients)
- ReLU, Leaky ReLU, ELU
- GELU, SiLU/Swish, and gated variants (GLU, SwiGLU) used in transformers
- Softmax for multi-class output

#### 18.1.3 Forward Propagation and Backpropagation

- Computational graphs
- Backpropagation as reverse-mode automatic differentiation using the chain rule
- Autograd in PyTorch, TensorFlow, and JAX

#### 18.1.4 Output Layers and Losses

- Match the statistical objective to the documented library interface. Regression can use a real-valued output and MSE. PyTorch's `BCEWithLogitsLoss` accepts raw binary or multilabel logits and aligned floating targets. `CrossEntropyLoss` accepts raw multiclass logits and usually integer class indices for single-label classification. Apply sigmoid or softmax when probabilities are needed for interpretation. Verify shapes, class dimension, dtype, and meaning of each output. [PyTorch cross-entropy](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html), [PyTorch BCE with logits](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html)

#### 18.1.5 Trace One Forward and Backward Step

- Use a tiny tensor fixture to compute activations, loss and one parameter update. Compare manual gradients with finite differences and autograd, and check shape, dtype and loss interface.

### 18.2 Deep Learning Frameworks

- **PyTorch:** tensors, `nn.Module`, `Dataset`/`DataLoader`, training loops; PyTorch Lightning
- **TensorFlow / Keras:** Sequential and Functional APIs; Keras 3 multi-backend
- **JAX:** functional transformations (`grad`, `jit`, `vmap`); Flax
- GPU acceleration; device management

### 18.3 Training Deep Networks

#### 18.3.1 Initialization

- Xavier/Glorot and He/Kaiming initialization; why initialization matters for signal propagation

#### 18.3.2 Normalization Layers

- Batch normalization, layer normalization, group normalization, RMSNorm

#### 18.3.3 Regularization in Deep Learning

- Dropout, weight decay, data augmentation, early stopping, stochastic depth (see also [14.3](#143-regularization-techniques))

#### 18.3.4 Efficient Training

- Mixed-precision training (FP16, BF16); loss scaling
- Gradient accumulation; gradient checkpointing (activation recomputation)
- Learning-rate warmup and schedules
- Compilation (`torch.compile`, XLA)

#### 18.3.5 Debugging Neural Networks

- Overfit a single batch; monitor loss curves, gradient norms, and activation statistics
- Common bugs: wrong loss/activation pairing, data leakage, forgetting `model.eval()`, incorrect normalization
- Experiment tracking: TensorBoard, Weights & Biases, MLflow

#### 18.3.6 Debug, Checkpoint and Reload a Training Run

- Overfit a small batch, check gradients and initialization, then run a CPU train/validation loop with logged seeds and metrics. Distinguish evaluation mode and disabled gradient recording, and prove output equivalence after reload in the documented environment.

### 18.4 Convolutional Neural Networks (CNNs)

- Convolution operation, kernels and filters, stride, padding, receptive fields
- Pooling (max, average, global average pooling)
- Parameter sharing and translation equivariance
- Landmark architectures: LeNet, AlexNet, VGG, GoogLeNet/Inception, ResNet (residual connections), DenseNet, MobileNet, EfficientNet, ConvNeXt
- 1D convolutions (sequences, audio) and 3D convolutions (video, volumetric data)
- Applications: see [Module 21](#21-computer-vision-cv)

### 18.5 Sequence Models

#### 18.5.1 Recurrent Neural Networks (RNNs)

- Recurrence, hidden states, backpropagation through time (BPTT)
- Vanishing and exploding gradients in RNNs
- **LSTM** (gates, cell state) and **GRU**
- Bidirectional and stacked RNNs
- Sequence-to-sequence (encoder–decoder) models

#### 18.5.2 Attention and Transformers

- Attention mechanism (Bahdanau, Luong)
- **Transformer architecture:** scaled dot-product self-attention, multi-head attention, positional encodings (sinusoidal, learned, rotary/RoPE), feed-forward layers, residual connections, layer normalization
- Encoder-only (BERT), decoder-only (GPT), and encoder–decoder (T5) designs
- Computational complexity: quadratic cost of attention; efficient attention (FlashAttention, sparse and linear attention)
- Mixture-of-Experts (MoE) layers (*Advanced*)
- State-space models (e.g., Mamba) as alternatives for long sequences (*Advanced*)

### 18.6 Autoencoders and Representation Learning

- Undercomplete, sparse, and denoising autoencoders
- Variational autoencoders (VAEs) (see [23.6](#236-other-generative-model-families))
- Embeddings and representation learning; metric learning (Siamese networks, triplet loss)

### 18.7 Graph Neural Networks (GNNs) (Specialized)

- Graph data representations; message passing
- GCN, GraphSAGE, GAT
- Tasks: node classification, link prediction, graph classification
- Applications: social networks, molecules, recommendations, fraud detection
- Libraries: PyTorch Geometric, DGL

#### 18.7.1 Validate Message Passing and Graph Splits

- Inspect adjacency and Laplacian representations, trace a neighborhood aggregation and tensor shape, and compare node, edge and graph tasks. Cover sampling, homophily and heterophily, oversmoothing, and inductive versus transductive leakage boundaries.

### 18.8 Transfer Learning and Fine-Tuning

- Pre-trained models as feature extractors vs. full fine-tuning
- Layer freezing, discriminative learning rates
- Domain adaptation
- Parameter-efficient fine-tuning (see [23.3](#233-adapting-foundation-models))
- Model hubs: Hugging Face Hub, `timm`, TorchVision

### 18.9 Deep Learning for Tabular Data (Specialized)

- MLPs with embeddings for categorical features
- Specialized architectures: TabNet, FT-Transformer; tabular foundation models (e.g., TabPFN)
- Gradient-boosted trees often remain competitive or better on medium-sized tabular datasets. Benchmark both.

---

## 19. Time Series Analysis and Forecasting

**Level:** Specialized · Intermediate

**Chapter outcome.** Forecast future observations using only information available at the time. Compare with simple forecasts.

### 19.1 Time Series Fundamentals

- Components: trend, seasonality, cyclic patterns, noise
- Stationarity; differencing; unit-root tests (ADF, KPSS)
- Autocorrelation (ACF) and partial autocorrelation (PACF)
- Seasonal decomposition (classical, STL)
- Resampling, frequency conversion, irregular timestamps, time zones

### 19.2 Statistical Forecasting Methods

- Naive, seasonal naive, moving average baselines
- Exponential smoothing: simple, Holt, Holt–Winters; ETS models
- ARIMA, SARIMA, SARIMAX (exogenous variables)
- Vector autoregression (VAR) for multivariate series
- Prophet (additive trend plus seasonality plus holidays)
- State-space models and the Kalman filter (*Advanced*)

#### 19.2.1 Build AR, MA, ARMA and Intermittent-Demand Baselines

- Start from naive and seasonal-naive rules. Compare autoregression and moving-average error terms, connect ARMA to ARIMA, and teach an intermittent-demand baseline with suitable evaluation.

### 19.3 Machine Learning for Forecasting

- Reframing forecasting as supervised learning: lag features, rolling statistics, calendar features, exogenous variables
- Gradient boosting for forecasting (LightGBM, XGBoost)
- Forecasting strategies: recursive, direct, multi-output
- Global models (one model across many series) vs. local models
- Hierarchical forecasting and reconciliation

#### 19.3.1 Backtest With a Fixed Forecast Origin

- Compare direct, recursive and multi-output forecasts with known and unknown future covariates. Assert feature availability by origin and horizon, handle irregular data and change points, and assess reconciled and probabilistic forecasts against a baseline.

### 19.4 Deep Learning for Time Series

- RNNs, LSTMs, temporal convolutional networks (TCNs)
- N-BEATS, N-HiTS, DeepAR (probabilistic), Temporal Fusion Transformer
- Time-series foundation models (e.g., Chronos, TimesFM): zero-shot forecasting

### 19.5 Evaluation for Time Series

- Time-aware validation: rolling-origin / expanding-window backtesting; never shuffle
- Metrics: MAE, RMSE, MAPE, sMAPE, MASE, WAPE; pinball loss and interval coverage for probabilistic forecasts
- Forecast horizon and lead-time considerations

### 19.6 Time Series Anomaly Detection and Other Tasks

- Anomaly and change-point detection
- Time-series classification and clustering (dynamic time warping, ROCKET)
- Imputation for time series (interpolation, forward fill; see [7.1.3](#713-handling-strategies))

### 19.7 Tools

- statsmodels, Prophet, sktime, Darts, StatsForecast / NeuralForecast (Nixtla), GluonTS, tsfresh

---

## 20. Natural Language Processing (NLP)

**Level:** Specialized · Intermediate to Advanced

**Chapter outcome.** Turn text into usable inputs and evaluate language tasks with correctly separated data.

### 20.1 Text Preprocessing

- Text normalization: Unicode normalization, lowercasing, handling punctuation, numbers, URLs, and emojis
- Tokenization: word, character, and subword (Byte-Pair Encoding, WordPiece, SentencePiece/Unigram)
- Stop-word removal, stemming (Porter, Snowball), lemmatization
- Part-of-speech tagging, dependency parsing
- Which steps apply depends on the model: classical vs. transformer pipelines (see [7.5.1](#751-text-data-cleaning))

### 20.2 Text Representation

- Bag of words (CountVectorizer), n-grams
- TF-IDF
- Static word embeddings: Word2Vec (CBOW, skip-gram), GloVe, fastText (subword)
- Contextual embeddings: ELMo, BERT and its descendants
- Sentence and document embeddings (Sentence-Transformers / SBERT; embedding models for retrieval)

### 20.3 Classical NLP Methods

- Text classification with Naive Bayes, logistic regression, and linear SVMs on TF-IDF
- Sequence labeling: Hidden Markov Models, Conditional Random Fields
- Topic modeling: Latent Dirichlet Allocation (LDA), NMF, BERTopic
- Language models: n-gram models, smoothing, perplexity

### 20.4 Neural and Transformer-Based NLP

- RNN/LSTM-based models; sequence-to-sequence with attention
- Transformer encoders (BERT, RoBERTa, DeBERTa) for understanding tasks
- Decoders (GPT family) for generation; encoder–decoders (T5, BART)
- Fine-tuning pre-trained language models with Hugging Face `transformers`

### 20.5 Core NLP Tasks

- Text classification and sentiment analysis
- Named Entity Recognition (NER) and information extraction
- Question answering (extractive and generative)
- Machine translation
- Summarization (extractive and abstractive)
- Semantic similarity, natural language inference
- Text generation and dialogue systems

### 20.6 NLP Evaluation

- For named entity recognition, report exact entity span and type precision, recall and F1 under the chosen benchmark protocol. Use token-level scores as a diagnostic and show how a partial span can fail entity-level matching. [CoNLL-2003 shared task](https://aclanthology.org/W03-0419.pdf)
- BLEU, chrF (translation); ROUGE (summarization); BERTScore
- Perplexity (language models)
- Human evaluation; LLM-based evaluation (see [23.5](#235-evaluating-generative-models))

#### 20.6.1 Evaluate Multilingual and Document-Level NLP

- Use disjoint documents or source groups, track subword alignment, and report performance by language and input length. Compare meaningful metrics for labeling, summarization, and translation and check benchmark contamination.

### 20.7 Speech and Audio Processing (Optional)

- Audio fundamentals: sampling rate, waveforms, spectrograms, mel scale, MFCCs
- Automatic speech recognition (e.g., Whisper, wav2vec 2.0), text-to-speech
- Audio classification
- Libraries: `librosa`, `torchaudio`

### 20.8 NLP Libraries

- NLTK, spaCy, Gensim, Hugging Face (`transformers`, `datasets`, `tokenizers`), Sentence-Transformers

---

## 21. Computer Vision (CV)

**Level:** Specialized · Intermediate to Advanced

**Chapter outcome.** Read a digital image as numbers and evaluate a vision task using inputs that reflect its actual setting.

### 21.1 Image Fundamentals

- Digital images: pixels, channels (RGB, grayscale), bit depth (0–255 for 8-bit)
- Color spaces (RGB, HSV, LAB)
- Classical image processing: filtering, edge detection (Sobel, Canny), morphological operations, histogram equalization
- Classical features: SIFT, HOG, ORB (historical context and lightweight use)
- Libraries: OpenCV, Pillow, scikit-image

### 21.2 Image Preprocessing and Augmentation

- Resizing, cropping, padding, aspect-ratio handling
- Pixel normalization (scaling to [0, 1]; per-channel mean/std normalization matching the pre-trained model)
- Augmentation: flips, rotations, crops, color jitter, blur, cutout, mixup, CutMix, RandAugment
- Libraries: TorchVision transforms, Albumentations

#### 21.2.1 Choose Grayscale or Color

- Carry forward the original PDF p. 5 example of grayscale conversion. Compare one-channel shape with RGB and explain when color encodes relevant signal. Match training and inference preprocessing and update spatial annotations when augmentations change coordinates.

### 21.3 Core Vision Tasks

#### 21.3.1 Image Classification

- CNN architectures (see [18.4](#184-convolutional-neural-networks-cnns))
- **Vision Transformers (ViT)**, Swin Transformer, ConvNeXt
- Transfer learning from ImageNet-pre-trained or self-supervised backbones

#### 21.3.2 Object Detection

- Bounding boxes, anchors, Intersection over Union (IoU), non-maximum suppression (NMS)
- Two-stage detectors (R-CNN family, Faster R-CNN) vs. one-stage detectors (SSD, RetinaNet, the YOLO family)
- Transformer-based detectors (DETR and successors)
- Metrics: mean Average Precision (mAP) at IoU thresholds

#### 21.3.3 Segmentation

- Semantic segmentation (FCN, U-Net, DeepLab)
- Instance segmentation (Mask R-CNN)
- Panoptic segmentation
- Promptable segmentation foundation models (Segment Anything, SAM)
- Metrics: IoU / Jaccard, Dice coefficient

#### 21.3.4 Other Vision Tasks

- Keypoint and pose estimation
- Object tracking (multi-object tracking)
- Optical character recognition (OCR) and document understanding
- Face detection and recognition (with significant privacy and fairness considerations)
- Image retrieval and similarity search
- Depth estimation, 3D vision, point clouds (*Advanced*)

#### 21.3.5 Verify Region Metrics and Data Boundaries

- Hand-calculate IoU, compare thresholds and aggregation, and evaluate grouped images or scenes. Inspect small-object, missing-label and annotation errors.

### 21.4 Video Understanding

- Frame sampling, temporal modeling
- 3D CNNs (C3D, I3D), two-stream networks, video transformers
- Action recognition, temporal localization

#### 21.4.1 Analyze Motion in Video

- Introduce optical flow as an optional motion representation. Compare short clips, frame sampling and camera motion, and split related clips together during evaluation.

### 21.5 Multimodal Vision

- Vision–language models: CLIP (contrastive image–text), image captioning, visual question answering, vision-language LLMs
- Image generation (see [Module 23](#23-generative-ai-and-foundation-models))

### 21.6 Deploying Vision Models

- Model compression for edge devices (quantization, pruning; see [27.5](#275-model-optimization-for-inference))
- Edge runtimes: TensorRT, ONNX Runtime, TensorFlow Lite / LiteRT, Core ML


---

## 22. Recommender Systems

**Level:** Specialized · Intermediate to Advanced

**Chapter outcome.** Rank recommendations for a known audience and describe what evaluation misses when exposure is selective.

### 22.1 Fundamentals

- Problem settings: rating prediction, top-N recommendation, next-item prediction, ranking
- Explicit feedback (ratings) vs. implicit feedback (clicks, views, purchases)
- The user–item interaction matrix; sparsity
- Cold-start problem (new users, new items)

### 22.2 Classical Approaches

- Popularity and rule-based baselines
- **Content-based filtering:** item and user profiles from features (TF-IDF, embeddings)
- **Collaborative filtering:**
  - Memory-based: user–user and item–item similarity (cosine, Pearson)
  - Model-based: matrix factorization (SVD-style, ALS, implicit-feedback ALS), factorization machines
- Hybrid recommenders

### 22.3 Deep Learning for Recommendations

- Neural collaborative filtering; Wide & Deep; DeepFM
- Two-tower (dual-encoder) models for retrieval
- Sequential and session-based recommenders (GRU4Rec, SASRec, BERT4Rec)
- Graph-based recommenders (e.g., LightGCN)

### 22.4 Candidate Retrieval and Vector Search

- Multi-stage architecture: candidate generation → ranking → re-ranking / business rules
- Embedding retrieval with Approximate Nearest Neighbor (ANN) search: HNSW, IVF, product quantization
- Libraries and databases: FAISS, ScaNN, Annoy; vector databases (e.g., Milvus, Qdrant, Weaviate, pgvector)

### 22.5 Learning to Rank

- Pointwise, pairwise, and listwise approaches
- LambdaMART (gradient-boosted ranking)

### 22.6 Evaluation

- Offline metrics: Precision@k, Recall@k, MAP, MRR, NDCG, hit rate, coverage, diversity, novelty, serendipity
- Online evaluation: A/B tests, interleaving
- Biases: popularity bias, position bias, exposure bias, feedback loops

#### 22.6.1 Evaluate an Exposure-Aware Ranking Policy

- Use a temporal split and popularity baseline. Declare candidate sets, unavailable items, negative sampling, exposure bias and cold-start slices. Measure offline relevance separately from online utility.

### 22.7 Advanced Topics (Optional)

- Contextual bandits and exploration–exploitation in recommendations
- Multi-objective optimization (engagement vs. long-term satisfaction)
- Fairness for providers and consumers

---

## 23. Generative AI and Foundation Models

**Level:** Specialized · Intermediate to Advanced

**Chapter outcome.** Compare ways to generate or retrieve content. Check sources, limitations, and safe behavior in a controlled environment.

### 23.1 Generative Modeling Foundations

- Generative vs. discriminative models; learning $p(x)$ or $p(x \mid c)$
- Autoregressive factorization: $p(x) = \prod_t p(x_t \mid x_{<t})$
- Latent-variable models
- Families: autoregressive models, VAEs, GANs, normalizing flows, diffusion models

### 23.2 Large Language Models (LLMs)

#### 23.2.1 Architecture and Pre-Training

- Decoder-only transformers; tokenization; context windows
- Pre-training objective: next-token prediction on large text corpora
- Scaling laws: the relationship between model size, data, compute, and loss
- Data curation: deduplication, filtering, data mixtures

#### 23.2.2 Post-Training and Alignment

- Supervised fine-tuning (SFT) / instruction tuning
- Reinforcement Learning from Human Feedback (RLHF): reward models, PPO
- Preference optimization without an explicit reward model: Direct Preference Optimization (DPO) and related methods
- Reinforcement learning with verifiable rewards; reasoning models (*Advanced*)
- AI-feedback-based approaches (e.g., Constitutional AI)

#### 23.2.3 Inference and Decoding

- Greedy decoding, beam search, sampling (temperature, top-k, top-p / nucleus)
- KV caching; batching (continuous batching)
- Speculative decoding (*Advanced*)

### 23.3 Adapting Foundation Models

#### 23.3.1 Prompt Engineering

- Zero-shot and few-shot (in-context) learning
- Clear instructions, role and context setting, structured output formats
- Chain-of-thought and step-by-step reasoning prompts
- Prompt templates, versioning, and evaluation

#### 23.3.2 Fine-Tuning

- Full fine-tuning vs. **parameter-efficient fine-tuning (PEFT)**: LoRA, QLoRA, adapters, prefix/prompt tuning
- Dataset construction for fine-tuning; catastrophic forgetting
- Knowledge distillation into smaller models
- Choosing between prompting, retrieval augmentation, and fine-tuning

#### 23.3.3 Retrieval-Augmented Generation (RAG)

- Motivation: grounding, up-to-date and private knowledge, fewer hallucinations
- Pipeline: document ingestion → chunking → embedding → indexing (vector store) → retrieval → (re-ranking) → generation
- Retrieval methods: dense, sparse (BM25), hybrid; cross-encoder re-rankers
- Evaluating RAG: retrieval quality (recall@k), faithfulness or groundedness, answer relevance
- Advanced patterns: query rewriting, multi-hop retrieval, graph-based RAG

#### 23.3.4 Agents and Tool Use

- Function / tool calling; structured outputs (JSON schemas)
- Agent loops: planning, acting, observing (ReAct-style)
- Memory, multi-agent systems, and orchestration frameworks
- Reliability, cost, and safety considerations for autonomous agents

#### 23.3.5 Verify Grounded Answers and Tool Trajectories

- Use Chapter 36's versioned local retrieval fixture. Separate retrieval relevance, answer correctness, citation attribution and abstention on unanswerable queries. For agent workflows use bounded mock tools and assess task trajectories, permissions, idempotency, cancellation and partial-failure recovery.

#### 23.3.6 Connect a Lesson Tool Through Model Context Protocol

Model Context Protocol (MCP) is a way for a host and server to exchange information about resources and tools. Use a minimal mock server with a read-only course lookup and synthetic data. Contrast the protocol with an agent’s decision about whether to call the tool. Validate the argument shape, treat returned content as data, and show a timeout, invalid request, and permission denial. Keep execution bounded and explain what was actually tested.

### 23.4 Multimodal Foundation Models

- Vision–language models (image + text input)
- Speech models (recognition and synthesis)
- Text-to-image, text-to-video, and text-to-audio generation

### 23.5 Evaluating Generative Models

- LLM evaluation: benchmarks (knowledge, reasoning, coding), task-specific test sets, human evaluation
- LLM-as-a-judge: uses and biases
- Hallucination and factuality evaluation
- Safety evaluation and red-teaming
- Image generation metrics: FID, Inception Score, CLIP score
- Benchmark contamination and the limits of leaderboards

### 23.6 Other Generative Model Families

- **Variational Autoencoders (VAEs):** encoder–decoder, the reparameterization trick, the ELBO (reconstruction + KL term)
- **Generative Adversarial Networks (GANs):** generator vs. discriminator; training instability and mode collapse; DCGAN, StyleGAN, conditional GANs, CycleGAN
- **Normalizing flows:** invertible transformations with exact likelihoods
- **Diffusion models:** forward noising and learned reverse denoising (DDPM); score-based models; latent diffusion (Stable Diffusion); classifier-free guidance; faster samplers
- Flow matching (*Advanced*)

#### 23.6.1 Introduce Energy-Based Models

- Explain energy functions, normalization and partition functions on a small discrete example. Compare learning and sampling considerations with the other generative model families.

### 23.7 LLM Engineering and Operations (LLMOps)

- Serving LLMs: inference engines (e.g., vLLM, TGI, TensorRT-LLM), quantization (INT8, INT4, GPTQ, AWQ), batching
- Cost and latency optimization; caching; routing between models
- Guardrails: input and output filtering, PII redaction, prompt-injection defenses (see [17.4](#174-security-of-ml-systems))
- Observability: tracing, prompt and response logging, evaluation in production
- Using hosted model APIs vs. self-hosting open-weight models

### 23.8 Risks and Responsible Use

- Hallucination, bias, toxicity, misuse
- Copyright, licensing (model and data licenses), attribution
- Privacy and data leakage
- Watermarking and provenance of generated content (e.g., C2PA)

---

## 24. Reinforcement Learning

**Level:** Specialized · Intermediate to Advanced

**Chapter outcome.** Practice sequential choices with a small simulated environment, then check performance and variation.

Reinforcement learning (RL) is an area of machine learning where an **agent** learns by interacting with its **environment**. The agent takes actions and receives feedback as **rewards** or penalties, and uses it to improve its behavior over time, aiming to maximize cumulative (discounted) reward.

### 24.1 Key Concepts

- **Agent:** the learner or decision maker
- **Environment:** the world the agent interacts with
- **State ($s$):** the condition or situation of the agent in the environment (and **observation**, when the state is only partially observable)
- **Action ($a$):** the moves the agent can make in the environment
- **Reward ($r$):** a scalar signal given to the agent after each action to guide its learning
- **Policy ($\pi$):** the strategy the agent uses to choose actions (deterministic or stochastic)
- **Value function ($V^\pi(s)$):** estimates how good it is for the agent to be in a given state, based on expected future rewards
- **Action-value function ($Q^\pi(s, a)$):** expected return from taking action $a$ in state $s$ and then following $\pi$
- **Return and discount factor ($\gamma$)**; episodes vs. continuing tasks
- **Exploration vs. exploitation** (e.g., $\varepsilon$-greedy, entropy bonuses)
- **Model of the environment:** transition and reward dynamics

### 24.2 Mathematical Framework

- Markov Decision Processes (MDPs): $(S, A, P, R, \gamma)$
- Bellman expectation and optimality equations
- Partially Observable MDPs (POMDPs)
- Multi-armed bandits and contextual bandits (a simplified RL setting)

### 24.3 Dynamic Programming (Known Model)

- Policy evaluation, policy iteration, value iteration

### 24.4 Model-Free Methods

#### 24.4.1 Value-Based Methods

- Monte Carlo methods
- Temporal-Difference (TD) learning; SARSA (on-policy)
- **Q-Learning:** a model-free, off-policy algorithm that learns the values of state–action pairs
- **Deep Q-Networks (DQN):** combine Q-learning with deep neural networks to handle high-dimensional state spaces (such as images); experience replay, target networks
- Extensions: Double DQN, Dueling DQN, Prioritized Experience Replay, Rainbow

#### 24.4.2 Policy-Based Methods (Policy Optimization)

- **Policy gradient methods:** learn a parameterized policy directly by gradient ascent on expected return
- REINFORCE; baselines and variance reduction
- Trust-region methods: TRPO, **PPO** (Proximal Policy Optimization; also used in RLHF)

#### 24.4.3 Actor–Critic Methods

- **Actor–Critic:** combines value-based (critic) and policy-based (actor) approaches
- A2C / A3C, advantage estimation (GAE)
- Continuous control: DDPG, TD3, SAC (Soft Actor-Critic)

#### 24.4.4 Verify a Tabular RL Experiment

- Implement a small seeded experiment with a random-policy baseline and report variability across seeds. Distinguish true termination from external truncation for bootstrapping and test each on a tiny transition fixture. [Gymnasium time limits](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/)

### 24.5 Model-Based Methods

- **Given the model:** planning with a known model or simulator (e.g., AlphaZero-style planning with MCTS)
- **Learn the model:** learn environment dynamics, then plan or train in imagination (e.g., Dyna, World Models, MuZero, Dreamer)
- **Monte Carlo Tree Search (MCTS):** a planning/search algorithm for decision making in games and planning problems. It needs a model or simulator of the environment. Combined with learned policy and value networks in AlphaGo and AlphaZero.

> **Clarification:** The original listed MCTS alongside learning algorithms such as Q-learning. MCTS is a **planning (search) method** that requires a model or simulator, so it belongs with model-based approaches.

### 24.6 Advanced Topics (Optional)

- Offline (batch) RL; imitation learning and behavioral cloning; inverse RL
- Multi-agent RL
- Hierarchical RL
- Reward shaping, reward hacking, safe RL
- RL from human feedback (see [23.2.2](#2322-post-training-and-alignment))

#### 24.6.1 Evaluate a Policy From Logged Data

- Explain behavior policy, coverage and support, importance sampling, and variance. Use a simulation to compare off-policy estimates with known performance, and explain when the logged data are inadequate. Optional robotics depth covers sim-to-real and safe evaluation in simulation.

### 24.7 Applications and Tools

- Applications: games, robotics, recommendations, resource allocation, finance, LLM alignment
- Environments: Gymnasium (successor to OpenAI Gym), PettingZoo (multi-agent), MuJoCo
- Libraries: Stable-Baselines3, RLlib, CleanRL, TorchRL


---

## 25. Machine Learning System Design

**Level:** Core (for ML Engineers) · Advanced

**Chapter outcome.** Design how data, models, and decisions move through a system. Include a plan for limits and failures.

### 25.1 System Design Process

- Clarify requirements: business goal, users, scale (QPS, data volume), latency and freshness requirements, constraints
- Frame the ML problem: inputs, outputs, labels, objective, metrics (offline and online)
- Data: sources, labeling, features, pipelines
- Model: baseline → candidate models → trade-offs
- Serving: batch vs. online, architecture, caching
- Evaluation and experimentation: offline evaluation, A/B testing
- Monitoring, iteration, and failure modes

### 25.2 Architectural Patterns

- Batch prediction vs. online (real-time) prediction vs. streaming
- Multi-stage pipelines (retrieval → ranking → re-ranking)
- Feature computation: batch, near-real-time, and on-demand features
- Lambda and Kappa architectures for data processing
- Human-in-the-loop systems and fallbacks (rules, default predictions)

### 25.3 Data Infrastructure

- Data warehouses, data lakes, lakehouses (Delta Lake, Apache Iceberg)
- ETL vs. ELT; batch processing (Spark) and stream processing (Kafka, Flink)
- Feature stores: offline and online stores, point-in-time correctness (e.g., Feast, Tecton)
- Embedding and vector stores

### 25.4 Non-Functional Requirements

- Latency, throughput, availability, scalability
- Cost (training, inference, storage)
- Privacy, security, compliance, interpretability
- Maintainability and technical debt in ML systems (entanglement, hidden feedback loops, pipeline jungles)

#### 25.4.1 Calculate Capacity, Backpressure and Service Objectives

- Estimate concurrency, throughput, latency quantiles, memory and cost from a workload. Compare queues, backpressure, fallback paths, SLOs and disaster-recovery objectives. Validate some trade-offs with the local project.

### 25.5 Classic System Design Case Studies

- Recommendation feeds (e-commerce, video, news)
- Search ranking
- Ads click-through-rate (CTR) prediction
- Fraud detection
- Spam and content moderation
- ETA and demand forecasting
- Visual search
- RAG-based assistants and chatbots

---

## 26. MLOps and Machine Learning Engineering

**Level:** Core (for ML Engineers) · Intermediate to Advanced

**Chapter outcome.** Turn a notebook into a repeatable, testable project with versioned data, configuration, and models.

### 26.1 MLOps Foundations

- Principles: automation, reproducibility, versioning, continuous testing, monitoring, collaboration
- MLOps maturity levels: manual → automated training pipeline → CI/CD for ML
- Roles: data engineer, data scientist, ML engineer, MLOps / platform engineer

### 26.2 Software Engineering for ML

- Moving from notebooks to modular, packaged, tested code
- Project structure and configuration management (e.g., Hydra, YAML configs)
- Testing ML code: unit tests for transforms, data tests, model tests (invariance, minimum performance), integration tests
- Code quality: type hints, linting, code review
- Design patterns for ML pipelines

#### 26.2.1 Move a Notebook Into Tested Software

- Refactor into functions, configuration and reproducible commands. Test contracts, invalid inputs, artifact reload, and train/serve parity. Add profiling and benchmark evidence for resource trade-offs.

### 26.3 Versioning and Reproducibility

- Code versioning (Git)
- Data versioning (DVC, lakeFS, Delta Lake time travel)
- Model versioning and model registries (MLflow Model Registry, cloud registries)
- Environment reproducibility: dependency pinning, Docker containers
- Experiment tracking: parameters, metrics, artifacts, lineage (MLflow, Weights & Biases, Neptune)

### 26.4 ML Pipelines and Orchestration

- Pipeline stages: ingestion → validation → preprocessing → training → evaluation → registration → deployment
- Orchestrators: Apache Airflow, Kubeflow Pipelines, Prefect, Dagster, ZenML, Metaflow
- Data validation in pipelines (Great Expectations, TFX Data Validation, Pandera)
- Continuous training (CT): scheduled or trigger-based retraining

#### 26.4.1 Evolve a Data Contract Safely

- Run one existing client and one new client through a versioned schema. Test an added optional field, a renamed required field, and a unit change. Declare which changes are compatible, which require an explicit adapter and which require the run to stop. Store the input schema version and a diagnostic on rejected rows.
- Use a length field where an old request supplies 1 metre and a new request supplies 100 centimetres. The approved adapter must produce the same canonical feature and prediction. A missing required field or an unknown unit version must fail clearly. Rehearse switching back to the last compatible version in the local capstone.

### 26.5 CI/CD for Machine Learning

- Continuous integration: automated tests for code, data, and models
- Continuous delivery and deployment of models
- Model validation gates: performance thresholds, fairness checks, comparison with the production model
- Infrastructure as Code (Terraform); GitOps

#### 26.5.1 Promote, Recover and Reproduce a Model Release

- Define promotion criteria, ownership, model/data versioning, a rollback, and a disaster-recovery exercise. Verify the decision with delayed outcomes and store the evidence under the release ID.

### 26.6 Containers and Infrastructure

- Docker: images, containers, Dockerfiles for ML
- Kubernetes: pods, deployments, services, autoscaling; GPU scheduling
- Cloud ML platforms: AWS SageMaker, Google Vertex AI, Azure Machine Learning, Databricks

### 26.7 Governance and Documentation

- Model cards, audit trails, approval workflows
- Access control, secrets management
- Compliance and model risk management (e.g., in finance and healthcare)

---

## 27. Model Deployment and Serving

**Level:** Core (for ML Engineers) · Intermediate

**Chapter outcome.** Send a request to a local model and check how the service handles normal and invalid inputs.

### 27.1 Deployment Patterns

- **Batch inference:** scheduled predictions written to a database or table
- **Online / real-time inference:** synchronous requests via an API
- **Streaming inference:** event-driven predictions (Kafka, Flink)
- **Edge / on-device inference:** mobile, IoT, browser
- **Embedded:** model running inside an application process

#### 27.1.1 Reconcile a Batch Run and a Safe Retry

- Track each input record to one accepted prediction or rejection. Define an idempotency key from the identity of the prediction opportunity and the frozen model or run contract. Replaying a job with the same key should preserve one output per accepted input. Record the prediction ID, input identity, prediction time, model version, and status.
- On a synthetic batch of eight inputs, reconcile six scored and two rejected. Interrupt a run after partial output, retry it, and verify that the final ledger still has six unique predictions and two accounted-for rejects. Pass the prediction ledger to §28.1.4.

### 27.2 Model Packaging and Serialization

- Serialization formats: `joblib`/`pickle` (scikit-learn; security risk with untrusted files), native framework formats (PyTorch `state_dict`, TorchScript/`torch.export`, TensorFlow SavedModel), `safetensors`, ONNX (framework-interoperable)
- Packaging the preprocessing pipeline together with the model
- Model signatures and input schema validation

### 27.3 Serving Models via APIs

- Convert models into a **REST API** (or gRPC service), or integrate with mobile and web apps
- **FastAPI** and **Flask** for building model-serving APIs; Pydantic for request validation
- **Streamlit** and **Gradio** for interactive demos and internal tools (not high-throughput serving APIs)
- Dedicated model servers: TorchServe, TensorFlow Serving, NVIDIA Triton Inference Server, BentoML, KServe, Seldon Core, Ray Serve
- LLM inference servers: vLLM, Text Generation Inference (TGI), TensorRT-LLM (see [23.7](#237-llm-engineering-and-operations-llmops))

### 27.4 Deployment Platforms

- Cloud providers: **AWS** (SageMaker, Lambda, ECS/EKS), **Google Cloud** (Vertex AI, Cloud Run, GKE), **Microsoft Azure** (Azure ML, AKS)
- Platform-as-a-service: e.g., Heroku, Render, Railway, Hugging Face Spaces (demos)
- Serverless inference: trade-offs of cold starts and resource limits
- On-premises and hybrid deployments

> **Correction:** The original listed Heroku as a deployment platform, which is still valid. Note that Heroku **discontinued its free tier in November 2022**, so it is now a paid option. For ML at scale, managed ML platforms or container platforms (Kubernetes, Cloud Run) are more common.

### 27.5 Model Optimization for Inference

- Quantization (post-training and quantization-aware training; INT8, INT4)
- Pruning (structured and unstructured); knowledge distillation
- Compilers and runtimes: ONNX Runtime, TensorRT, OpenVINO, TensorFlow Lite / LiteRT, Core ML
- Batching (dynamic batching), caching, hardware selection (CPU vs. GPU vs. specialized accelerators)

### 27.6 Safe Rollout Strategies

- Shadow deployment (mirror traffic without affecting users)
- Canary releases (gradually shift traffic)
- Blue–green deployments
- A/B testing and multi-armed bandits for model comparison
- Rollback plans and feature flags

### 27.7 Serving Concerns

- Latency (p50 / p95 / p99), throughput, autoscaling
- Training–serving skew prevention (shared feature code, feature stores)
- API versioning, authentication, rate limiting
- Cost management

#### 27.7.1 Test Serving Failure Modes and Edge Deployment

- Provide a health check, validated requests, timeout, cancellation, safe retries and graceful degradation. Rehearse a canary decision and rollback locally. Optional embedded and TinyML work measures accuracy, memory, latency and resource limits using hardware or a documented simulation.

---

## 28. Monitoring and Maintenance

**Level:** Core (for ML Engineers) · Intermediate

**Chapter outcome.** Investigate a model issue by comparing input, labels, system signals, and operating decisions.

### 28.1 What to Monitor

#### 28.1.1 Model Performance Monitoring

- **Monitor model accuracy and performance over time** with metrics computed from ground-truth labels as they arrive
- Delayed or missing labels: proxy metrics, label-collection strategies
- Performance by segment (slice-based monitoring)

#### 28.1.2 Data and Prediction Monitoring

- **Data quality:** schema changes, missing values, out-of-range values, pipeline failures
- **Input drift:** a change in $P(X)$. Under the **covariate-shift model**, $P(Y\mid X)$ is assumed stable.
- **Prediction drift:** changes in the model output distribution
- **Concept drift:** changes in the relationship $P(Y \mid X)$, so the same inputs now map to different outcomes
- **Label shift:** $P(Y)$ changes while $P(X\mid Y)$ is assumed stable. A change in the observed label proportions alone does not establish that assumption. [Lipton, Wang and Smola on label shift](https://proceedings.mlr.press/v80/lipton18a.html)
- Training–serving skew

#### 28.1.3 Operational Monitoring

- Latency, throughput, error rates, resource use (CPU, GPU, memory), cost
- Service-level objectives (SLOs)

#### 28.1.4 Match Batch Predictions to Later Outcomes

- Match labels to the frozen prediction ledger with an explicit identity and outcome window. From the six scored inputs in §27.1.1, reconcile four labels received and two still pending at a declared evaluation date. Report label coverage and compute interim metrics on the labelled cases only, with the scope stated. Test a duplicate label, an unmatched label, and a late label that becomes available in the next report. Use §15.8.1 when missing outcomes depend on the action taken.

### 28.2 Drift Detection Methods

- Statistical tests: Kolmogorov–Smirnov, chi-square
- Distance and divergence measures: Population Stability Index (PSI), Jensen–Shannon divergence, Wasserstein distance
- Model-based drift detection (domain classifiers)
- Windowing strategies and alert thresholds

### 28.3 Alerting and Response

- **Implement automated alerts** when model performance, data quality, or drift metrics cross thresholds
- Incident response runbooks; fallbacks and rollback
- Root-cause analysis: data pipeline issue vs. real-world change

#### 28.3.1 Triage Drift With Delayed Labels

- Track prediction time and label arrival by cohort, monitor data quality, calibration and fairness where supported, and compare drift alerts with eventual performance. Include a case that warrants investigation without retraining and a clear retirement or rollback decision.

### 28.4 Model Maintenance and Retraining

- **Retrain the model periodically with new data**: scheduled, triggered (by drift or performance drop), or continuous
- Validate retrained models against the current production model before promotion
- Managing feedback loops (the model influences the data it later trains on)
- Model retirement and deprecation

### 28.5 Visualization for Monitoring

- **Live dashboards** using Grafana, Tableau, Power BI, or custom dashboards (e.g., Plotly Dash, Streamlit). Matplotlib/Seaborn suit offline reports rather than live dashboards.
- **Drift detection charts** to compare reference (training) vs. current data distributions
- **Real-time model performance tracking** dashboards

### 28.6 Monitoring Tools

- ML monitoring: Evidently AI, NannyML, WhyLabs/whylogs, Arize, Fiddler
- Infrastructure monitoring: Prometheus, Grafana, cloud-native monitoring
- LLM observability: tracing and evaluation platforms (e.g., Langfuse, LangSmith, Arize Phoenix)

---

## 29. Distributed and Scalable Machine Learning

**Level:** Specialized · Advanced

**Chapter outcome.** Measure a small scaling experiment before committing to a heavier distributed system.

### 29.1 Scaling Data Processing

- Out-of-core and parallel computing: Dask, Polars, DuckDB
- Distributed data processing: Apache Spark (PySpark, Spark MLlib), Ray Data
- Efficient storage formats: Parquet, Arrow; partitioning and sharding

### 29.2 Distributed Training

#### 29.2.1 Parallelism Strategies

- **Data parallelism:** replicate the model and split batches (PyTorch DDP, Horovod)
- **Model parallelism:** tensor parallelism, pipeline parallelism
- **Sharded data parallelism:** ZeRO (DeepSpeed), PyTorch FSDP
- Combined (3D) parallelism for very large models

#### 29.2.2 Infrastructure and Communication

- Collective communication (all-reduce), NCCL; interconnects (NVLink, InfiniBand)
- Synchronous vs. asynchronous training; parameter servers
- Fault tolerance and checkpointing
- Frameworks: PyTorch Distributed, DeepSpeed, Megatron-LM, Ray Train, JAX (`pjit` / sharding)

#### 29.2.3 Distributed Classical ML

- Distributed gradient boosting (XGBoost, LightGBM on Spark/Dask/Ray)
- Distributed hyperparameter search (Ray Tune, Optuna with distributed storage)

#### 29.2.4 Measure Scaling and Recover a Checkpoint

- Explain gradient synchronization, expert parallelism and checkpoint ownership. Measure speed, memory and communication cost at a bounded scale and exercise resuming from a valid distributed checkpoint. Provide a CPU or simulated introduction before optional hardware runs.

### 29.3 Scaling Inference

- Horizontal scaling, load balancing, autoscaling
- Model sharding for large-model inference; batching and caching
- Hardware accelerators: GPUs, TPUs, inference-specific chips

### 29.4 Efficiency and Cost

- Profiling training and inference (PyTorch Profiler, NVIDIA Nsight)
- Spot / preemptible instances; right-sizing hardware
- Energy efficiency and carbon awareness


---

## 30. Practice Datasets

**Level:** Core · Beginner to Intermediate

**Chapter outcome.** Choose and document data for a question. Check that the source, fields, split, and intended use match.

### 30.1 How to Use These Datasets

- Each dataset lists its **task**, **practice skills**, and **notes** (including corrections to the original notes).
- Suggested workflow for each one: define the problem → split the data → EDA → preprocessing in a pipeline → baseline → models → cross-validated evaluation → error analysis → short write-up.
- For datasets with no missing values, you can **inject** missing values or outliers deliberately to practice cleaning, while keeping a clean copy for comparison.
- Check each source's license and terms of use.

#### 30.1.1 Specify and Verify a Dataset Card

- For each required dataset record exact file or provider version, source, permission or license, acquisition procedure, expected schema and checksum, task and horizon, split limits, quality concerns, and fallback. Provide a small locally generated or redistribution-permitted dataset for core labs and verify changed schemas or downloads.

### 30.2 Tabular Classification Datasets

#### 30.2.1 Titanic Dataset

- **Description:** information about Titanic passengers and whether they survived. Features include age, fare, sex, passenger class, siblings/spouses aboard (`SibSp`), parents/children aboard (`Parch`), cabin, and port of embarkation.
- **Task:** binary classification (survived vs. not)
- **Practice:**
  - **Missing values:** impute missing `Age` and `Embarked`. `Cabin` is mostly missing: consider a "has cabin" indicator or extracting the deck letter instead of imputing.
  - **Categorical encoding:** encode `Sex`, `Embarked`, and possibly `Pclass` (ordinal; it can stay numeric or be one-hot encoded).
  - **Outliers:** check for outlier fares and ages.
  - **Scaling:** normalize or standardize `Fare` (log-transform first, as it is right-skewed).
  - **Feature extraction:** create **family size** from `SibSp + Parch + 1`; extract titles from passenger names.
- **Source:** Kaggle "Titanic – Machine Learning from Disaster"

#### 30.2.2 UCI Adult Income Dataset

- **Description:** classifies whether a person's **income** is more than $50K per year, using features such as age, education level, workclass, occupation, marital status, and hours worked per week. Derived from 1994 US Census data.
- **Task:** binary classification (imbalanced: most people earn ≤ $50K)
- **Practice:**
  - **Missing values:** handle missing data in `occupation`, `workclass`, and `native-country`. These are coded as `"?"` rather than `NaN` (disguised missing values).
  - **Categorical encoding:** encode `education`, `workclass`, `marital-status`, and others. `education` and `education-num` carry the same information, so drop one.
  - **Feature scaling:** normalize `age`, `hours-per-week`, and others.
  - **Outliers:** check for outliers in `age`, `hours-per-week`, and the heavily zero-inflated `capital-gain` / `capital-loss`.
  - **Fairness analysis:** evaluate performance across sex and race groups (see [17.2](#172-fairness-and-bias)).
- **Source:** UCI Machine Learning Repository, "Adult"

#### 30.2.3 Bank Marketing Dataset

- **Description:** predicts whether a client will subscribe to a bank term deposit, based on age, job, marital status, education, balance, contact details, and **previous campaign results**. Comes from direct-marketing phone campaigns of a Portuguese bank.
- **Task:** binary classification (imbalanced)
- **Practice:**
  - **Categorical encoding:** encode `job`, `marital`, `education`, and others.
  - **Feature scaling:** scale numerical features such as `balance`.
  - **Outliers:** check for extreme values in `balance` and `campaign`.
  - **Missing values:** handle missing values in `job`, `education`, and others. They are coded as the category `"unknown"`, so decide whether to treat it as a category or as missing.
  - **Imbalanced learning:** use PR-AUC and threshold tuning.
- **Dataset and cutoff.** Use UCI's `bank-full.csv` for the example that includes `balance`. The `bank-additional-full.csv` variant has a different schema. State the exact source file and its acquisition version. Treat the literal `unknown` category according to the data contract. For a pre-call decision, exclude `duration` and inspect the availability of the other contact and campaign fields. Use an audited chronological split if its ordering supports the evaluation question. State which entity checks the released schema supports. [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- **Source:** UCI Machine Learning Repository, "Bank Marketing"

#### 30.2.4 Heart Disease Dataset

- **Description:** predicts the presence or absence of heart disease from clinical features such as age, sex, chest pain type, resting blood pressure, serum cholesterol, maximum heart rate, and **exercise-induced angina** (`exang`) and ST depression from exercise testing.
- **Task:** classification. The original target (`num`) ranges from 0 to 4 and is usually binarized (0 = absent, 1–4 = present).
- **Practice:**
  - **Feature scaling:** normalize numerical features such as `age`, `chol` (cholesterol), and `trestbps` (resting blood pressure).
  - **Categorical encoding:** encode `sex`, `cp` (chest pain type), `thal`, `slope`, and others. Several are integer-coded categories, not true numbers.
  - **Outliers:** check for extreme values in cholesterol or blood pressure (including physiologically implausible zeros in some subsets).
  - **Missing values:** the commonly used Cleveland subset has a few missing values (in `ca` and `thal`).
  - **Small-data practice:** with about 300 rows, use cross-validation and report variance.
- **Correction:** the original described a feature as "exercise habits". The dataset records **exercise test results** (exercise-induced angina, ST depression, maximum heart rate), not lifestyle exercise habits.
- **Source:** UCI Machine Learning Repository, "Heart Disease" (Cleveland, Hungarian, Switzerland, and VA Long Beach subsets)

#### 30.2.5 Iris Dataset

- **Description:** a classic classification dataset with four features (sepal length, sepal width, petal length, petal width) and three balanced species classes (setosa, versicolor, virginica), 150 samples in total.
- **Task:** multi-class classification
- **Practice:**
  - **Feature scaling:** standardize all features (especially for distance-based models such as KNN and SVM).
  - **Outliers:** check for any outliers in the flower measurements.
  - **Class label encoding:** encode `species` as integer labels if the estimator requires it, and keep the class mapping. Feature target encoding is a separate operation that estimates feature values using outcomes.
  - **Visualization:** pair plots and histograms to see which features separate the classes (petal measurements separate them most).
  - **Dimensionality reduction:** compare PCA (unsupervised) and LDA (supervised) 2D projections.
- **Note:** the data is clean and very small, so it is good for learning APIs and visualization but too easy to show differences between models.
- **Source:** UCI Machine Learning Repository, "Iris" (Fisher, 1936); also `sklearn.datasets.load_iris`

### 30.3 Tabular Regression Datasets

#### 30.3.1 Salary and Experience Dataset

- **Description:** years of experience and salary, often with job title or department.
- **Task:** regression (simple linear regression is the classic first exercise)
- **Practice:**
  - **Missing values:** distinguish an input feature from the target salary. When the salary is the target, use observed salaries for ordinary supervised fitting and testing. Keep unlabeled rows separately for supported semi-supervised or inference workflows. Fit any input imputation on training rows only.
  - **Feature scaling:** standardize experience (scaling the target is optional).
  - **Outliers:** look for extreme salaries and experience values.
  - **Categorical encoding:** if there are job titles or departments.
  - **Modeling:** fit simple linear regression, inspect residuals, then try polynomial features.
- **Source:** easy to generate yourself (a useful exercise in simulating data with known parameters), or find online, since it is commonly used for regression tutorials.

#### 30.3.2 House Prices Dataset (Ames, Iowa)

- **Description:** predicts house sale prices from about 80 features such as number of rooms, location, living area, neighborhood, quality ratings, garage, and basement details.
- **Task:** regression. The Kaggle competition scores RMSE between the **log** of predicted and actual prices.
- **Practice:**
  - **Missing values:** handle missing values in `PoolQC`, garage features, and others. **For many of these columns, `NA` means the feature is absent** (e.g., no pool, no garage), per the data description. Encode it as a `"None"` category or 0, not as an unknown value (structural missingness; see [7.1.2](#712-understanding-missingness-mechanisms)).
  - **Categorical encoding:** encode `Neighborhood`, `Street`, `Exterior1st`/`Exterior2nd`, and others. Quality ratings (`Po` < `Fa` < `TA` < `Gd` < `Ex`) are **ordinal**.
  - **Outliers:** check for extreme prices and living areas (the dataset's author recommends removing a few very large houses).
  - **Skewed target and features:** test a transformation such as `log1p` on `SalePrice` when appropriate, and compare with untransformed regression. Use the matching inverse for predictions in currency and score on the scale required by your task. Treat feature transformations separately. See §10.2.6.
  - **Feature engineering:** total square footage, house age, total bathrooms.
- **Source:** Kaggle "House Prices – Advanced Regression Techniques" (Ames Housing data, compiled by Dean De Cock)

<a id="scope-california-housing"></a>

#### 30.3.3 Boston Housing Dataset (Deprecated) → California Housing

- **Original description:** predicts median home values in Boston-area census tracts (1970s data) from features such as per-capita crime rate (`CRIM`), average number of rooms (`RM`), and percentage of lower-status population (`LSTAT`).
- **Corrections:**
  - **Deprecated for ethical reasons:** the dataset contains a variable (`B`) built from the proportion of Black residents in each town, under a questionable assumption. scikit-learn **removed** `load_boston` in version 1.2 for this reason.
  - The dataset has **no "household income" feature** and no neighborhood names. `CHAS` is a binary (Charles River) indicator, and the standard version has **no missing values**.
- **Recommended replacement:** **California Housing** (`sklearn.datasets.fetch_california_housing`, about 20,640 block groups from the 1990 census, with median income, house age, average rooms, location, and more), or Ames Housing ([30.3.2](#3032-house-prices-dataset-ames-iowa)).
- **Practice (California Housing):**
  - **Feature scaling:** standardize median income, average rooms, and other features.
  - **Outliers:** check for extreme average rooms or occupancy, and note the **capped target values** (house values are capped at the upper end).
  - **Geospatial features:** use latitude and longitude (clustering, distance to the coast or cities).
  - **Missing values:** inject some to practice imputation (the scikit-learn version has none).

#### 30.3.4 Wine Quality Dataset

- **Description:** predicts the **quality score** of Portuguese "Vinho Verde" red and white wines from physicochemical features such as alcohol, citric acid, sulphates, pH, and residual sugar.
- **Task:** regression, ordinal classification, or binned classification (e.g., good vs. not good). Quality is an ordinal score (0–10 scale; observed values roughly 3–9) and is **highly imbalanced** toward middle scores.
- **Practice:**
  - **Missing values:** the original dataset has **no missing values**, so inject some to practice imputation.
  - **Outliers:** detect outliers in sulphates, residual sugar, or alcohol content.
  - **Feature scaling:** standardize all chemical features (choose one scaling method; the original listed "standardization" and "normalization" as separate steps, but use one per feature).
  - **Target handling:** treat `quality` as a numeric target (regression) or as ordered classes. It needs label encoding only if you use a classification API.
  - **Comparison:** compare regression and classification framings, and red vs. white wine models.
- **Source:** UCI Machine Learning Repository, "Wine Quality" (Cortez et al., 2009)

### 30.4 Image Datasets

#### 30.4.1 MNIST Dataset

- **Description:** 70,000 grayscale images (60,000 train / 10,000 test) of handwritten digits (0–9), each 28×28 pixels.
- **Task:** multi-class image classification
- **Practice:**
  - **Reshaping:** flatten each image into a 784-dimensional vector for classical ML models, or keep the 28×28 (×1 channel) matrix for CNNs.
  - **Pixel scaling:** scale pixel values from 0–255 to [0, 1] (divide by 255), or standardize with the dataset mean and standard deviation.
  - **Data quality:** instead of "outlier pixels", look for **ambiguous or mislabeled digits** with confusion-matrix analysis and inspection of high-loss examples.
  - **Modeling:** compare logistic regression, random forest, an MLP, and a small CNN; try data augmentation.
- **Correction:** the original listed "Resizing: convert pixel data into a flattened format". Flattening is **reshaping**, not resizing (all MNIST images are already 28×28). It also listed normalization and scaling to [0, 1] as separate steps; they are the same operation here. Pixel values are bounded (0–255), so classical outlier detection on individual pixels isn't meaningful.
- **Source:** Yann LeCun et al. (original MNIST database); available via `torchvision.datasets.MNIST`, `tf.keras.datasets.mnist`, and OpenML

#### 30.4.2 Fashion-MNIST

- **Description:** a drop-in replacement for MNIST with 70,000 28×28 grayscale images of 10 clothing categories (T-shirt/top, trouser, pullover, dress, coat, sandal, shirt, sneaker, bag, ankle boot). Harder than MNIST.
- **Task:** multi-class image classification
- **Practice:**
  - **Resizing:** resize images only if a pre-trained model needs a larger input (e.g., 224×224 for transfer learning).
  - **Normalization:** scale pixel values to [0, 1].
  - **Label encoding:** one-hot encode the 10 classes if your loss needs it (e.g., Keras `categorical_crossentropy`). Integer labels work with sparse categorical cross-entropy and PyTorch's `CrossEntropyLoss`.
  - **Flattening:** flatten images into a 1D array for traditional ML models.
  - **Augmentation and CNNs:** compare classical models with CNNs; analyze confused classes (shirt vs. T-shirt vs. pullover).
- **Source:** Zalando Research, "Fashion-MNIST" (GitHub); also in TorchVision and Keras

### 30.5 Unsupervised Learning Datasets

#### 30.5.1 Customer Segmentation Dataset

- **Description:** groups customers by purchasing behavior using features such as age, annual income, and spending score. The widely used Kaggle "Mall Customers" version has about 200 rows, a spending score from 1 to 100, and gender.
- **Task:** **unsupervised** clustering (no target label)
- **Practice:**
  - **Missing values:** impute missing customer information such as income and spending score (inject some if the version you use is complete).
  - **Feature scaling:** standardize age and income. This is essential for K-Means.
  - **Categorical encoding:** encode gender or region if you use them. Discovered segments are an **output** of clustering, not an input to encode.
  - **Outliers:** detect outliers in income or spending score, which can distort K-Means centroids.
  - **Clustering:** compare K-Means (elbow and silhouette), hierarchical clustering, DBSCAN, and GMM; profile and name the segments.
- **Source:** Kaggle customer segmentation datasets (e.g., "Mall Customer Segmentation Data"). For a larger, more realistic option, use the UCI "Online Retail" transactional dataset with RFM (recency, frequency, monetary) features.

### 30.6 Data Cleaning Practice Datasets

#### 30.6.1 Google Play Store Apps Dataset

- **Description:** app data from the Google Play Store, including app name, category, rating, reviews, size, installs, type (free or paid), price, content rating, and genres.
- **Task:** EDA and data cleaning; regression or classification (e.g., predicting rating or install bucket)
- **Practice:**
  - **Type conversion and cleaning:** convert `Price` strings (e.g., `"$4.99"`) to floats, `Installs` (e.g., `"10,000+"`) to integers, and `Size` (`"19M"`, `"Varies with device"`) to numeric values with missing indicators.
  - **Categorical encoding:** encode `Category`, `Content Rating`, and `Genres` (multi-valued; split them).
  - **Missing values:** handle missing `Rating` and other fields.
  - **Duplicates:** remove duplicate app entries.
  - **Outliers:** check for apps with extreme prices or install counts, and for invalid values (e.g., ratings above 5).
- **Correction:** the original suggested categorically encoding **rating** and **price**. These are **numerical** features that need **cleaning and type conversion**, not categorical encoding (they can optionally be binned).
- **Source:** Kaggle "Google Play Store Apps"

### 30.7 Additional Datasets by Domain

These are new additions that cover areas the original list lacked:

| Domain | Dataset | Task |
|---|---|---|
| Imbalanced classification | Credit Card Fraud Detection (Kaggle) | Highly imbalanced binary classification |
| Churn | Telco Customer Churn (Kaggle / IBM sample) | Binary classification, business metrics |
| Time series | M4 / M5 forecasting competitions; Air Passengers | Forecasting |
| NLP | IMDb movie reviews; AG News; SQuAD | Sentiment, topic classification, question answering |
| Computer vision | CIFAR-10/100; Oxford-IIIT Pets; COCO | Classification, detection, segmentation |
| Recommender systems | MovieLens | Collaborative filtering, ranking |
| Association rules | UCI Online Retail; Instacart orders | Market-basket analysis |
| Graphs | Cora; OGB (Open Graph Benchmark) | Node classification, link prediction |
| Reinforcement learning | Gymnasium environments (CartPole, LunarLander) | Control |

---

## 31. Practical Projects and Real-World Applications

**Level:** Core · All levels

**Chapter outcome.** Pick a project with an executable baseline, measurable acceptance checks, and a clear account of limitations.

### 31.1 Beginner Projects

- End-to-end regression: house price prediction with a full preprocessing pipeline and cross-validation
- Binary classification: Titanic survival or customer churn, with error analysis
- Clustering: customer segmentation with segment profiling
- Text classification: spam or sentiment detection with TF-IDF and logistic regression
- Image classification: MNIST / Fashion-MNIST with an MLP and a CNN

### 31.2 Intermediate Projects

- Imbalanced fraud detection with cost-sensitive evaluation and threshold tuning
- Demand or sales forecasting with backtesting
- Movie recommender (collaborative filtering + content-based hybrid)
- Fine-tuning a pre-trained transformer for text classification or NER
- Transfer learning for image classification on a custom dataset
- Model interpretability report (SHAP) and fairness audit for a credit or income model

<a id="scope-production-projects"></a>

### 31.3 Advanced / Production Projects

- Deploy a model as a containerized FastAPI service with CI/CD, a model registry, and monitoring dashboards
- Build a retrieval-augmented generation (RAG) assistant over a document collection, with an evaluation suite
- Build a full ML pipeline with orchestration (Airflow / Prefect), data validation, experiment tracking, and automated retraining on drift
- Real-time recommendation or ranking system with a feature store and a two-stage architecture
- Distributed training of a deep learning model across multiple GPUs
- Train an RL agent in a Gymnasium environment and analyze its learning dynamics

### 31.4 Real-World Application Areas

- Finance: credit scoring, fraud detection, algorithmic trading, risk modeling
- Healthcare: diagnosis support, medical imaging, readmission prediction (with strict privacy and validation needs)
- Retail and e-commerce: recommendations, demand forecasting, pricing
- Manufacturing and IoT: predictive maintenance, quality inspection
- Marketing: customer segmentation, churn prediction, uplift modeling
- Transportation: ETA prediction, route optimization, autonomous driving perception
- Energy: load forecasting, grid optimization
- Natural language applications: search, assistants, document processing

### 31.5 Building a Portfolio and Professional Practice

- Document projects clearly: problem, data, approach, results, limitations, and reproducible code
- Write technical blog posts or reports; publish clean GitHub repositories
- Kaggle competitions and datasets for practice (and their limits compared with real-world work)
- Reading research papers: how to read and reproduce papers (arXiv, Papers with Code-style benchmarks, conference proceedings such as NeurIPS, ICML, ICLR, ACL, CVPR)
- Communicating results to non-technical stakeholders
- Staying current: following official documentation, release notes, and reputable research groups

#### 31.5.1 Document Portfolio Evidence

- Show code revision, data provenance, tested commands, clear outcomes, limitations, and communication for technical and nontechnical audiences. Use Chapter 38 for research replication and Chapter 39 for project acceptance.

---

## 32. Getting Started From Zero

**Level:** Core · Beginner. **Prerequisites:** none.

The learner will navigate the course, run a Python script, inspect a small prediction exercise, fix a simple error, and identify the next prerequisite they need.

### 32.1 Files, Folders and the Working Directory

#### 32.1.1 Open and Save a Course Project

- Extract the repository into a writable folder, open its root README, locate files by extension, and distinguish a file, folder, and relative path.
- Use a file explorer and terminal to identify the current directory and list files. Explain differences among shell prompts, Python prompts, editors, notebooks, code files, and output.
- Guided task: save and run one small script. Include a recovery exercise for a wrong working directory, a hidden extension, or a filename with spaces.
- Show the process in the order the learner sees it. Explain how to tell the folder, filename, terminal prompt, typed command, and printed output apart. Use the same names in the editor screenshot, terminal example, and prose.

### 32.2 Python and Editor Setup

#### 32.2.1 Verify the Interpreter and Run a Script

- Choose a supported Python version tested by the course builder. Cover Windows PowerShell, macOS, and Linux setup as applicable. Mark which operating systems were actually tested.
- Verify the Python executable and version. Create a local virtual environment, point the editor at the same interpreter, and show how to run with the environment's executable if activation is unavailable. Use `python -m pip` from the intended interpreter for later dependencies.
- First-run script uses the standard library only. Include a successful output, one recoverable error, an optional editor walkthrough, and the equivalent terminal workflow. Introduce notebooks after script execution and explain kernel/interpreter selection.

### 32.3 First Prediction Exercise

#### 32.3.1 Predict With a Threshold Rule

- Use the five-row synthetic fixture below. A row is one order. The input is the number of items known when an order is submitted, and the target records whether a later delay occurred. Explain that this rule is manually chosen and introduce the distinction from a fitted model.

| Order | Number of items at submission | Delay observed later |
|---|---:|---|
| A | 1 | No |
| B | 2 | No |
| C | 3 | Yes |
| D | 4 | No |
| E | 5 | Yes |

- The illustrative rule predicts a delay for three or more items. The expected predictions in row order are `No, No, Yes, Yes, Yes`. Four of five agree with the observed outcomes, and order D is a false alarm. Present this as arithmetic on a demonstration fixture. Formal performance estimation begins with the split lesson in Chapter 9.
- Have the learner calculate the rule by hand, run a complete script, explain the observed error, then change one input. Before the edit, show what `print` does, how a name stores a value, how to read `>=` as “at least,” and how an indented line belongs to a decision or repeat step. Add a short preview of development versus evaluation rows and of a feature available only after the outcome.

#### 32.3.2 Learn a Rule From Examples

Use the separate four-row training and three-row evaluation fixture in Appendix D. Compare thresholds of 3, 4 and 5 by counting correct boxes in a tiny table. Threshold 4 matches three training rows and is selected. Hold it fixed when revealing the evaluation rows. Explain why two correct results out of three are useful practice but weak evidence about real deliveries. Teach counting, comparisons, and loops from simple steps before running the full code. Ask the learner to choose a rule on a different small table and then use it unchanged on another row.

### 32.4 Entry Diagnostics and Study Planning

#### 32.4.1 Choose a Starting Lesson

- Provide short optional diagnostics for files/terminal, Python, elementary mathematics, graph literacy, and statistics. Supply answers, partial credit, expected actions, and a linked remediation path.
- Estimate reading, coding, and exercise time separately from compute time. Offer an editable progress log with lesson ID, attempts, score, misconception, reassessment and next lesson.

---

## 33. Elementary Mathematics for ML

**Level:** Core · Beginner for §§33.1–33.3. §§33.4–33.5 are specialization prerequisites. **Prerequisites:** Chapter 32.

### 33.1 Arithmetic, Measurement and Rates

#### 33.1.1 Compare Numbers With Meaningful Units

- Integers, decimals, signs, zero, fractions, ratios, proportions, percentages, percentage points, units and conversions. Practice order of operations and interpret an average and a rate.
- Work the same small table by hand and in Python. Use plausible unit conversions and catch a deliberately inconsistent field before modeling.

### 33.2 Algebra, Functions and Graphs

#### 33.2.1 Read a Graph and Evaluate a Function

- Variables, constants, substitution, equality, inequalities, equations, coordinates, intercepts and slope. Read axes, units, labels, legends and linear or log scales.
- Use a tiny linear rule to link equation, table, graph and code. Explain domains, outputs, and when extrapolating a trend is unjustified.

### 33.3 Notation and Mathematical Language

#### 33.3.1 Read Symbols and Expand Compact Expressions

- Powers, roots, logarithms and their domains. Read subscripts, superscripts, indices, function notation, summations and products aloud. Expand sums and products before using vectorized forms.
- Introduce sets, membership, intersections, logical statements, sequences and series. Give a notation reference and a retrieval exercise in later chapters.

### 33.4 Trigonometry and Complex Numbers

#### 33.4.1 Read a Periodic Signal

- Angles in radians, sine, cosine, amplitude, period, frequency, phase and the basic algebra and geometric interpretation of complex numbers. Preview complex exponentials before Fourier analysis in Chapter 37.

### 33.5 Reasoning and Proof

#### 33.5.1 Check a Claim and State Its Assumptions

- Teach implication, counterexamples, direct proof, induction, and contradiction through small examples. Connect a numerical counterexample to identifiability or optimization assumptions.

---

## 34. Probabilistic ML and Uncertainty

**Level:** Core concepts in §34.1; Specialized or Advanced in §§34.2–34.4. **Prerequisites:** Chapters 2–3, 10 and 15 at the relevant depth.

### 34.1 Uncertainty and Decisions

#### 34.1.1 Distinguish Probability, Intervals and Abstention

- Contrast uncertainty from outcome variability and uncertainty about the learned relationship. Compare confidence, credible and prediction intervals with repeated samples and a worked distribution. Treat decomposition as model-dependent.
- Plot discrimination, calibration and operational utility separately. Fit a calibration model using reserved data or valid cross-fitting and choose a policy under review capacity. Plot risk versus coverage as abstention increases.

### 34.2 Probabilistic Regression

#### 34.2.1 Bayesian Linear Regression

- Define likelihood, prior and posterior predictive distribution. Use a small one-feature dataset to visualize predictive uncertainty and compare it with point estimates and residual diagnostics.

#### 34.2.2 Gaussian Process Regression

- Build a tiny kernel matrix by hand, explain prior covariance and observation noise, then fit a small library model. Compare smoothness, extrapolation uncertainty, and computational trade-offs. Link Gaussian-process surrogates in §14.4.

#### 34.2.3 Share Information Across Groups With Partial Pooling

- Compare one model for all stores, a separate estimate for each store, and a hierarchical model that shares information between stores. Begin with a store with two observations and one with twenty. Show the common estimate and the separate estimates, then show how the hierarchical estimate can move a sparse group's estimate toward the shared pattern and express wider uncertainty.
- Fit a small reproducible model on synthetic grouped data. Compare held-out prediction errors for stores already observed and stores new to the model. Draw uncertainty with observation counts and discuss the assumption that the stores share information. Keep the introductory count-and-compare exercise usable before teaching the formal model.

### 34.3 Probabilistic Graphical Models

#### 34.3.1 Factorization and Inference

- Teach conditional independence, Bayesian networks, Markov random fields and factor graphs. Compare directed and undirected factorization and describe when a graph encodes causal assumptions.
- Compute a query by enumeration and variable elimination on a tiny example. Explain belief propagation and exact inference on trees. Link HMMs and CRFs in §20.3.

### 34.4 Predictive Uncertainty Methods

#### 34.4.1 Split Conformal Prediction

- Use separate training, calibration and evaluation samples. Compute residual scores by hand and use the finite-sample quantile convention for a target coverage. State exchangeability and distinguish marginal coverage from coverage for a given group or feature value.
- Report interval width, coverage, sample counts, and uncertainty. Compare with an intentionally shifted fixture and explain why guarantees depend on assumptions. [Conformal prediction primer](https://arxiv.org/abs/2107.07511)

#### 34.4.2 Model-Based Approaches

- Compare deep ensembles, Monte Carlo dropout, Bayesian neural network and variational approaches at suitable depth. Check predictive calibration and uncertainty under shift before using confidence for fallback decisions.

#### 34.4.3 Return a Set of Plausible Classes

- Extend split conformal prediction from intervals to sets of labels. On a disjoint calibration set, use the score `1 - p_true`, where `p_true` is the model probability assigned to the observed class. Use the finite-sample quantile convention from §34.4.1. On each new example, keep labels whose scores are at or below the cutoff. Show one example that keeps two labels and one that keeps only one.
- On the untouched evaluation set, report how often the true label is in the set and the sizes of the returned sets, including empty sets if any. Teach the quantile rank `ceil((n + 1) * (1 - alpha))`. Use an unbounded cutoff when this rank exceeds the calibration sample size. State exchangeability and distinguish overall coverage from coverage for any particular group or example.

---

## 35. Survival and Time-to-Event Analysis

**Level:** Specialized · Intermediate to Advanced. **Prerequisites:** Chapters 3, 5, 9, 10 and 15.

### 35.1 Time-to-Event Data and Observation

#### 35.1.1 Define the Risk Set and Observation Window

- Distinguish time origin, event, horizon, right censoring, truncation and delayed entry. Use a simple asset maintenance or subscription example. Teach competing events and appropriate handling of observation end dates.
- Walk through a table of times, event indicators, and at-risk membership. Check dependent observations and avoidance of future information.

### 35.2 Estimation and Modeling

#### 35.2.1 Estimate Survival and Fit a Cox Model

- Compute a Kaplan–Meier step by hand. Distinguish survival, hazard, and cumulative incidence. Fit a Cox proportional hazards model, interpret hazard ratios conditionally, and assess proportional hazards. Introduce parametric alternatives and competing-risk estimands.

### 35.3 Evaluation Under Censoring

#### 35.3.1 Compare Models at a Declared Horizon

- Evaluate concordance, time-dependent discrimination, calibration, and a censoring-aware prediction error measure. Document censoring assumptions and avoid comparing raw outcomes that were unobserved by the evaluation date.

---

## 36. Search and Information Retrieval

**Level:** Specialized · Intermediate. **Prerequisites:** Chapters 9, 15, and foundational §20.2.

### 36.1 Lexical Retrieval

#### 36.1.1 Build an Inverted Index and a BM25 Baseline

- Use a fixed local corpus and queries. Trace tokenization, posting lists, term frequencies, document lengths, and ranking scores. Build relevance judgments and discuss query intent and ties.

### 36.2 Dense and Hybrid Retrieval

#### 36.2.1 Compare Candidate Generation and Re-Ranking

- Compare lexical, dense and hybrid retrieval, then a reranker. Teach exact vector search before approximate indexing. Include negative sampling, hard negatives, re-ranking costs, and metadata filters.

### 36.3 Retrieval Evaluation

#### 36.3.1 Separate Relevance, Index Recall and Downstream Quality

- Compute Recall@k, MRR and NDCG against judgments with explicit candidate sets and tie policies. Compare approximate neighbors with exact neighbors separately and measure latency and memory. Link this fixture to the grounded generation evaluation in §23.5.

---

## 37. Audio and Speech ML

**Level:** Specialized · Intermediate. **Prerequisites:** §33.4 and basic arrays, visualization and modeling.

### 37.1 Audio Signals and Representations

#### 37.1.1 From Waveform to Spectrogram

- Use a small synthetic signal to teach sampling rate, aliasing, amplitude, Fourier analysis, windowing, STFT, and interpretation of time and frequency axes. Compare raw, log-mel and MFCC representations.

### 37.2 Audio and Speech Tasks

#### 37.2.1 Classify, Transcribe and Evaluate

- Build a CPU audio classification example with grouped recording or speaker splits. Teach resampling, augmentation and how to interpret failures across background conditions.
- Compare speech recognition, speaker recognition, text-to-speech, audio embeddings, audio-language models and audio generation. Use a small permitted example for transcription and calculate word error rate with stated normalization and alignment.

---

## 38. Research and Experimental Practice

**Level:** Specialized · Advanced. **Prerequisites:** Chapters 3, 9, 14 and 15; Chapter 33.5 for theoretical claims.

### 38.1 Read and Plan

#### 38.1.1 Turn a Claim Into a Replication Protocol

- Identify hypotheses, evaluation population, stochastic variation, baseline, compute and data requirements, and reproducibility risks. Record source versions and check dataset and benchmark contamination. Distinguish replication, extension and a negative result.

### 38.2 Execute and Report

#### 38.2.1 Run an Ablation and Write a Negative-Results Report

- Vary one intervention with matched splits, suitable controls, uncertainty about model differences, and transparent limitations. Provide scripts, configs, logs and a reproducible report. Evaluate an independent alternative explanation.

### 38.3 Advanced Electives

#### 38.3.1 Geospatial ML

- Geospatial: coordinate systems, spatial joins, spatial autocorrelation, blocked validation and prediction outside the training region.

#### 38.3.2 Scientific ML

- Scientific ML: compare a data-only model with a physics-informed model using known boundary conditions; assess residuals and errors separately.

#### 38.3.3 Neuro-Symbolic ML

- Neuro-symbolic ML: combine an ML component with explicit constraints, test rule conflicts and report failure modes. Treat emerging methods as bounded electives with reproducible references.

---

## 39. Mastery Assessments and Capstones

**Level:** Core with optional specialization projects. **Prerequisites:** follow the matching stages in §0.2.

### 39.1 Readiness and Spaced Review

#### 39.1.1 Show Progress at Each Stage

- Foundations: run and modify a script, interpret a chart, and explain shapes, notation and a basic probability result.
- Data: document the prediction time, propose a defensible split, flag a leaky field and recover from a schema fault.
- Modeling: fit a baseline and candidate, choose the correct metric and policy, and interpret uncertainty and errors on a held-out sample.
- Production: validate an inference request, reload an approved artifact, interpret delayed labels, and make a rollback or no-change decision.
- Map outcomes to scored tasks with partial credit, critical objectives that must pass, delayed recall prompts, worked solutions, progressively revealing hints, targeted remediation, and a different reassessment fixture. For core readiness score five checks: select the right input or context, perform the task, explain the output, handle a likely fault, and transfer to new inputs. Each is 0 for missing or incorrect, 1 for partial or prompted, and 2 for independent and correct. Require at least 8 of 10 plus every critical validity check, such as a locked test set for evaluation.
- Assess practical independence. Give the learner a realistic question and a new dataset or changed condition. Ask them to choose an approach, identify inputs and assumptions, run it, verify the output, diagnose a plausible failure, and explain what they would do next. Require them to pass the critical checks before marking the skill ready. Review the instructions from the perspective of someone with limited mathematics who has only used the stated prerequisites.

### 39.2 Reference Lessons

#### 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer

- Require examples for leakage (conceptual), stable least squares (math), Min-Max scaling and one-hot encoding (implementation), and a failed reload or malformed input (engineering).
- Link a shared fixed fixture to the visuals, expected intermediate values, automatic and inspection paths, unit assertions and an unfamiliar transfer task.

### 39.3 Required Capstones

#### 39.3.1 Classical ML and Decision-Making

- Use the synthetic pre-call dataset contract in Appendix D. It defines the prediction unit and cutoff, grouped entities, delayed label timestamps, cohort counts, and the distinct training, calibration, policy-selection and final test partitions. Fit the simplest useful baseline and one pipeline using the fixed hyperparameters declared for the core capstone. Preserve an untouched test set, report utility under review capacity and include a robustness and fairness check where justified. Follow Appendix D.2.2 for any optional tuning exercise.
- Package data generation, data dictionary, learner instructions, an executable solution and tests. Include a separate transfer scenario with different data and constraints, full scoring criteria, and credit for choosing to retain a rule or abstain when justified.
- Add the synthetic evaluation exercises in §§9.3.6, 15.1.6 and 15.8.1. Report the population estimate, the human review queue and what can be claimed before all outcomes are known. Use separate fixtures when the pre-call contract would otherwise be changed.

#### 39.3.2 Local Production and Monitoring

- Use the same model family and preprocessing contract. Supply a local CLI and API, schema tests, trusted artifact reload with prediction equivalence, health and timeout behavior, a failure case, a basic load check, delayed-label monitoring, and a rollback drill. Keep dependencies small and runs CPU-compatible.
- Include a small local learner-facing GUI for the inference demonstration if the generated course includes the GUI track. Show editable sample fields, validation errors, results, model version, and limitations in accessible language. Keep business logic and model loading in the shared Python service and verify the GUI's sample flow when a renderer is available. The core workflow remains accessible through the CLI/API.
- Run the versioned schema and safe batch retry exercises in §§26.4.1, 27.1.1 and 28.1.4. Record the canonical field values, prediction agreement across compatible versions, a clear failure for incompatible input, the expected retry counts and the later label reconciliation.

### 39.4 Specialization Projects

#### 39.4.1 Demonstrate Transfer in a Chosen Domain

- Provide guided projects with complete solutions and an unfamiliar transfer exercise for forecasting, GPU-free introductory deep learning or audio/vision, search/RAG, graph ML, or survival/uncertainty. A research-path capstone reproduces a compact result and includes a planned ablation and limitations.
- Connect eight judgment cases to actual lessons: a simple rule is sufficient, the available information cannot answer the question, a benchmark fails operational constraints, an improvement disappears under valid evaluation, a working endpoint fails service expectations, an abstention is justified, a valid experiment is negative, and a model needs retirement.

---

## 40. Clean Your First Dataset

**Core · absolute beginner.** Start after the first Python script, the lesson on reading a table, and the introduction to keeping evaluation rows separate. You can learn the arithmetic for this lab with whole numbers and counting. Use a standard-library version first, then show how the same checks fit into the course's scikit-learn pipeline.

The learner cleans a small file of orders, checks the result, and uses the same stored rules on a second file. By the end, they can explain what a blank means, tell a repeated order record from a separate similar order, choose a response to an unusual value, and prove that the second file did not change the rules.

### 40.1 Read the Raw Order Files

#### 40.1.1 See What Each Row Represents

One row is a report about an order. The first line holds the column names. A comma separates the values. A blank after the last comma means that no item count was recorded. Ask learners to open the two files, count their data rows without the header, and trace order `A003` from the raw file to the final report.

`train_orders.csv` has seven data rows.

```csv
order_id,service,items
A001, standard ,2
A002,EXPRESS,4
A002,EXPRESS,4
A003,STD,
A004,standard,40
A005,express,four
A006,express,4
```

`evaluation_orders.csv` has three data rows.

```csv
order_id,service,items
B001,STANDARD,100
B002,Drone,
B003,EXPRESS,-1
```

In this exercise the files are already separated. Training rows are the only rows used to learn a replacement value. Evaluation rows check whether the finished rules work on later examples. For a real project, explain how the files were separated according to the time and group boundaries that matter for that project's question. Keep read-only copies of the raw files so a cleaning decision can be checked later.

### 40.2 Clean the Training File

#### 40.2.1 Agree on Rules for Text, Counts, and Duplicates

- Remove spaces around service names and make the letters lowercase. `STD` and `standard` name the same service in this fixture. Preserve a new service as an explicit `unknown` category and keep the original spelling in the audit output. Keep `missing` distinct if the service field is blank.
- Treat a blank item count as missing. Treat item counts that cannot be read as whole numbers, such as `four`, and negative counts as invalid for this exercise. Send invalid rows for review and record why. A zero item count is allowed in this synthetic contract.
- Keep the first copy of the exact repeat of `A002`. `A006` stays in the dataset because it is a separate order, even though its service and item count match `A002`. Add a negative test showing that two rows with the same order ID and conflicting values need a conflict decision. Never silently pick one.
- An item count above 20 is a review flag, chosen before seeing either file for this exercise. Keep valid values of 40 and 100 so the learner can see the difference between unusual and invalid. Changing or removing a valid value requires a reason.

#### 40.2.2 Learn a Replacement for a Blank Count

After removing the exact duplicate and putting the invalid row aside, the recorded training counts are 2, 4, 40, and 4. Put them in order as 2, 4, 4, 40. The two middle counts are both 4. Their average is 4, so the median, the middle value of the ordered counts, is 4. Use it for the blank in `A003` and mark that the count was filled. If the two middle counts differ, show how to add them and divide by two. This fixture uses an integer median. A later example with a fractional median needs an explicit output-type rule, not silent rounding.

| Order ID | Service after cleaning | Item count used | Was count filled? | Review flag for high count? |
|---|---|---:|---|---|
| A001 | standard | 2 | no | no |
| A002 | express | 4 | no | no |
| A003 | standard | 4 | yes | no |
| A004 | standard | 40 | no | yes |
| A006 | express | 4 | no | no |

Reconcile all seven rows. Five are clean, one is a duplicate, and one needs review because its item count cannot be read. Define and show each output field before running the script. Store the learned median and the agreed rules together as the cleaning contract.

### 40.3 Use the Same Rules on Later Orders

#### 40.3.1 Apply the Saved Contract Without Fitting Again

Load the saved training contract. Explain why `B001` can be a valid large order and why `B002` can contain an unfamiliar service. Only a new approved training run can change the stored median.

| Order ID | Service after cleaning | Item count used | Was count filled? | Review flag for high count? |
|---|---|---:|---|---|
| B001 | standard | 100 | no | yes |
| B002 | unknown | 4 | yes | no |

`B003` needs review for a negative count. The evaluation file has two clean rows and one row under review. Its value of 100 cannot affect the stored replacement value of 4. Test that changing only the evaluation file leaves the training contract unchanged. Also test a missing required header, an invalid count, a new service, a blank count, and a repeat of the same run. Show the learner the actual output or a readable error in each case.

#### 40.3.2 Run and Check One Complete Cleaning Job

The generated project supplies both raw CSV files, a line-by-line Python walkthrough, and complete runnable scripts. A documented command should write clean CSV files and a separate review report with original order IDs and reasons. Give the exact path to each output. Walk through `A003`, the repeated `A002`, and `B002` as three separate miniature examples before putting them together.

Use separate operations for learning and applying the contract. Fit on training data before running the evaluation comparison. In a later library example, fit learned preprocessing inside each cross-validation training fold with the other model steps. Use plain Python assertions to check the counts, exact rows, warnings, and the rule that evaluation data cannot change learned settings.

#### 40.3.3 Check What an Importer Changes

Use a separate file with these four examples after the original cleaning walkthrough. The declared `eu-v1` source uses day-first dates and decimal commas. The identifier and region are text fields, and `NA` is a valid region code. A blank amount is permitted. An unrecognised source format or impossible date goes into the review file with the original text.

| Raw ID | Source format | Raw date | Raw amount | Raw region | Expected action |
|---|---|---|---|---|---|
| 00123 | eu-v1 | 02/03/2026 | 1,25 | NA | Keep ID `00123` and region `NA`. Convert to 2026-03-02 and 1.25. |
| 00124 | eu-v1 | 05/03/2026 | blank field | SE | Keep ID `00124`. Convert to 2026-03-05 and keep the amount missing. |
| 00125 | unknown | 02/03/2026 | 1,25 | SE | Review the unresolved format. Keep the raw date and amount. |
| 00126 | eu-v1 | 31/02/2026 | 2,00 | SE | Review the impossible date. Keep the raw value. |

In the CSV use an empty amount field for row `00124` and quote values containing commas. Show what an unconfigured importer does on the file, then reconcile four raw rows, two accepted and two under review with the declared import. Assert the exact accepted values and reason codes. Include an unfamiliar import where the source uses month-first dates and a decimal point for transfer.

### 40.4 Try One Without Copying the Walkthrough

#### 40.4.1 Clean New Stock Records

Give the learner two small stock files with a new column for warehouse and a blank quantity. Training quantities `3, 5, 9` give a replacement of 5. Include one exact repeated stock record, one distinct record with a similar quantity, one invalid stock quantity, and one new warehouse in the later file. Include a large valid quantity of 99 only in the later file. Ask the learner to write a cleaning rule, show what they would send for review, confirm the stored replacement stays at 5, and supply exact before-and-after evidence.

Keep the worked answer separate from the task. Pass only if the learner keeps legitimate similar rows, accounts for every raw row, reports rather than guesses invalid values, retains the valid extreme with a documented decision, and learns the replacement from training data alone. Give a short hint for each failure and a fresh fixture for a retry.

In the finished course, pair each topic, subtopic, section, and subsection with a matching image and runnable Python. Use a labeled before-and-after table or diagram beside the script. Show the same order IDs, counts, flags, and outputs in both. The learner should be able to predict one output row by hand and use the exact commands to check their answer.

---

## Appendix A: Machine Learning Algorithm Taxonomy

A corrected version of the "Machine Learning Algorithms" diagram from the original notes. Items marked † were moved or relabeled.

```text
Machine Learning
├── Supervised Learning
│   ├── Classification
│   │   ├── Naive Bayes
│   │   ├── Logistic Regression
│   │   ├── K-Nearest Neighbors (KNN)
│   │   ├── Support Vector Machine (SVM)
│   │   ├── Decision Tree
│   │   └── Ensembles: Random Forest, Gradient Boosting (XGBoost, LightGBM, CatBoost)
│   └── Regression
│       ├── Simple Linear Regression
│       ├── Multiple Linear Regression †  (labelled "Multivariate Regression" in the original)
│       ├── Polynomial Regression
│       ├── Regularized Regression: Ridge, Lasso, Elastic Net
│       ├── Support Vector Regression (SVR)
│       ├── Decision Tree / KNN Regression
│       └── Ensembles: Random Forest, Gradient Boosting
├── Unsupervised Learning
│   ├── Clustering
│   │   ├── K-Means
│   │   ├── Hierarchical Clustering
│   │   ├── DBSCAN / HDBSCAN
│   │   └── Gaussian Mixture Models
│   ├── Dimensionality Reduction †  (PCA and ICA were placed under Clustering in the original)
│   │   ├── Principal Component Analysis (PCA)
│   │   ├── Independent Component Analysis (ICA)
│   │   ├── NMF, Truncated SVD
│   │   └── t-SNE, UMAP (visualization)
│   ├── Association Rule Mining
│   │   ├── Apriori
│   │   └── FP-Growth (Frequent Pattern Growth)
│   └── Anomaly Detection
│       ├── Statistical: Z-score, Modified Z-score, IQR
│       ├── Isolation Forest
│       ├── One-Class SVM
│       └── Local Outlier Factor
├── Semi-Supervised Learning
│   ├── Self-Training (pseudo-labeling)
│   ├── Co-Training
│   ├── Label Propagation / Label Spreading
│   ├── Semi-Supervised SVM (S3VM)
│   └── Tasks: classification and regression (e.g., regression-specific co-training)
├── Self-Supervised Learning †  (added)
│   ├── Masked / Autoregressive Modeling
│   └── Contrastive Learning
└── Reinforcement Learning
    ├── Model-Free
    │   ├── Value-Based: Q-Learning, SARSA, DQN
    │   ├── Policy Optimization: REINFORCE, PPO
    │   └── Actor-Critic: A2C, SAC
    └── Model-Based
        ├── Given the Model: dynamic programming, MCTS planning (e.g., AlphaZero)
        └── Learn the Model: Dyna, World Models, MuZero
```

> **Note on supervised categories:** Supervised Linear Discriminant Analysis is both a classifier and a supervised dimensionality-reduction method. It does **not** belong under unsupervised learning.

---

## Appendix B: Recommended Learning Resources

A short, well-established starting list. Check the current editions.

| Area | Resource |
|---|---|
| Mathematics | Deisenroth, Faisal, Ong: *Mathematics for Machine Learning* |
| Statistical learning | James, Witten, Hastie, Tibshirani (and Taylor): *An Introduction to Statistical Learning* (R and Python editions) |
| Statistical learning (advanced) | Hastie, Tibshirani, Friedman: *The Elements of Statistical Learning* |
| Probabilistic ML | Bishop: *Pattern Recognition and Machine Learning*; Murphy: *Probabilistic Machine Learning* |
| Practical ML | Géron: *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (later editions add PyTorch) |
| Deep learning | Goodfellow, Bengio, Courville: *Deep Learning*; Zhang et al.: *Dive into Deep Learning* |
| Reinforcement learning | Sutton and Barto: *Reinforcement Learning: An Introduction* |
| ML systems | Huyen: *Designing Machine Learning Systems* |
| Interpretability | Molnar: *Interpretable Machine Learning* |
| Official documentation | scikit-learn User Guide, PyTorch Tutorials, Hugging Face Course |

---

## Appendix C: Changes from the Original Notes

### C.1 Mapping of Original Sections

| Original Section | New Location |
|---|---|
| 1. Data Science Pipeline (overview) | [4.5 The Machine Learning Lifecycle](#45-the-machine-learning-lifecycle) |
| 1.1 Problem Definition | [5.1](#51-problem-definition) |
| 1.2 Data Collection | [5.2](#52-data-collection) |
| 1.3.1 Handle Missing Values | [7.1](#71-handling-missing-values) |
| 1.3.2 Remove Duplicates | [7.2](#72-removing-duplicates) |
| 1.3.3 Fix Inconsistent Data | [7.3](#73-fixing-inconsistent-data) |
| 1.3.4 Handle Outliers | [7.4](#74-handling-outliers) |
| 1.3.5 Normalize or Standardize Data | [8.2](#82-feature-scaling-and-transformation) |
| 1.3.6 Convert Categorical Data | [8.1](#81-encoding-categorical-data) |
| 1.3.7 Text Data Cleaning | [7.5.1](#751-text-data-cleaning), expanded in [Module 20](#20-natural-language-processing-nlp) |
| 1.3.8 Handle Boolean Data | [7.5.2](#752-boolean-data) |
| 1.3.9 Handle Date/Time Data | [7.5.3](#753-date-and-time-data) |
| 1.3.10 Handle Large Numbers | [7.5.4](#754-large-numbers) |
| Data Types, Issues and Preprocessing Techniques (table) | [6.2.2](#622-data-types-common-issues-and-preprocessing-techniques) |
| Transformations 1–8 (min-max through polynomial features) | [8.2](#82-feature-scaling-and-transformation) and [8.3](#83-feature-construction) |
| Which Technique Should You Use? (table) | [8.4](#84-choosing-a-transformation-technique) |
| 1.4 Exploratory Data Analysis | [Module 6](#6-exploratory-data-analysis-eda) |
| 1.5 Feature Engineering and Feature Selection | [Module 8](#8-feature-engineering-and-feature-selection) (visualization in [8.5.5](#855-visualization-for-feature-engineering-and-selection)) |
| 1.6 Data Splitting | [Module 9](#9-data-splitting-validation-strategy-and-data-leakage) |
| 1.7 Model Selection and Training | [10.9](#109-algorithm-selection-guide-classical-supervised-learning), [14.4](#144-hyperparameter-optimization), [14.5](#145-training-workflow-and-diagnostics) |
| 1.8 Model Evaluation | [Module 15](#15-model-evaluation-selection-and-comparison) |
| 1.9 Model Deployment | [Module 27](#27-model-deployment-and-serving) |
| 1.10 Model Monitoring and Maintenance | [Module 28](#28-monitoring-and-maintenance) |
| 2.1–2.13 Datasets | [Module 30](#30-practice-datasets), regrouped by task |
| 3. Machine Learning Categories (overview and summary table) | [4.2 Learning Paradigms](#42-learning-paradigms) |
| 3.1 Supervised Learning | [Module 10](#10-supervised-learning) and [Module 11](#11-ensemble-learning) |
| 3.2 Unsupervised Learning | [Module 12](#12-unsupervised-learning) |
| 3.3 Semi-Supervised Learning | [13.1](#131-semi-supervised-learning) |
| 3.4 Reinforcement Learning | [Module 24](#24-reinforcement-learning) |
| Machine Learning Algorithms diagram | [Appendix A](#appendix-a-machine-learning-algorithm-taxonomy) |

### C.2 Significant Corrections

| # | Original Statement | Correction | Location |
|---|---|---|---|
| 1 | $\log(X+1)$ of `[1, 10, 100, 1000]` gives `[0, 1, 2, 3]` | That is $\log_{10}(X)$; $\log_{10}(X+1) \approx$ `[0.301, 1.041, 2.004, 3.000]` | [8.2.3](#823-log-transformation-log-scaling) |
| 2 | Data splitting happens after preprocessing | Split first; fit data-dependent preprocessing on training data only | [4.5](#45-the-machine-learning-lifecycle), [9.4](#94-data-leakage) |
| 3 | "Label encoding" for ordered categories | Use explicit ordinal encoding; `LabelEncoder` is for targets and orders alphabetically | [8.1.2](#812-ordinal-encoding-ordered-categories) |
| 4 | Use standardization when data is normally distributed | Standardization does not require (or produce) normality | [8.2.2](#822-z-score-standardization-standardization) |
| 5 | Scaling makes features contribute equally | Scaling equalizes ranges only; tree models are scale-invariant | [8.2](#82-feature-scaling-and-transformation) |
| 6 | Remove values outside 1.5 × IQR | Fences are $Q_1 - 1.5\,\text{IQR}$ and $Q_3 + 1.5\,\text{IQR}$ | [7.4.1.2](#7412-statistical-methods) |
| 7 | Z-score with a 3σ threshold as a general outlier rule | Outliers mask themselves by inflating σ; use the modified Z-score | [7.4.1.2](#7412-statistical-methods) |
| 8 | Robust scaling is not affected by outliers | Less affected, not unaffected; outliers remain extreme | [8.2.4](#824-robust-scaling-median-and-iqr-scaling) |
| 9 | Convert large numbers to scientific notation | A display format only; use transforms, scaling, or proper dtypes | [7.5.4](#754-large-numbers) |
| 10 | Target encoding with mean target values (no caveat) | Use out-of-fold encoding and smoothing to avoid leakage | [8.1.3](#813-target-encoding-high-cardinality-categories) |
| 11 | "K-Means Classifier" listed under classification | K-Means is unsupervised clustering | [10.9](#109-algorithm-selection-guide-classical-supervised-learning) |
| 12 | LDA listed as unsupervised dimensionality reduction | LDA is supervised | [12.2.4](#1224-supervised-dimensionality-reduction) |
| 13 | PCA and ICA listed under clustering (diagram) | They are dimensionality reduction methods | [12.2.4](#1224-supervised-dimensionality-reduction), Appendix A |
| 14 | "Multivariate Regression" (diagram) | Multiple regression = many inputs; multivariate = many outputs | [10.2.1](#1021-linear-regression) |
| 15 | SVM listed for classification only | SVMs also do regression (SVR) | [10.9](#109-algorithm-selection-guide-classical-supervised-learning) |
| 16 | MCTS listed among RL learning algorithms | A model-based planning/search method | [24.5](#245-model-based-methods) |
| 17 | Text cleaning (stop words, punctuation removal) applies to BERT | Transformers use raw text with their own tokenizer; BERT embeddings are contextual | [7.5.1](#751-text-data-cleaning) |
| 18 | Boston Housing dataset recommended | Removed from scikit-learn 1.2 for ethical reasons; no income feature; use California or Ames Housing | [30.3.3](#scope-california-housing) |
| 19 | Bank Marketing: scale and use `duration` | `duration` is target leakage; exclude it for realistic models | [30.2.3](#3023-bank-marketing-dataset) |
| 20 | House Prices: impute `PoolQC` / garage values | `NA` there means "feature absent" (structural) | [30.3.2](#3032-house-prices-dataset-ames-iowa) |
| 21 | MNIST: "resizing" = flattening; pixel outliers | Flattening is reshaping; pixel values are bounded; look for label errors | [30.4.1](#3041-mnist-dataset) |
| 22 | Google Play: categorically encode rating and price | They are numeric; they need cleaning and type conversion | [30.6.1](#3061-google-play-store-apps-dataset) |
| 23 | Heart Disease: "exercise habits" | The features are exercise **test** results | [30.2.4](#3024-heart-disease-dataset) |
| 24 | Wine Quality: impute missing values | The original dataset has no missing values; quality is an ordinal, imbalanced target | [30.3.4](#3034-wine-quality-dataset) |
| 25 | Heroku as a free deployment option (implied) | Free tier ended November 2022; Streamlit is for demos, not serving APIs | [27.3](#273-serving-models-via-apis), [27.4](#274-deployment-platforms) |
| 26 | Video: CNNs/LSTMs only | Also 3D CNNs and video transformers | [6.2.2](#622-data-types-common-issues-and-preprocessing-techniques) |
| 27 | Live dashboards with Matplotlib/Seaborn | Static plotting libraries; use Grafana, BI tools, or web dashboards for live monitoring | [28.5](#285-visualization-for-monitoring) |

### C.3 Newly Added Areas

Version 2.0 adds the beginner launch, elementary mathematics, probabilistic ML and uncertainty, survival analysis, search and information retrieval, audio and speech, research practice, and mastery/capstone chapters. Existing chapters now include substantive skill checkpoints, evaluation boundaries, production exercises and links to the new chapters. With `ML.pdf` unavailable to a downstream builder, use this inventory as the preserved source map.

The previous edition added the following scope. Prerequisites and tooling; mathematical foundations; probability, statistics, and causal inference; ML fundamentals (generalization, bias–variance); data labeling and governance; data leakage and validation strategy; imbalanced data; ensemble learning; association rules and density estimation in depth; self-supervised learning; loss functions, optimizers, and regularization; hyperparameter optimization and AutoML; extended evaluation (calibration, error analysis, statistical comparison); interpretability; responsible AI (fairness, privacy, security); deep learning; time series; NLP; computer vision; recommender systems; generative AI and foundation models (LLMs, RAG, agents, diffusion); expanded reinforcement learning; ML system design; MLOps; serving and inference optimization; detailed monitoring and drift; distributed and scalable ML; projects and portfolio guidance; learning resources.

### C.4 Original PDF Elements Preserved in Version 2.0

| PDF pages | Source coverage | Canonical home |
|---|---|---|
| 1–2 | Problem definition, collection, missingness, duplicates, inconsistent formats | §§5.1–5.2, 7.1–7.3 |
| 3–4 | Outliers, scaling, categorical, text, Boolean, temporal and large-number cleaning | §§7.4–7.5, 8.1–8.2 |
| 5 | Data type and preprocessing comparison, including conditional grayscale conversion | §§6.2.2, 21.2 |
| 6–8 | Eight transformations, formulas, worked examples and selection table | §§8.2–8.4 |
| 9–10 | EDA, feature selection, splitting, training, metrics and deployment | Chapters 6, 8–10, 14–15, 27 |
| 11–15 | Monitoring and 13 dataset categories | Chapter 28; the dataset map below |
| 16–18 | Learning categories and comparison table | §4.2 and Chapters 10–13, 24 |
| 19 | Algorithm taxonomy and semi-supervised regression branch | Appendix A and §13.1 |

| PDF dataset | Curriculum section |
|---|---|
| Salary and Experience | 30.3.1 |
| Titanic | 30.2.1 |
| House Prices | 30.3.2 |
| Iris | 30.2.5 |
| Adult Income | 30.2.2 |
| Wine Quality | 30.3.4 |
| Boston Housing, historical with replacement | 30.3.3 |
| MNIST | 30.4.1 |
| Customer Segmentation | 30.5.1 |
| Bank Marketing | 30.2.3 |
| Heart Disease | 30.2.4 |
| Fashion-MNIST | 30.4.2 |
| Google Play Store Apps | 30.6.1 |

---

## Appendix D: Required Starter Fixtures

The starter examples below have fixed inputs and checkable outputs. The published course should provide complete scripts, diagrams that use these values, and runnable checks. Use synthetic data for every required starter and pre-call lab.

### D.1 Learn a First Prediction Rule

Start with the familiar question from §32.3. Will an order arrive late? The only input here is its item count, which is known when the order is submitted. The label is whether it was late. The label becomes known later.

#### D.1.1 Pick the Rule With Training Rows

Teach learners to try a few rules and pick the one that matches the most known answers. “At least 4” includes 4. A threshold of 4 predicts late for orders of 4 or more items.

| Item count | Was it late? |
|---:|---|
| 2 | No |
| 3 | No |
| 4 | Yes |
| 5 | No |

| Candidate threshold | Correct training guesses |
|---:|---:|
| 3 | 2 out of 4 |
| 4 | 3 out of 4 |
| 5 | 2 out of 4 |

Ask the learner to trace threshold 4 by hand, then run the same calculation in Python. If several thresholds get the same score, pick the smaller threshold according to the predeclared rule. This small search teaches fitting without requiring algebra.

#### D.1.2 Freeze the Rule and Check New Rows

Keep the threshold of 4. Open these three evaluation rows only after the rule has been chosen. Two of three guesses match. The order with 5 items is a false alarm because the rule forecasts late and the order arrives on time. Label this result as a small synthetic demonstration.

| Item count | Frozen prediction | Was it late? |
|---:|---|---|
| 2 | No | No |
| 5 | Yes | No |
| 6 | Yes | Yes |

Reference example for the lesson author. Explain the loops and comparison before learners use the full script, then link the script and the tested output beside the example.

```python
training_rows = [(2, False), (3, False), (4, True), (5, False)]
best_threshold = 3
best_correct = -1

for threshold in [3, 4, 5]:
    correct = 0
    for item_count, was_late in training_rows:
        prediction = item_count >= threshold
        if prediction == was_late:
            correct += 1
    print(threshold, correct)
    if correct > best_correct:
        best_correct = correct
        best_threshold = threshold

assert best_threshold == 4
assert best_correct == 3
evaluation_rows = [(2, False), (5, False), (6, True)]
evaluation_predictions = []
evaluation_correct = 0
for item_count, was_late in evaluation_rows:
    prediction = item_count >= best_threshold
    evaluation_predictions.append(prediction)
    if prediction == was_late:
        evaluation_correct += 1

assert evaluation_predictions == [False, True, True]
assert evaluation_correct == 2
print("Chosen threshold:", best_threshold)
print("Evaluation correct:", evaluation_correct, "of", len(evaluation_rows))
```

The three printed pairs are `3 2`, `4 3`, and `5 2`. The two final lines read `Chosen threshold: 4` and `Evaluation correct: 2 of 3`.

### D.2 Freeze the Pre-Call Capstone Contract

#### D.2.1 Raw Records and Clean Outputs

- Generate four chronological cohorts with 48 distinct synthetic customer IDs per cohort and two legitimate call opportunities per customer. Use fixed, repeatable inputs, labels and timestamps. Use cohort start days 0, 35, 70 and 105 on a synthetic timeline. Set each first call to its cohort start plus `customer_index % 10` days. The second call occurs seven days later. The same customer stays in one cohort.
- A row is one call opportunity identified by `call_id`. At prediction time the call has yet to start. Store `customer_id`, `prediction_time_utc`, and each prediction-time feature or the source records needed to reconstruct it. Keep `call_id`, the customer ID, and the calendar cutoff as split and audit fields unless a stated project design explicitly licenses their use as predictors. Store `subscribed_within_7d` as the label, available in the final data feed ten days after prediction, with `label_available_at_utc`. Treat `call_duration_seconds` as a deliberately forbidden post-call field.
- Use a deterministic generator with an explicit version, stable row order, and a label rule documented for the instructor. Produce 384 valid call opportunities and both classes in all four cohorts. Append two exact copies of distinct valid rows and two different malformed rows with unique call IDs. Test 388 raw rows, two replay duplicates, two quarantined malformed rows, and 384 distinct clean calls. Treat legitimate repeated customers as valid calls. Clearly mark a permitted blank feature so the learner can test training-only imputation.
- Read raw fields as text first. Validate mandatory identifiers and timestamps, standardize known representations, detect exact replay by call ID and payload, and quarantine conflicting duplicates or invalid fields. Save raw input unchanged for comparison. Emit typed clean rows, a row-level audit and a reject file with reason codes. Reuse the same deterministic rules for new input. Fit imputation, scaling, and categorical encoders separately on the appropriate fitting rows. Retain the expected prediction schema and say how the pipeline handles an unseen category.

#### D.2.2 Split Before Fitting and Use Labels Only When Available

Assign whole cohorts in order to training, calibration, policy selection, and final evaluation. Hold out the last cohort from every fitting and decision step. Verify 96 cleaned opportunities per cohort, no overlap of customer IDs or call IDs across partitions, and strictly increasing prediction times between cohorts. Check that the latest label from each earlier cohort arrives before the first prediction in the next cohort. Interpret the final cohort as a future new-customer evaluation under this generator. If comparing a different policy for existing customers, define a distinct time-based design with features that are provably available at the cutoff.

For the core capstone, declare a single candidate family and fixed hyperparameters before fitting. The first cohort is too short for a chronological tuning fold that keeps each customer’s complete history and uses only labels already available at prediction time. Use a separate earlier development cohort or a specifically designed maturity-aware, customer-disjoint protocol for an optional tuning exercise. Verify its boundary assertions independently. In the core exercise fit the declared preprocessing pipeline and classifier on the first cohort, calibrate on the second, and choose a threshold or review budget on the third. Define actions, costs, and the tie rule before the fourth is opened. Reuse the frozen pipeline, calibrator, and policy on the final cohort. Report decision utility, probability reliability, confusion counts, and uncertainty appropriate to customer groups. Compare with a simple declared baseline. Keep any deliberately contaminated comparison with the forbidden post-call field separate from valid results.

---

## Appendix E: Beginner Glossary

Use this starting glossary when building the course-wide searchable glossary. Each generated entry gives a plain definition, a tiny example, an exact first-use link, and references to its technical extensions. Add entries for specialist terms at their actual first use.

| Word or symbol | What it means in this course | Tiny example and first lesson |
|---|---|---|
| Row | One record in a table | One order is one row. §32.3.1 |
| Column | The same field for every row | The number of items is one column. §32.3.1 |
| Feature | A value the model can use when it predicts | Item count is known when the order arrives. §4.4.1 |
| Label or target | The answer you want a model to predict | Whether the order was late is learned later. §4.4.1 |
| Prediction | The answer produced for a particular input | The rule says “late” for four items. §32.3.1 |
| Training | Using examples to choose a rule or its values | Pick the threshold that best matches four known answers. §32.3.2 |
| Baseline | A simple comparison to beat or keep | Predict the usual outcome and compare a new model with it. §10.1 |
| Validation | Checking candidates during development | Try two thresholds without looking at the final test. §9.1 |
| Test or holdout | Data reserved for evaluating the final choice | Open the last group of orders after selecting the rule. §9.1 |
| Leakage | Giving the learning or evaluation process an unfair look at information it should not use | A call’s duration is unavailable before the call. §9.4.1 |
| Mean | Add the numbers and divide by their count | 2 and 4 average to 3. §33.1.1 |
| Median | The middle value after sorting, or the average of the two middle values | The middle of 2, 4, and 40 is 4. §40.2.2 |
| Percentage | A share written out of 100 | 3 out of 4 is 75%. §33.1.1 |
| Axis | A line that gives a graph its measuring scale | The horizontal axis can count minutes. §33.2.1 |
| Shape | The size of an array along each direction | Three rows and two columns gives shape (3, 2). §1.2.1 |
| Missing value | A value absent from the source record | A blank item count is missing. Zero can be a valid count. §7.1.1 |
| Outlier | An unusual observation relative to a stated group | 40 is unusual beside readings around 10–18; check why before changing it. §7.4 |
| False alarm | A positive prediction when the actual answer is negative | The rule says “late” and the order arrives on time. §15.1.1 |
| Threshold | A cutoff that turns a score into an action | Review a score at or above the chosen cutoff. §15.1.4 |
| Calibration | How well predicted probabilities match observed frequencies | Among similar predictions near 20%, check how many events occur. §15.1.3 |
| Drift | A change in the data or the conditions in which the model runs | New routes produce different trip times. §28.1.2 |

## Appendix F: Adoption of the Gap Reviews

| Review finding | Where it is addressed |
|---|---|
| Beginner path left lesson selection ambiguous | §0.2 specifies sections and evidence in order. §§32.3.1–32.3.2 and Appendix D bridge a hand-written rule and a learned rule. |
| Cleaning was described as separate techniques | Chapter 40 defines a raw-to-clean practice lab, explicit fixtures, transfer, and a reusable contract. |
| Split, class proportions, and target transformations needed worked examples | §§9.3.5, 7.6.1, and 10.2.6 define concrete lessons with evaluation boundaries. |
| Topics named in one file lacked a clear home in the other | §§13.3.3 and 23.3.6 teach curriculum learning and MCP. The prompt maps checklist items to canonical chapters. |
| Independent use, page quality and beginner accessibility needed observable proof | §0.4 sets a pilot checkpoint, §§0.5–0.7 define integrated teaching reviews, and Chapter 39 specifies learning evidence. |
| PDF and final delivery rules were ambiguous | The generation prompt defines PDF scope, file roles, a scored usability gate, and clean release packaging. |
| New topic audit found missing data integrity exercises | §§5.2.8, 7.3.1.1 and 40.3.3 teach safe joins and declared import formats. |
| Evaluation needed examples of sampling, incomplete outcomes, human review and broken experiments | §§3.3.6, 9.3.6, 15.1.6 and 15.8.1 and the classical capstone define the checks and claims. |
| Production needed a schema migration, batch retry and label matching | §§26.4.1, 27.1.1 and 28.1.4 feed the local production capstone. |
| Specialist choices lacked lessons on partial pooling, counts with many zeros, ordered errors and classification sets | §§10.2.7, 15.3.1, 34.2.3 and 34.4.3 define the learning outcomes. |
