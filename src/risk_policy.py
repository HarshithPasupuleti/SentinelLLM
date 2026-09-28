"""
Risk Assessment + Security Policy Decision
--------------------------------------------
Stages 3-4 of the SentinelLLM pipeline.

Takes the classifier's (label, confidence) and turns it into:
  - risk_level : LOW / MEDIUM / HIGH
  - action     : ALLOW / REVIEW / BLOCK

Everything here is a pure, deterministic function of:
  (a) the model's confidence score, and
  (b) the thresholds in config/policy_config.yaml

This is what makes the decision EXPLAINABLE: for any output you can
point to the exact confidence number and the exact threshold band
that produced it - nothing is a black box.

Policy used:
  BENIGN prediction            -> risk = LOW    (regardless of confidence,
                                    since there is no malicious signal)
  MALICIOUS, confidence < low_upper_bound       -> risk = LOW
  MALICIOUS, low_upper_bound <= conf < medium_upper_bound -> risk = MEDIUM
  MALICIOUS, confidence >= medium_upper_bound   -> risk = HIGH
"""

from dataclasses import dataclass


@dataclass
class RiskDecision:
    risk_level: str   # LOW / MEDIUM / HIGH
    action: str        # ALLOW / REVIEW / BLOCK
    explanation: str   # human-readable justification for the demo/viva


class RiskPolicy:
    def __init__(self, thresholds: dict, action_map: dict):
        self.low_upper = thresholds["low_upper_bound"]
        self.medium_upper = thresholds["medium_upper_bound"]
        self.action_map = action_map

    def decide(self, label: str, confidence: float) -> RiskDecision:
        if label == "BENIGN":
            risk = "LOW"
            explanation = (
                f"Classifier predicted BENIGN with confidence {confidence:.3f}; "
                f"no malicious signal detected."
            )
        else:
            if confidence < self.low_upper:
                risk = "LOW"
            elif confidence < self.medium_upper:
                risk = "MEDIUM"
            else:
                risk = "HIGH"
            explanation = (
                f"Classifier predicted MALICIOUS with confidence {confidence:.3f}. "
                f"Threshold bands: LOW < {self.low_upper}, "
                f"MEDIUM < {self.medium_upper}, HIGH >= {self.medium_upper}. "
                f"=> risk = {risk}."
            )

        action = self.action_map[risk]
        return RiskDecision(risk_level=risk, action=action, explanation=explanation)
