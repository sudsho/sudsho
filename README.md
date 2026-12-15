<div align="center">

# Hi, I'm Dr. Sudhanshu Srivastava

### Senior Data Scientist @ Michigan Medicine · Foundation AI Models for ECG

<a href="https://github.com/sudsho">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sudsho/sudsho/output/contributions-dark.svg">
    <img alt="GitHub contributions in the last year" src="https://raw.githubusercontent.com/sudsho/sudsho/output/contributions-light.svg">
  </picture>
</a>

[![Typing SVG](https://readme-typing-svg.demolab.com/?lines=Senior+Data+Scientist+%40+Michigan+Medicine;Foundation+AI+Models+for+ECG;Cardiometabolic+Disease+%C2%B7+Women%27s+Heart+Health;PhD+%C2%B7+Multi-Agent+RL+%C2%B7+Causal+ML&font=Fira+Code&center=true&width=820&height=45&color=58a6ff&size=18)](https://github.com/sudsho)

**Publications in IISE, IJPR, ESWA, Nature Sci. Reports · 8+ years in research and industry**

[![Website](https://img.shields.io/badge/Portfolio-sudsho.github.io-0A0A0A?style=for-the-badge&logo=github&logoColor=white)](https://sudsho.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/sudhanshusri)
[![Google Scholar](https://img.shields.io/badge/Google_Scholar-4285F4?style=for-the-badge&logo=google-scholar&logoColor=white)](https://scholar.google.com/citations?user=hu5imaoAAAAJ&hl=en)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:sudhanshu.iit.bit@gmail.com)

</div>

---

## 🫀 What I'm Working On

I'm a **Senior Data Scientist at Michigan Medicine**, where I'm developing **foundational AI models to advance ECG-based detection and endotyping of cardiometabolic diseases**, with a particular focus on **women's cardiovascular health**. By leveraging large-scale clinical datasets, deep learning, and scalable computational infrastructure, my work aims to bridge cutting-edge AI research and clinical practice, enabling more precise disease characterization, personalized risk assessment, and data-driven healthcare decision-making.

---

## 👋 About Me

PhD in Industrial & Systems Engineering from the **University of Louisville** (2026), where I worked as an **AI Engineer (GRA)** on the **IBM-UofL** project (NSF-funded IBM GOALI). My dissertation, *"Hierarchical Multi-Agent Reinforcement Learning for Quality-Aware Intelligent Distributed Manufacturing"*, built a three-level AI framework validated on real semiconductor server-line data.

Earlier degrees: MTech from **IIT Dhanbad**, BE from **BIT Mesra**, and an AI/ML PG program from **UT Austin**.

I own the full pipeline: research design, data engineering, model training, large-scale evaluation, deployment.

---

## 💼 Experience

**Senior Data Scientist** · Michigan Medicine · Dec 2026 - Present<br>
*Full-time · Ann Arbor, Michigan, United States*

<details open>
<summary><b>AI Engineer (GRA)</b> · IBM-UofL · Aug 2024 - Oct 2026</summary>

*Full-time · Kentucky, United States · Hybrid*

- Deployed a three-level closed-loop AI decision platform in production at IBM Poughkeepsie, cutting causal-graph error 62.5% versus eight state-of-the-art baselines at 96.1% decision accuracy, by fusing counterfactual multi-agent RL, constraint-aware RL scheduling and multi-site MARL.
- Raised scheduling completion to 98.5% with 60x to 110x faster inference and cut multi-site operating cost 8.1%, within 0.4% of the exact integer-programming benchmark, by designing a lexicographic hierarchical actor-critic and a hierarchical MARL coordinator.
- Architected a production multi-agent healthcare platform with Gresham Smith and UofL Healthcare, sustaining roughly 500 concurrent sessions, 100,000 governed tool calls per day and over 99.9% availability across 10 to 12 agents and 30 to 40 MCP tools on PHI.
- Raised grounded-answer accuracy from 78% to 92% and cut expert research time 43% on that engagement, by building a RAG and knowledge-graph assistant with hybrid retrieval, reranking, enforced citations and automated faithfulness evaluation.
- Held over 99% authorization and audit coverage across 1 to 2 million agent operations with zero unauthorized accesses in 2,000+ negative tests, by implementing OAuth 2.0 token exchange, scoped delegation, RBAC/ABAC and HIPAA and NIST 800-53 audit logging.
- Cut model-release cycles from three weeks to five days and production defects 35%, by standardizing FastAPI services, golden-dataset regression gates, MLflow tracking, Docker packaging and canary rollout on Kubernetes.
- Improved video-generation FVD roughly 15 to 25% over the pretrained baseline, by fine-tuning latent video diffusion transformers on 100K to 500K clips across 16 to 32 GPUs and 2 to 4 nodes with FSDP, DeepSpeed ZeRO-3 and NCCL.
- Improved LLM task success from 58% to 72% and cut reward-versus-task mismatch 35%, by training a reward model on 30K preference pairs and controlling reward hacking with KL regularization, reward ensembles and verifier rewards.

</details>

<details>
<summary><b>AI Consultant</b> · Hope and Dreams Trust · Feb 2024 - Jun 2024</summary>

- Cut document-processing time 72% across 100,000+ scholarship application, academic, financial and identity records, by building an OCR, semantic-classification and schema-driven entity-extraction pipeline on FastAPI with bounding-box provenance and risk-based human-review routing.
- Raised retrieval recall from 68% to 87% on a golden query-to-evidence set, by combining BM25 and dense retrieval with reciprocal rank fusion, metadata filtering, structure-aware chunking and second-stage reranking.
- Cut model and index refresh from two days to three hours and saved 18+ review hours weekly, by automating a versioned training pipeline on AWS SageMaker, Glue, SQL and MLflow with data-quality gates, incremental re-indexing and automatic regression comparison against production.
- Sustained 99.9% availability and cut p95 inference latency 38%, by moving OCR to asynchronous queue workers, persisting models at worker start, adding version-keyed Redis caching, batching embeddings and autoscaling each service on its own workload signal in Kubernetes.
- Detected 7% model drift within 24 hours and cut incident diagnosis from six hours to under one, by instrumenting feature-distribution monitoring, data-quality checks, structured logging and automated alerting.

</details>

<details>
<summary><b>Senior AI Research Associate</b> · Indian Institute of Management Ahmedabad · Aug 2023 - Dec 2023</summary>

*Full-time · Gujarat, India · Hybrid*

- Improved demand-forecast MAPE from roughly 22% to 13% across 500,000+ live transactions (Nykaa) and 500+ product categories on an industry research engagement with Nykaa, by engineering lag, rolling, price, promotion and hierarchical category features and ensembling gradient-boosted and time-series models under rolling-origin backtesting.
- Removed a systematic downward forecast bias, by separating genuine zero demand from stockout-driven zero sales and reconciling SKU forecasts against category-level totals.
- Built a synthetic evaluation corpus of 100K to 500K multi-turn conversations spanning 100 to 300 labelled intents, by generating from structured persona and scenario templates including adversarial and underspecified cases.
- Reached roughly 75 to 85% agreement with human preference judgments and 0.80 to 0.90 Spearman correlation with the reference ranking, by implementing ELO-style pairwise evaluation with randomized position order, hidden model identity and difficulty-stratified comparisons.
- Closed the synthetic-to-real gap to a real-versus-synthetic discrimination AUROC of roughly 0.50 to 0.60, by measuring Jensen-Shannon divergence and Wasserstein distance per intent and iteratively resampling generation toward the target distribution.

</details>

<details>
<summary><b>Applied AI Researcher</b> · UPES · Aug 2019 - Jul 2023</summary>

*Full-time · Uttarakhand, India · On-site*

- Achieved roughly 0.92 ROC-AUC and cut manual investigation workload 35% on 5 to 10 million CMS Medicare claim lines, by combining gradient-boosted risk scoring, unsupervised anomaly detection and provider-beneficiary graph analysis with a policy-grounded LLM explanation layer.
- Improved CT segmentation to roughly 0.90 to 0.92 mean Dice across 15,000 to 20,000 studies and reached 0.94 to 0.96 patient-level AUROC on 5,000 to 8,000 whole-slide images, in a UPES and AIIMS Rishikesh clinical AI collaboration using PyTorch, MONAI, DICOMweb, OpenSlide and attention-based multiple-instance learning.
- Cut 15-minute-ahead load-forecast RMSE 18% and simulated DER operating cost 8% while holding over 99% of bus voltages in range, by building AI forecasting and constrained dispatch validated on IEEE 13 to 123-node feeders and IEEE 14 to 118-bus cases in pandapower and OpenDSS.
- Reached roughly 85 to 91% end-to-end accuracy on grid-operations queries, by building a retrieval-augmented operator assistant that turns questions into schema-validated power-flow and contingency function calls so numbers come from simulators, not the model.
- Achieved roughly 0.91 to 0.94 macro AUROC on 20,000 to 100,000 12-lead ECG recordings, 3 to 5 points over a CNN baseline, by building filtering, beat-detection and augmentation pipelines feeding 1D ResNet and self-supervised transformer encoders.
- Improved degraded-visibility detection recall 10 to 15 points over RGB-only perception at 20 to 30 FPS, by engineering ROS 2 and PX4 RGB-thermal fusion on 8 to 12 Jetson Orin UAV platforms with CUDA and TensorRT across 300 to 500 flight hours.
- Raised conversational task accuracy from 74% to 91% and cut response latency 58%, by applying transformer models, retrieval augmentation, intent routing and inference optimization.
- Shipped five AI systems to 400+ users and secured three Government of India software copyrights, by leading 10 applied-AI programs and eight technical teams.

</details>

<details>
<summary><b>Scientist (D)</b> · Indian Institute of Remote Sensing (IIRS), Indian Space Research Organization (ISRO) · May 2018 - Jul 2019</summary>

*Uttarakhand, India · On-site*

- Worked as a Scientist at India's national space agency (ISRO), developing machine learning models for geospatial intelligence and remote sensing data analysis.
- Applied ArcGIS, remote sensing pipelines, and ML algorithms to extract actionable insights from satellite imagery.
- Developed a SAR-optical data fusion pipeline (Sentinel-1 + Sentinel-2) for human settlement detection; improved class separability from TD=1.025 to TD=1.93 (+88%), achieving 92% classification accuracy (κ=0.90) on government-funded geospatial project

</details>

<details>
<summary><b>Data Scientist</b> · Maven General Contracting L.L.C. · Jun 2016 - Jul 2017</summary>

*Full-time · Abu Dhabi Emirate, United Arab Emirates · On-site*

- Achieved 92% predictive-maintenance accuracy and cut unplanned equipment downtime 18%, supporting roughly AED 3.5 million in annual savings, by engineering vibration, thermal, electrical and maintenance-history features into gradient-boosted failure models with time-separated validation and leakage control.
- Surfaced developing failures with no labelled precedent, by adding an asset-level anomaly layer over per-equipment baselines and tuning alert thresholds on warning lead time rather than classification accuracy alone.
- Cut the time from detecting abnormal equipment behaviour to initiating the right maintenance action 70%, by exposing risk scores through REST APIs and building a ranked fleet dashboard with feature-level explanations, baseline comparisons and recommended actions.
- Improved demand and resource forecast accuracy 15% and cut planning time from two days to three hours, by automating Python and SQL feature, training, validation and inference pipelines.
- Cut data-processing latency from 24 hours to 40 minutes at 99.5% pipeline reliability, by moving to incremental processing with automated validation.

</details>

---

## 📚 Selected Publications

- **CF-MARL-SMV2D**: Counterfactual Multi-Agent RL for Causal Defect Analysis in Manufacturing *(IJPR, 2026)*
- **HMARL**: Hierarchical Multi-Agent RL for Distributed Production Management *(IISE Annual Conference 2026, accepted)*
- **LGRGANN**: Cost-Sensitive Bayesian Optimization with Label Reconstruction under 20%+ Missing Labels *(Expert Systems with Applications, under review)*
- **LHAC**: Lexicographic Hierarchical Actor-Critic for Quality-Aware Job-Shop Scheduling *(under prep)*
- Human Settlement Detection Using SAR-Optical Data Fusion *(IISE Annual Conference 2026 proceedings)*
- Integrated ML Approach for Defect Analysis in Semiconductor Industry *(IISE 2025)*
- Hybrid RL + CPLEX Warm-Start for Capacity-Stressed Job-Shop Scheduling *(IISE Transactions, in revision)*
- Reinforcement Learning for Pricing Decisions on Nykaa's $7B+ E-commerce Platform *(IIM Ahmedabad working paper)*

[Full list on Google Scholar →](https://scholar.google.com/citations?user=hu5imaoAAAAJ&hl=en)

---

<details>
<summary><b>🔬 PhD Research Highlights</b></summary>

| | |
|---|---|
| **Within 0.44% of ILP** on 500-order manufacturing schedule (HMARL) | **8.08% cost reduction** on distributed manufacturing operations |
| **96.1% accuracy** on CF-MARL defect prediction | **62.5% SHD reduction** vs 8 SOTA methods on causal DAG discovery |
| **500K+ transaction records** analyzed on Nykaa's $7B+ platform | **22% → 13% MAPE** improvement on demand forecasting |

**Reinforcement Learning at Production Scale**: Multiple deep RL frameworks (CF-MARL-SMV2D, LGRGANN, LHAC, HMARL) validated end-to-end on Fortune 500 manufacturing data. Near-optimal on realistic instances (within 0.44% of ILP on 500-order schedules) at production runtime.

**Causal ML and DAG Discovery**: Counterfactual MARL on 5,173 records, beats 8 SOTA methods (NOTEARS, DAGMA, ALIAS, etc.). 62.5% reduction in Structural Hamming Distance, 0.93 TPR / 0.04 FDR.

**Hybrid AI + OR**: Hybrid RL+CPLEX warm-start pipelines, lexicographic dual-agent schedulers (LHAC), Bayesian optimization with cost-sensitive imputation (LGRGANN, WBO-CIMP).

**Multi-Agent Systems**: Hierarchical multi-agent RL (HMARL) coordinating product, factory, and system levels. 8.08% cost reduction, near-ILP quality at scale.

</details>

<details>
<summary><b>🛠 Tech Stack</b></summary>

- **Languages**: Python (expert), C++, Go, SQL, MATLAB, LaTeX
- **ML/DL**: PyTorch, TensorFlow, JAX, scikit-learn, XGBoost, LightGBM
- **RL**: Stable-Baselines3, Gymnasium, PettingZoo, Ray RLlib, TRL (GRPO/PPO/DPO)
- **LLMs / GenAI**: HuggingFace Transformers, LangChain, LangGraph, vLLM, Pydantic AI, instructor
- **MLOps / Serving**: FastAPI, Streamlit, Docker, Kubernetes, KServe, Triton, MLflow, W&B, BentoML
- **Causal / OR**: DoWhy, EconML, NetworkX, CPLEX, Gurobi, scipy.optimize
- **Data**: pandas, NumPy, Polars, PySpark, DuckDB, Postgres, Redis, ChromaDB, FAISS
- **Cloud**: AWS (Lambda, SageMaker, ECS, EC2, S3), GCP, Terraform, ArgoCD
- **Vision**: OpenCV, MONAI, segmentation_models_pytorch, open_clip, YOLO, Faster R-CNN
- **NLP / Speech**: spaCy, NLTK, sentence-transformers, faster-whisper

</details>

<details>
<summary><b>🚀 Selected Projects</b> (60+ repos across ML, deep learning, RL, LLMs and MLOps)</summary>

Each links to the repo README with problem statement, dataset, approach, and how to run.

### Reinforcement Learning & Multi-Agent

| | |
|---|---|
| 🦾 [**marl-supply-chain**](https://github.com/sudsho/marl-supply-chain) - Multi-echelon supply chain with IPPO + MAPPO + QMIX, PettingZoo env, OOD eval. | 🏭 [**causal-rl-manufacturing**](https://github.com/sudsho/causal-rl-manufacturing) - Causal RL on a simulated semiconductor fab line; structural causal model + auxiliary causal head. |
| 🤖 [**dqn-cartpole-rl**](https://github.com/sudsho/dqn-cartpole-rl) - DQN, double-DQN, dueling DQN on CartPole + LunarLander. | 🚚 [**federated-learning-dp**](https://github.com/sudsho/federated-learning-dp) - Differentially-private FedAvg with opacus, non-IID partitioning. |

### Causal Inference & Decision Intelligence

| | |
|---|---|
| 🧪 [**counterfactual-reasoning-engine**](https://github.com/sudsho/counterfactual-reasoning-engine) - SCM-based counterfactual reasoning, do-calculus, twin networks. | 📈 [**causal-inference-toolkit**](https://github.com/sudsho/causal-inference-toolkit) - DoWhy-style library: back-door, front-door, IV, DML, sensitivity analysis. |

### LLMs, Agents, Generative AI

| | |
|---|---|
| 🎨 [**multimodal-rag-vision-text**](https://github.com/sudsho/multimodal-rag-vision-text) - Multi-modal RAG over images + text using CLIP, FAISS index. | 🎙 [**realtime-voice-rag-agent**](https://github.com/sudsho/realtime-voice-rag-agent) - Voice-interface RAG demo: FastAPI/WebSocket, faster-whisper, ChromaDB, streaming TTS. Terraform ECS stack authored. |
| 💻 [**agentic-coding-assistant**](https://github.com/sudsho/agentic-coding-assistant) - Coding agent with sandboxed Docker execution and self-critique loop. | 📚 [**enterprise-doc-search-rag**](https://github.com/sudsho/enterprise-doc-search-rag) - Enterprise RAG over policy docs with citations, hybrid retrieval, RAGAS eval. |
| 🛠 [**tool-using-agent-framework**](https://github.com/sudsho/tool-using-agent-framework) - Tool-using agent framework with structured outputs and tracing. | 🎯 [**lora-dpo-finetuning-pipeline**](https://github.com/sudsho/lora-dpo-finetuning-pipeline) - End-to-end SFT + DPO LoRA fine-tuning pipeline (Qwen2.5-1.5B). |
| 🧠 [**mini-gpt-from-scratch**](https://github.com/sudsho/mini-gpt-from-scratch) - Decoder-only GPT trained from scratch on Tiny Shakespeare. | 🔬 [**time-series-foundation-model**](https://github.com/sudsho/time-series-foundation-model) - Patch-based time-series transformer, self-supervised pretraining in PyTorch. |

### MLOps & Serving

| | |
|---|---|
| 🏗 [**mlops-end-to-end-platform**](https://github.com/sudsho/mlops-end-to-end-platform) - MLOps reference platform scaffold: Feast, Prefect, MLflow, KServe, Evidently, Grafana. | ⚡ [**low-latency-inference-triton**](https://github.com/sudsho/low-latency-inference-triton) - Multi-model serving with TensorRT + Triton on Kubernetes. |
| 📊 [**aws-cost-optimizer-dashboard**](https://github.com/sudsho/aws-cost-optimizer-dashboard) - AWS cost dashboard with Terraform + Lambda. | 🛡 [**aws-threat-detection-pipeline**](https://github.com/sudsho/aws-threat-detection-pipeline) - AWS threat-detection pipeline: GuardDuty + EventBridge + Step Functions. |

### Computer Vision

| | |
|---|---|
| 🩺 [**medical-imaging-segmentation-mlops**](https://github.com/sudsho/medical-imaging-segmentation-mlops) - 3D CT lung segmentation with nnU-Net + MONAI. | 🖼 [**ddpm-from-scratch**](https://github.com/sudsho/ddpm-from-scratch) - Denoising Diffusion Probabilistic Models from scratch. |

### NLP, Speech, Recommendation

| | |
|---|---|
| 🗣 [**multilingual-nmt-production**](https://github.com/sudsho/multilingual-nmt-production) - Multilingual translation with mBART50 fine-tuning + LID. | 🎬 [**bert4rec-session-recommender**](https://github.com/sudsho/bert4rec-session-recommender) - Session-based BERT4Rec recommender. |
| 🔊 [**wav2vec-speech-recognition**](https://github.com/sudsho/wav2vec-speech-recognition) - Wav2Vec2 fine-tuning for ASR. | 🌐 [**transformer-from-scratch**](https://github.com/sudsho/transformer-from-scratch) - Encoder-decoder Transformer from scratch in PyTorch. |

### Systems & CS Depth

| | |
|---|---|
| 🗄 [**mini-sql-database**](https://github.com/sudsho/mini-sql-database) - SQL parser + planner + executor + B-tree index, in Python. | 🌳 [**btree-index-cpp**](https://github.com/sudsho/btree-index-cpp) - B-tree and B+ tree in C++17 with serialization and benchmarks. |
| 🔄 [**raft-consensus-go**](https://github.com/sudsho/raft-consensus-go) - Raft consensus library in Go with leader election. | ⚙️ [**mini-compiler-llvm**](https://github.com/sudsho/mini-compiler-llvm) - Compiler for a toy language with LLVM IR codegen. |

### Daily / Rolling

| | |
|---|---|
| 🧩 [**leetcode-solutions**](https://github.com/sudsho/leetcode-solutions) - LeetCode practice over the years. | 🧪 [**ml-experiments**](https://github.com/sudsho/ml-experiments) - Notebooks tracking the ML field from sklearn to modern agents. |

</details>

<details>
<summary><b>🎓 Education</b></summary>

| Degree | Institution | Year |
|---|---|---|
| **PhD**, Industrial & Systems Engineering | University of Louisville, USA | 2024 - 2026 |
| **MBA**, Operations Research | UPES Dehradun, India | 2023 - 2025 |
| **PG Program**, AI & Machine Learning | UT Austin (online) | 2019 - 2020 |
| **MTech**, Computer Science & Engineering | IIT Dhanbad, India | 2017 - 2019 |
| **BE**, Computer Science | BIT Mesra, India | 2012 - 2016 |

</details>

<details>
<summary><b>🏆 Awards & Service</b></summary>

- **Outstanding Service Award**, ISE Dept., University of Louisville (2026) - *top 2 of all graduate students*
- **ASQ Section 912 Scholarship** (2025) - research potential in Quality Engineering
- **NSF Student Travel Award**, IISE Annual Conference (2025) - NSF Award CMMI-2511912
- **Runner-up**, UofL Graduate School Three Minute Thesis Competition (2025)
- **President**, Indian Graduate Student Association, UofL (2025-26) - led 9-member board, 7+ events; org won Outstanding New Student Organization Award
- **GATE Fellowship**, 96+ percentile (IIT Dhanbad seat)
- **NTSE Scholar**, Government of India

</details>

<details>
<summary><b>📊 More GitHub Stats</b></summary>

<div align="center">

[![GitHub Streak](https://streak-stats.demolab.com/?user=sudsho&theme=dark&hide_border=true)](https://github.com/sudsho)

[![Profile Summary](https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=sudsho&theme=github_dark)](https://github.com/sudsho)

[![Repos per Language](https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=sudsho&theme=github_dark&exclude=jupyter+notebook,html,css,tex)](https://github.com/sudsho)

[![Most Commit Language](https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=sudsho&theme=github_dark&exclude=jupyter+notebook,html,css,tex)](https://github.com/sudsho)

</div>

</details>

---

<div align="center">

### Let's connect

📧 [sudhanshu.iit.bit@gmail.com](mailto:sudhanshu.iit.bit@gmail.com) · [Portfolio](https://sudsho.github.io) · [LinkedIn](https://linkedin.com/in/sudhanshusri) · [Google Scholar](https://scholar.google.com/citations?user=hu5imaoAAAAJ&hl=en)

[![Profile Views](https://komarev.com/ghpvc/?username=sudsho&label=Profile%20views&color=0e75b6&style=flat)](https://github.com/sudsho)

*"The greatest danger for most of us is not that our aim is too high and we miss it, but that it is too low and we reach it."* - Michelangelo

</div>
