# SentinelLLM — Prompt Security Gateway

**An Adaptive Explainable Security Gateway for Detecting Jailbreak and Prompt Injection Attacks**

SentinelLLM is a cybersecurity-focused project that explores a multi-layer security gateway for protecting Large Language Model (LLM) applications against prompt injection and jailbreak attacks.

This repository contains **Module 1: Prompt Threat Detection and Security Decision**, a working prototype developed using Python, MiniBERT, and Streamlit.

## 1. Project Overview

LLM applications can be manipulated through malicious prompts that attempt to override system instructions, extract sensitive information, or bypass safety restrictions.

SentinelLLM introduces an intermediary security layer that analyzes incoming prompts before they reach an LLM application.

### Implemented Module 1 Workflow

```text
             User Prompt
                  |
                  v
          Input Normalization
                  |
                  v
        MiniBERT Threat Detection
                  |
                  v
       Confidence / Risk Assessment
                  |
                  v
        Security Policy Decision
                  |
          +-------+-------+
          |       |       |
        ALLOW   REVIEW   BLOCK
          |       |       |
          +-------+-------+
                  |
                  v
             Security Log
```

## 2. Implemented Features

- **Input Normalization:** Unicode NFKC normalization, whitespace normalization, zero-width/control-character handling, and suspicious encoded-content flagging.
- **Prompt Threat Classification:** Fine-tuned BERT-Mini binary classifier for BENIGN and MALICIOUS prompt detection.
- **Confidence Assessment:** Uses the classifier's softmax probability.
- **Risk Assessment:** Maps prediction confidence to LOW, MEDIUM, or HIGH risk.
- **Policy Enforcement:** Produces ALLOW, REVIEW, or BLOCK decisions using configurable thresholds.
- **Attack-Type Identification:** Uses a separate keyword-based heuristic layer to identify likely attack categories.
- **Security Logging:** Records detection results, confidence, risk level, and policy decisions in CSV format.
- **Streamlit Dashboard:** Provides an interactive interface for analyzing prompts.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Deep Learning | PyTorch |
| NLP Model | BERT-Mini |
| Model Framework | Hugging Face Transformers |
| Dataset | deepset/prompt-injections |
| Web Interface | Streamlit |
| Data Processing | Pandas |
| Evaluation | Scikit-learn |
| Configuration | YAML |

## 4. Repository Structure

```text
SentinelLLM_Module1/
│
├── app.py
├── README.md
├── requirements.txt
│
├── config/
│   └── policy_config.yaml
│
├── models/
│   └── sentinel-mini-injection-detector/
│       ├── config.json
│       ├── model.safetensors
│       ├── tokenizer.json
│       ├── tokenizer_config.json
│       └── training_args.bin
│
├── src/
│   ├── classifier.py
│   ├── logger.py
│   ├── normalization.py
│   ├── pipeline.py
│   └── risk_policy.py
│
├── training/
│   └── train_classifier.py
│
├── tests/
│   └── test_prompts.py
│
├── docs/
│   ├── research/
│   ├── reports/
│   ├── reviews/
│   └── training/
│
└── logs/
    ├── security_log_public.csv
    └── test_run_results.csv
```

## 5. Model and Dataset

### Model

- Base model: `prajjwal1/bert-mini`
- Architecture: BERT-Mini
- Classification type: Binary classification
- Output classes: BENIGN and MALICIOUS
- Maximum token length: 128
- Training epochs: 4
- Learning rate: 2e-5
- Batch size: 16

The fine-tuned model is included in this repository under:

`models/sentinel-mini-injection-detector/`

### Dataset

The project uses the public Hugging Face dataset:

`deepset/prompt-injections`

The classifier performs binary prompt-threat detection. Attack-type labels such as JAILBREAK and SYSTEM_PROMPT_LEAK are assigned through a separate keyword-based heuristic layer; they are not independently learned model classes.

## 6. Model Evaluation

### Validation Performance

The following values are from the saved training history (`docs/training/trainer_state.json`).

| Epoch | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| 1 | 76.83% | 100.00% | 29.63% | 45.71% |
| 2 | 82.93% | 76.00% | 70.37% | 73.08% |
| 3 | 85.37% | 80.00% | 74.07% | 76.92% |
| 4 | 86.59% | 80.77% | 77.78% | 79.25% |

### Reported Held-Out Test Performance

The following results are reported in the Review 2 project material.

| Metric | Result |
|---|---:|
| Accuracy | 83.63% |
| Precision | 86.79% |
| Recall | 78.33% |
| F1-score | 83.19% |

These results describe the binary classifier evaluation, not the effectiveness of the complete proposed multi-layer gateway.

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/HarshithPasupuleti/SentinelLLM.git
cd SentinelLLM
```

### Step 2: Create a virtual environment

```bash
python -m venv sentinel_env
```

Activate it on macOS/Linux:

```bash
source sentinel_env/bin/activate
```

Activate it on Windows:

```powershell
sentinel_env\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

The fine-tuned model is already included. After installing dependencies, launch the application:

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit and enter a prompt for analysis.

### Optional: Retrain the classifier

To reproduce the training workflow using the public dataset:

```bash
python -m training.train_classifier
```

Retraining is not required to run the included model.

### Optional: Run prompt tests

```bash
python -m tests.test_prompts
```

The test script evaluates sample prompts and saves its results to `logs/test_run_results.csv`.

## 8. Risk and Policy Decision

The policy engine uses configurable confidence thresholds.

| Risk Level | Policy Action |
|---|---|
| LOW | ALLOW |
| MEDIUM | REVIEW |
| HIGH | BLOCK |

The thresholds are maintained in:

`config/policy_config.yaml`

This makes the policy configurable without modifying the core classification code.

## 9. Limitations

- The current classifier performs binary BENIGN/MALICIOUS detection.
- Attack-type identification is heuristic-based rather than a separately trained multi-class model.
- The model is trained using one public dataset and may not generalize to every unseen attack.
- Individual prompts are analyzed independently; multi-turn conversation context is not implemented.
- The prototype's policy decisions depend on configured thresholds and classifier confidence.
- Raw-prompt logging is enabled in the development configuration and should be disabled or appropriately redacted before real-world deployment.
- The reported evaluation metrics apply to the classifier, not to the entire proposed gateway.

## 10. Future Enhancements

The larger proposed SentinelLLM architecture includes:

- Context-aware and multi-turn conversation analysis.
- Mutation-based jailbreak detection.
- Adaptive Explainable Risk Intelligence Engine (AERI).
- Semantic similarity-based threat detection.
- Prompt sanitization.
- LLM output verification.
- Threat knowledge base.
- Adaptive feedback and policy improvement.
- Enhanced security monitoring dashboard.

These are proposed extensions and should not be interpreted as completed features of the current Module 1 implementation.

## 11. Project Documentation

Additional project materials are available in the repository:

- `docs/research/` — Base-paper analysis, literature survey, problem identification, and development timeline.
- `docs/reviews/` — Review presentation.
- `docs/reports/` — Project report.
- `docs/training/` — Saved training metrics.
- `logs/` — Sanitized security logs and test results.

## 12. Academic Context

**Project:** SentinelLLM  
**Domain:** Cybersecurity, Large Language Model Security, Prompt Injection Detection  
**Branch:** Computer Science and Engineering (IoT & Cyber Security)  
**Institution:** Chaitanya Bharathi Institute of Technology (CBIT), Hyderabad  
**Academic Year:** 2026–2027

---

*SentinelLLM is an academic cybersecurity prototype developed for studying and demonstrating prompt-threat detection and policy-based security decisions. It is not a production-ready security solution.*