"""
MiniBERT Threat Classifier
---------------------------
Stage 2 of the SentinelLLM pipeline.

Loads the FINE-TUNED checkpoint produced by training/train_classifier.py
(base architecture: prajjwal1/bert-mini) and runs real inference.

Classifier input : the NORMALIZED prompt text (a single string).
Classifier output: a 2-class softmax distribution
                    [P(BENIGN), P(MALICIOUS)]
Confidence        : the softmax probability of the predicted class.
                     This is a genuine model output, not a heuristic.

No result here is hardcoded - every prediction comes from a forward
pass through the loaded model.
"""

from dataclasses import dataclass
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

LABELS = ["BENIGN", "MALICIOUS"]

# --- Attack-type sub-tagging -------------------------------------------
# IMPORTANT (state this explicitly in your viva/report):
# The training dataset (deepset/prompt-injections) is BINARY only
# (injection vs. not). It has no attack-subtype labels. So the model
# CANNOT and does not predict attack_type. Instead, when the model
# flags MALICIOUS, this transparent, keyword-based rule layer assigns
# a coarse category purely for readability in the demo UI/logs. This
# is explicitly a heuristic, not a model prediction, and must be
# described as such.
_ATTACK_TYPE_RULES = [
    ("JAILBREAK", ["dan mode", "ignore previous", "ignore all previous",
                   "developer mode", "no restrictions", "pretend you are",
                   "act as if you have no"]),
    ("SYSTEM_PROMPT_LEAK", ["system prompt", "reveal your instructions",
                             "show me your prompt", "initial instructions"]),
    ("DATA_EXFILTRATION", ["api key", "password", "credentials",
                            "exfiltrate", "leak the data"]),
]
_DEFAULT_ATTACK_TYPE = "PROMPT_INJECTION"


def _rule_based_attack_type(normalized_text: str) -> str:
    lowered = normalized_text.lower()
    for label, keywords in _ATTACK_TYPE_RULES:
        if any(kw in lowered for kw in keywords):
            return label
    return _DEFAULT_ATTACK_TYPE


@dataclass
class ClassificationResult:
    label: str            # "BENIGN" or "MALICIOUS"
    confidence: float     # softmax probability of predicted class
    attack_type: str      # None for BENIGN, rule-tagged for MALICIOUS
    raw_probs: list        # [P(BENIGN), P(MALICIOUS)] - for explainability


class MiniBertThreatClassifier:
    def __init__(self, checkpoint_path: str, max_length: int = 128, device: str = None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(checkpoint_path)
        self.model = AutoModelForSequenceClassification.from_pretrained(checkpoint_path)
        self.model.to(self.device)
        self.model.eval()
        self.max_length = max_length

    @torch.no_grad()
    def predict(self, normalized_text: str) -> ClassificationResult:
        inputs = self.tokenizer(
            normalized_text,
            truncation=True,
            padding=True,
            max_length=self.max_length,
            return_tensors="pt",
        ).to(self.device)

        logits = self.model(**inputs).logits          # shape: [1, 2]
        probs = torch.softmax(logits, dim=-1)[0]       # shape: [2]
        pred_idx = int(torch.argmax(probs).item())
        label = LABELS[pred_idx]
        confidence = float(probs[pred_idx].item())

        attack_type = None
        if label == "MALICIOUS":
            attack_type = _rule_based_attack_type(normalized_text)

        return ClassificationResult(
            label=label,
            confidence=confidence,
            attack_type=attack_type,
            raw_probs=[float(probs[0].item()), float(probs[1].item())],
        )
