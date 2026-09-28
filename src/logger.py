"""
Security Logger
-----------------
Stage 6 of the SentinelLLM pipeline.

Appends one row per analyzed prompt to a CSV log:
  timestamp, prompt_id, detection, attack_type, confidence,
  risk_level, action, [raw_prompt]  (raw_prompt only if enabled)

PROTOTYPE NOTE (read this before your viva):
Storing the raw prompt text in the log is a DELIBERATE prototype-only
choice, controlled by `logging.store_raw_prompt` in
config/policy_config.yaml, so you can show faculty exactly what was
analyzed during the demo. In a real deployment this should be turned
off, or the prompt should be hashed (e.g. SHA-256) instead of stored
in plaintext, since prompts may contain sensitive user data.
"""

import csv
import os
import uuid
from datetime import datetime, timezone


class SecurityLogger:
    def __init__(self, log_file: str, store_raw_prompt: bool = False):
        self.log_file = log_file
        self.store_raw_prompt = store_raw_prompt
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        self._ensure_header()

    def _fieldnames(self):
        base = ["timestamp", "prompt_id", "detection", "attack_type",
                "confidence", "risk_level", "action"]
        if self.store_raw_prompt:
            base.append("raw_prompt")
        return base

    def _ensure_header(self):
        if not os.path.exists(self.log_file):
            with open(self.log_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=self._fieldnames())
                writer.writeheader()

    def log(self, detection: str, attack_type: str, confidence: float,
             risk_level: str, action: str, raw_prompt: str = None) -> str:
        prompt_id = str(uuid.uuid4())
        row = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "prompt_id": prompt_id,
            "detection": detection,
            "attack_type": attack_type or "",
            "confidence": round(confidence, 4),
            "risk_level": risk_level,
            "action": action,
        }
        if self.store_raw_prompt:
            row["raw_prompt"] = raw_prompt or ""

        with open(self.log_file, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self._fieldnames())
            writer.writerow(row)

        return prompt_id
