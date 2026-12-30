# Vectors to Agents

**A four-year, self-directed degree programme in AI and Machine Learning Engineering**

This repository holds the syllabus, coursework and projects for an eight-semester programme that runs from mathematical foundations to production agentic systems. Its aim is to develop an engineer who can build, ship and lead AI products.

---

## Contents

- [Programme Objectives](#programme-objectives)
- [Programme Structure](#programme-structure)
- [Academic Policies](#academic-policies)
- [Year 1: Machine Learning](#year-1-machine-learning)
- [Year 2: Deep Learning](#year-2-deep-learning)
- [Year 3: Major Branches](#year-3-major-branches)
- [Year 4: Systems and Leadership](#year-4-systems-and-leadership)
- [Elective Tracks](#elective-tracks)

---

## Programme Objectives

On completion of the programme, the graduate will be able to:

- design, build and deploy machine learning and AI systems end to end;
- judge when AI is the appropriate solution, and when it is not;
- evaluate systems rigorously for quality, cost, latency and safety;
- review technical designs and lead engineering work.

## Programme Structure

| Year | Theme | Semester | Core courses |
|---|---|---|---|
| 1 | Machine Learning | 1 | 101 Python and Data for AI · 102 Maths for ML |
| | | 2 | 201 ML I: Supervised Learning · 202 ML II: Applied and Unsupervised |
| 2 | Deep Learning | 3 | 301 Deep Learning Foundations · 302 Shipping AI Apps |
| | | 4 | 401 Sequence Models, Attention and Transformers · 402 Generative Models |
| 3 | Major Branches | 5 | 501 NLP and Large Language Models · 502 Computer Vision |
| | | 6 | 602 LLM Engineering · 603 Distributed Training and Serving |
| 4 | Systems and Leadership | 7 | 701 Agentic AI Systems · 702 AI System Design |
| | | 8 | 801 MLOps · 802 Capstone |

## Academic Policies

### Workload and scheduling

- Each semester lasts 16 weeks, at approximately 15–20 hours per week.
- The maximum load is three courses per semester: two core and one elective.
- **Semester 1:** the two core courses run concurrently.
- **Semesters 2–7:** the first core course occupies Weeks 1–8 and the second Weeks 9–16.
- **Semester 8:** 801 occupies Weeks 1–8, alongside the semester-long Capstone.
- Electives begin in Semester 3 and run for the full semester. They are optional in Semesters 3–6, and may also be dropped later if the workload is too high.

### Progression

- Prerequisites are strict: no concept is used before it has been taught.
- Machine learning is completed in Year 1 and deep learning in Year 2.
- Python is the sole programming language. SQL and other tools are used as required.

### Project standards

| Applies | Requirement |
|---|---|
| Every semester project | Opens with a brief stating the user problem, whether AI is needed, and the success metric |
| Semester 4 onwards | Every project includes a design document, automated tests and CI/CD |
| Semester 5 | Reproduction of the key result of one research paper |

### Notation

**W** denotes a week. **U** denotes a unit of half a week, so 16 units equal 8 weeks.

---

## Year 1: Machine Learning

### Semester 1

#### 101 · Python and Data for AI

**Prerequisites:** None

| Weeks | Topics |
|---|---|
| W1–2 | Variables, control flow, functions, data structures |
| W3–4 | Files, errors, classes, modules, testing basics |
| W5 | Git, GitHub, command line, virtual environments |
| W6–7 | NumPy |
| W8–10 | pandas |
| W11 | Visualisation |
| W12–13 | SQL |
| W14 | APIs, data quality |
| W15–16 | Project |

**Resources:** [CS50P](https://cs50.harvard.edu/python) · [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/) · Pro Git · SQLBolt

**Project:** A reproducible data analysis ending in a recommendation.

#### 102 · Maths for ML

**Prerequisites:** School mathematics

| Weeks | Topics |
|---|---|
| W1–3 | Vectors, matrices, linear systems, vector spaces |
| W4 | Norms, inner products, projections |
| W5–6 | Eigenvalues, decompositions, SVD |
| W7–8 | Derivatives, gradients, chain rule, Jacobians |
| W9–10 | Probability, Bayes' rule |
| W11–12 | Distributions, expectation, variance, Gaussians |
| W13 | Sampling, estimation, hypothesis tests |
| W14 | Maximum likelihood, MAP |
| W15–16 | Gradient descent, convexity, constrained optimisation |

**Resources:** [Mathematics for Machine Learning](https://mml-book.com) · 3Blue1Brown · Supplementary statistics practice

**Assessment:** Problem sets; SVD compression and gradient descent implemented in NumPy.

### Semester 2

#### 201 · ML I: Supervised Learning (W1–8)

**Prerequisites:** 101, 102

| Week | Topics |
|---|---|
| W1 | Problem framing, baselines, data splits |
| W2 | Linear regression |
| W3 | Overfitting, bias–variance, regularisation |
| W4 | Cross-validation, tuning, data leakage |
| W5 | Logistic and softmax regression |
| W6 | Precision, recall, ROC, calibration, imbalance, cost of errors |
| W7 | k-nearest neighbours, naive Bayes |
| W8 | SVMs, kernels, project |

**Project:** A prediction model with error analysis and a Streamlit or Gradio demonstration.

#### 202 · ML II: Applied and Unsupervised (W9–16)

**Prerequisites:** 201

| Week | Topics |
|---|---|
| W9 | Decision trees |
| W10 | Bagging, random forests |
| W11 | Gradient boosting |
| W12 | Feature engineering and selection, pipelines, label quality, noisy labels, active learning |
| W13 | Clustering |
| W14 | PCA, Gaussian mixtures, EM, anomaly detection |
| W15 | Interpretability, fairness |
| W16 | Project |

**Project:** An end-to-end model on messy data, with a model card.

**Resources for 201 and 202:** [ISL with Python](https://statlearning.com) · [scikit-learn MOOC](https://inria.github.io/scikit-learn-mooc) · [CS229 notes](https://cs229.stanford.edu/syllabus-new.html)

### Year 1 Checkpoint

- [ ] Build linear and logistic regression from scratch.
- [ ] Take raw data through to an evaluated model.
- [ ] Explain why a model fails.

---

## Year 2: Deep Learning

### Semester 3

#### 301 · Deep Learning Foundations (W1–8)

**Prerequisites:** 202

| Units | Topics |
|---|---|
| U1–2 | Neural networks, activations, losses |
| U3–4 | Backpropagation; build an autograd engine |
| U5 | PyTorch, data loaders, GPUs |
| U6–7 | SGD, momentum, Adam, learning-rate schedules |
| U8–9 | Initialisation, normalisation, regularisation |
| U10 | Debugging training, experiment tracking |
| U11–13 | CNNs, residual connections |
| U14 | Augmentation, transfer learning |
| U15–16 | Project |

**Resources:** [Understanding Deep Learning](https://github.com/udlbook/udlbook) · [Dive into Deep Learning](https://d2l.ai) · [Karpathy, Zero to Hero](https://karpathy.ai/zero-to-hero.html)

**Project:** A CNN built from your own design, compared with a pretrained one.

#### 302 · Shipping AI Apps (W9–16)

**Prerequisites:** 202

| Units | Topics |
|---|---|
| U1–2 | Project structure, packaging, logging |
| U3–4 | FastAPI, validation, errors |
| U5–6 | Unit, data and model tests |
| U7–8 | Databases, prediction and feedback storage |
| U9–10 | Docker |
| U11–12 | CI/CD with GitHub Actions |
| U13 | Cloud deployment, secrets, rate limiting |
| U14 | Latency, monitoring, rollback |
| U15–16 | Project |

**Resources:** [Made With ML](https://github.com/GokuMohandas/Made-With-ML) · FastAPI and Docker documentation

**Project:** The 202 model deployed as a live, tested service.

#### Semester 3 Electives

| Elective | Prerequisites | Coverage |
|---|---|---|
| Recommender Systems | 202 | Collaborative filtering, matrix factorisation, ranking, cold start |
| Time Series | 202 | Decomposition, ARIMA, backtesting, boosted forecasting |
| Data Pipelines for ML | 202 | Ingestion, orchestration, validation, versioning |

### Semester 4

#### 401 · Sequence Models, Attention and Transformers (W1–8)

**Prerequisites:** 301

| Units | Topics |
|---|---|
| U1 | Tokenisation, embeddings, language modelling |
| U2–3 | RNNs, LSTMs, GRUs |
| U4 | Encoder–decoder and its bottleneck |
| U5–6 | Attention, multi-head attention |
| U7–9 | Transformers; build a small GPT |
| U10–11 | Encoder and decoder models, pretraining |
| U12 | Fine-tuning basics, Vision Transformers |
| U13–14 | Decoding, evaluation, training efficiency |
| U15–16 | Project |

**Resources:** [Understanding Deep Learning](https://github.com/udlbook/udlbook) · [Dive into Deep Learning](https://d2l.ai) · [Zero to Hero GPT lectures](https://karpathy.ai/zero-to-hero.html) · *Attention Is All You Need*

**Project:** A small Transformer of your own, compared with a fine-tuned pretrained model.

#### 402 · Generative Models (W9–16)

**Prerequisites:** 301, 401

| Units | Topics |
|---|---|
| U1–2 | Generative and discriminative models, latent variables |
| U3 | Autoencoders |
| U4–6 | KL divergence, variational inference, VAEs |
| U7 | Overview of GANs |
| U8 | Autoregressive models |
| U9–11 | Diffusion |
| U12 | Flow matching |
| U13 | Guidance, latent diffusion |
| U14 | Evaluation, misuse risks |
| U15–16 | Project |

**Resources:** [Understanding Deep Learning](https://github.com/udlbook/udlbook) · [Hugging Face Diffusion Course](https://huggingface.co/learn/diffusion-course)

**Project:** Train a small diffusion model and report its failures.

#### Semester 4 Electives

| Elective | Prerequisites | Notes |
|---|---|---|
| Speech and Audio | 301 | Transformer methods are taken after W8 |
| Graph ML | 301 | Graph attention is taken after W8 |
| Causal Inference and A/B Testing | 202 | |

### Year 2 Checkpoint

- [ ] Write backpropagation and a Transformer unaided.
- [ ] Fix a model that will not train.
- [ ] Deploy with tests and rollback.

---

## Year 3: Major Branches

> Review the topics and resources for Years 3 and 4 before starting them; the field moves quickly.

### Semester 5

#### 501 · NLP and Large Language Models (W1–8)

**Prerequisites:** 401

| Units | Topics |
|---|---|
| U1–2 | Text processing, subword tokenisers, n-grams |
| U3–4 | Classification, tagging, translation, summarisation |
| U5–6 | Pretraining data, embedding-based data filtering |
| U7–8 | Modern LLM architectures, long context |
| U9 | Scaling laws |
| U10–11 | Instruction tuning, prompting |
| U12–13 | Benchmarks, human evaluation, hallucination, bias |
| U14 | Multilingual NLP, including Indian languages |
| U15–16 | Project |

**Resources:** [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/) · [CS336](https://cs336.stanford.edu)

**Project:** A language system for a real task, measured against a baseline.

#### 502 · Computer Vision (W9–16)

**Prerequisites:** 401

| Units | Topics |
|---|---|
| U1–2 | Image formation, filtering, classical features |
| U3 | CNNs and Vision Transformers compared |
| U4–6 | Object detection |
| U7–8 | Segmentation |
| U9 | Self-supervised learning |
| U10–11 | Tracking, video |
| U12 | Overview of 3D vision (camera geometry, depth) |
| U13–14 | Labelling, robustness, edge deployment |
| U15–16 | Project |

**Resources:** [CS231n](https://cs231n.stanford.edu) · [Understanding Deep Learning](https://github.com/udlbook/udlbook)

**Project:** A detection or segmentation system with failure analysis.

#### Semester 5 Electives

| Elective | Prerequisites | Coverage |
|---|---|---|
| Search and Retrieval | 401 | BM25, dense retrieval, advanced vector indexing, reranking |
| Probabilistic ML | 202 | Bayesian inference, graphical models, Gaussian processes |

### Semester 6

#### 602 · LLM Engineering (W1–8)

**Prerequisites:** 302, 501

| Units | Topics |
|---|---|
| U1–2 | Model APIs, structured output, tool calling |
| U3–5 | Retrieval-augmented generation, HNSW and IVF indexes, retrieval metrics |
| U6–7 | Evaluation sets, automated judges, regression tests |
| U8–9 | Fine-tuning, LoRA, data preparation |
| U10 | Reinforcement learning primer |
| U11 | RLHF, DPO |
| U12–13 | Guardrails, prompt injection, cost, latency |
| U14–16 | Project |

**Resources:** [Hugging Face LLM Course](https://huggingface.co/learn) · Model provider documentation

**Project:** A live LLM product with evaluations and cost per request.

#### 603 · Distributed Training and Serving (W9–16)

**Prerequisites:** 302, 401
**Note:** Requires a budget for rented GPUs.

| Units | Topics |
|---|---|
| U1–2 | GPU basics, memory estimates, profiling |
| U3 | Mixed precision, gradient accumulation, checkpoints |
| U4–5 | Data parallelism (DDP) |
| U6–7 | Sharded training (FSDP, ZeRO) |
| U8 | Tensor and pipeline parallelism |
| U9 | Ray, fault recovery |
| U10–12 | KV cache, batching, serving engines |
| U13 | Latency and throughput, autoscaling, capacity |
| U14–16 | Project |

**Resources:** [Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook)

**Project:** Train on two or more GPUs, serve the model, and report speed, memory and cost.

#### Semester 6 Electives

| Elective | Prerequisites | Coverage |
|---|---|---|
| Reinforcement Learning | 301 | MDPs, Q-learning, policy gradients, PPO. Texts: Sutton and Barto; [Spinning Up](https://spinningup.openai.com) |
| Multimodal AI | 501, 502 | Vision–language models, CLIP, documents, video |
| Advanced Generative Models | 402 | Score-based models, advanced flow matching, video generation |
| Efficient Deep Learning | 401 | Pruning, distillation, quantisation |

### Year 3 Checkpoint

- [ ] Choose between prompting, retrieval, fine-tuning and training.
- [ ] Build evaluations that catch poor models.
- [ ] Estimate GPU cost.

---

## Year 4: Systems and Leadership

### Semester 7

#### 701 · Agentic AI Systems (W1–8)

**Prerequisites:** 602

| Units | Topics |
|---|---|
| U1–2 | Workflows and agents |
| U3–4 | Tool design, Model Context Protocol |
| U5–6 | Planning, memory, context |
| U7–8 | Multi-agent patterns and their costs |
| U9–10 | Agent evaluation, tracing |
| U11–12 | Permissions, sandboxing, human approval, prompt injection |
| U13 | Reliability, retries, cost |
| U14–16 | Project |

**Resources:** [Hugging Face Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) · [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)

**Project:** An agent with a measured success rate, cost and safety limits.

#### 702 · AI System Design (W9–16)

**Prerequisites:** 602, 603

| Units | Topics |
|---|---|
| U1–2 | From business problem to requirements and metrics |
| U3–4 | Data strategy, labelling, feedback, privacy |
| U5–6 | Batch and real-time design, feature and vector stores |
| U7–8 | Recommendation, search and LLM case studies |
| U9–10 | Cost per request, GPU budgets, build or buy |
| U11 | Reliability targets, fallbacks |
| U12–13 | Design documents, design and code reviews |
| U14 | Scoping, estimating, technical debt |
| U15–16 | Project |

**Resources (paid):** Chip Huyen, *Designing Machine Learning Systems* and *AI Engineering*

**Project:** A full design document with costs and rejected alternatives.

#### Semester 7 Electives

| Elective | Prerequisites | Coverage |
|---|---|---|
| AI Safety and Security | 602 | Red teaming, OWASP LLM Top 10, fairness, governance |
| Robotics | 502, Reinforcement Learning elective | Kinematics, perception, control, imitation learning |

### Semester 8

#### 801 · MLOps (W1–8)

**Prerequisites:** 702

| Week | Topics |
|---|---|
| W1 | Data, model and prompt versioning |
| W2 | Training and evaluation pipelines |
| W3 | Shadow, canary and A/B releases |
| W4 | Monitoring quality, latency and cost |
| W5 | Drift |
| W6 | Retraining policy |
| W7 | Incidents and postmortems |
| W8 | Audits, documentation, handover |

#### 802 · Capstone (W1–16)

**Prerequisites:** 701, 702
**Taken:** Alongside 801

| Weeks | Milestone |
|---|---|
| W1–2 | User interviews, brief, metrics |
| W3–4 | Design document and review |
| W5–8 | First version and evaluations |
| W9–10 | Release to real users |
| W11–14 | Monitor, fix, improve |
| W15–16 | Report, demonstration, postmortem |

**Requirement:** Work with at least one other person and lead the technical work.

#### Semester 8 Electives

| Elective | Prerequisites | Coverage |
|---|---|---|
| Research Paper Reproduction | 501 or 502 | Reproduce a paper and add your own extension |
| AI in a Chosen Domain | 501 or 502 | Applied work in a field such as finance or health |

---

## Elective Tracks

Tracks are suggested elective pathways from Semester 3 onwards.

| Track | Electives, in order |
|---|---|
| **LLM Products** | Data Pipelines → Causal Inference and A/B Testing → Search and Retrieval → Efficient Deep Learning → AI Safety → Paper Reproduction |
| **Vision** | Data Pipelines → Speech and Audio → Probabilistic ML → Multimodal AI → AI Safety → Chosen Domain |
| **Robotics** | Time Series → Graph ML → Probabilistic ML → Reinforcement Learning → Robotics → Paper Reproduction |
| **Recommendations and Decisions** | Recommender Systems → Causal Inference → Probabilistic ML → Efficient Deep Learning → AI Safety → Chosen Domain |
