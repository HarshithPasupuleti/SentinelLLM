# SentinelLLM — Module 1: Prompt Threat Detection + Security Decision

This is ONE working module from the larger proposed "SentinelLLM" architecture,
built for Review 2. It implements the full pipeline:

```
User Prompt -> Input Normalization -> MiniBERT Threat Detection
-> Confidence/Risk Assessment -> Security Policy Decision
-> ALLOW / REVIEW / BLOCK -> Security Log
```

## 1. Setup

```bash
python -m venv sentinel_env
source sentinel_env/bin/activate      # Windows: sentinel_env\Scripts\activate
pip install -r requirements.txt
```

## 2. Train the classifier (must be run before anything else works)

```bash
python -m training.train_classifier
```

This downloads `prajjwal1/bert-mini` and the `deepset/prompt-injections`
dataset from the Hugging Face Hub, fine-tunes on the TRAIN split (with a
held-out validation split carved from it), evaluates ONCE on the untouched
TEST split, and saves the checkpoint to
`models/sentinel-mini-injection-detector/`.

**Copy the printed test-set accuracy/precision/recall/F1 into your report —
do not use any numbers not produced by this run.**

## 3. Command-line test (Step 16/17: CLI -> UI path)

```bash
python -m tests.test_prompts
```

Prints a results table for 3 categories (benign / injection-jailbreak /
ambiguous) and saves it to `logs/test_run_results.csv`.

## 4. Launch the UI

```bash
streamlit run app.py
```

Enter a prompt, click ANALYZE, and the UI shows detection result, attack
type, confidence, risk level, action, and an explainability panel.

## 5. Design walkthrough (for your PPT / viva)

| Stage | File | What it does | Why |
|---|---|---|---|
| Normalization | `src/normalization.py` | Unicode NFKC, whitespace collapse, zero-width char stripping, base64 flagging | Defeats common obfuscation tricks without deleting legitimate content |
| Classification | `src/classifier.py` | Loads fine-tuned MiniBERT, returns softmax label + confidence | Real model inference, not hardcoded rules |
| Risk assessment | `src/risk_policy.py` | Maps confidence to LOW/MEDIUM/HIGH using external thresholds | Deterministic, explainable, tunable without code changes |
| Policy decision | `src/risk_policy.py` | Maps risk to ALLOW/REVIEW/BLOCK | Simple, auditable table lookup |
| Logging | `src/logger.py` | Appends CSV row per prompt | Auditability / security trail |
| Orchestration | `src/pipeline.py` | Wires all of the above | Single entry point: `pipeline.analyze(prompt)` |

**Model:** `prajjwal1/bert-mini` — the actual "BERT-Mini" architecture from
Turc et al. 2019 (4 layers, hidden size 256, ~11M params). No pretrained
security-specific MiniBERT classifier exists publicly, so it is fine-tuned
here rather than assumed to already exist.

**Dataset:** `deepset/prompt-injections` — public, binary-labeled
(injection vs. legitimate). Because it has no attack-subtype labels, the
`attack_type` field (JAILBREAK / SYSTEM_PROMPT_LEAK / DATA_EXFILTRATION /
PROMPT_INJECTION) is produced by an explicit, keyword-based rule layer in
`classifier.py` that only runs after the model flags MALICIOUS — it is
**not** a model output, and the code says so.

**Confidence:** the softmax probability of the predicted class, directly
from the model's logits — not synthesized.

**Risk/action policy:** pure function of confidence vs. thresholds in
`config/policy_config.yaml`, so it's fully inspectable and changeable
live during your demo.

## 6. Limitations (state these honestly in Review 2)

- Binary detector only; attack-type labels are heuristic, not learned.
- Trained on one public dataset; will not generalize to every jailbreak
  style, especially novel/adversarial ones outside the dataset's
  distribution.
- MiniBERT's small size trades some accuracy for speed/interpretability —
  a larger backbone (e.g. DeBERTa) would likely score higher but is
  harder to fully explain in a viva.
- No multi-turn context — each prompt is analyzed independently (multi-turn
  analysis is explicitly listed as a LATER module, not part of this one).
- Rule-based attack-type tagging can be evaded by rephrasing; it is a
  readability aid, not a security guarantee.
- `store_raw_prompt: true` in the log is a prototype convenience, flagged
  in code and config as not production-appropriate.

## 7. Likely viva questions (with short answers)

1. **Why MiniBERT and not a larger model?**
   Small enough to fine-tune and fully explain within project constraints;
   demonstrates the pipeline architecture without needing GPU infrastructure.
2. **What exactly is "confidence"?**
   The softmax probability assigned to the predicted class by the model's
   final linear layer — a direct, unmodified model output.
3. **How is attack_type determined — is that also from the model?**
   No — the model only does binary BENIGN/MALICIOUS. Attack_type is a
   separate, transparent keyword-rule layer, because the training dataset
   has no attack-subtype labels.
4. **How were train/val/test kept separate?**
   The dataset's own `test` split is never touched until final evaluation;
   validation is carved out of `train` only, so test data never influences
   training or hyperparameter choices.
5. **What happens if someone rewrites an attack to avoid your keywords?**
   The MALICIOUS/BENIGN decision still comes from the model, not the
   keyword rules — only the *category label* could be misassigned, and
   would default to generic "PROMPT_INJECTION".
6. **Why not just use regex/keyword filtering instead of a model?**
   Keyword filters are trivially bypassed by paraphrasing; a learned
   classifier generalizes better, which is exactly why MiniBERT is used
   as the detection stage while keywords are only used for the
   non-security-critical sub-labeling.
7. **What would change for production?**
   Disable/hash raw prompt logging, add multi-turn context, add adversarial
   training data, consider a larger backbone, add the other modules listed
   as "later" (AERI fusion, mutation-based detection, etc.).
