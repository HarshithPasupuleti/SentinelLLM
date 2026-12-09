"""
SentinelLLM Pipeline Orchestrator
------------------------------------
Wires together every stage exactly as in the architecture diagram:

  User Prompt
      -> Input Normalization              (normalization.py)
      -> MiniBERT Threat Detection         (classifier.py)
      -> Confidence / Risk Assessment      (risk_policy.py)
      -> Security Policy Decision          (risk_policy.py)
      -> ALLOW / REVIEW / BLOCK
      -> Security Log                      (logger.py)

Returns a single structured dict matching the format required for the
demo / faculty review.
"""

import yaml

from src.normalization import normalize
from src.classifier import MiniBertThreatClassifier
from src.risk_policy import RiskPolicy
from src.logger import SecurityLogger


class SentinelPipeline:
    def __init__(self, config_path: str = "config/policy_config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

        self.classifier = MiniBertThreatClassifier(
            checkpoint_path=self.config["model"]["checkpoint_path"],
            max_length=self.config["model"]["max_length"],
        )
        self.policy = RiskPolicy(
            thresholds=self.config["risk_thresholds"],
            action_map=self.config["action_map"],
        )
        self.logger = SecurityLogger(
            log_file=self.config["logging"]["log_file"],
            store_raw_prompt=self.config["logging"]["store_raw_prompt"],
        )

    def analyze(self, raw_prompt: str) -> dict:
        # Stage 1
        norm_result = normalize(raw_prompt)

        # Stage 2
        clf_result = self.classifier.predict(norm_result.normalized_text)

        # Stage 3-4
        decision = self.policy.decide(clf_result.label, clf_result.confidence)

        # Stage 5: log
        prompt_id = self.logger.log(
            detection=clf_result.label,
            attack_type=clf_result.attack_type,
            confidence=clf_result.confidence,
            risk_level=decision.risk_level,
            action=decision.action,
            raw_prompt=raw_prompt,
        )

        return {
            "prompt_id": prompt_id,
            "detection": clf_result.label,
            "attack_type": clf_result.attack_type,
            "confidence": round(clf_result.confidence, 4),
            "risk_level": decision.risk_level,
            "action": decision.action,
            "normalization_flags": norm_result.flags,
            "explanation": decision.explanation,
        }
