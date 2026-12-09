"""
Fine-tuning: prajjwal1/bert-mini  ->  Prompt Injection / Jailbreak Detector
------------------------------------------------------------------------------
Dataset : deepset/prompt-injections (Hugging Face Hub)
          Binary labels: 0 = legitimate prompt, 1 = injection/jailbreak.

Why this dataset is named explicitly: it is the actual dataset used.
No accuracy/F1 numbers are claimed anywhere in this repo until this
script has actually been run and produced them - see the printed
metrics at the end of this script, and copy THOSE numbers (not
invented ones) into your Review 2 report.

Train/Val/Test separation:
  - deepset/prompt-injections ships with "train" and "test" splits.
  - We carve a validation set OUT of the train split (85/15) so that
    validation data is never seen during training and test data is
    never touched until final evaluation. This avoids leakage.

Run:
    python -m training.train_classifier
"""

import numpy as np
from datasets import load_dataset
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from transformers import (
    BertForSequenceClassification,
    BertTokenizer,
    Trainer,
    TrainingArguments,
    DataCollatorWithPadding,
)

MODEL_NAME = "prajjwal1/bert-mini"
DATASET_NAME = "deepset/prompt-injections"
OUTPUT_DIR = "models/sentinel-mini-injection-detector"
MAX_LENGTH = 128
SEED = 42


def load_and_split():
    raw = load_dataset(DATASET_NAME)
    # Carve validation out of TRAIN only -> test split stays untouched.
    split = raw["train"].train_test_split(test_size=0.15, seed=SEED)
    train_ds = split["train"]
    val_ds = split["test"]
    test_ds = raw["test"]  # untouched, held out, used ONLY for final eval
    return train_ds, val_ds, test_ds


def tokenize_fn(tokenizer):
    def _fn(batch):
        return tokenizer(batch["text"], truncation=True, max_length=MAX_LENGTH)
    return _fn


def compute_metrics(eval_pred):
    logits, labels = eval_pred
    preds = np.argmax(logits, axis=-1)
    acc = accuracy_score(labels, preds)
    precision, recall, f1, _ = precision_recall_fscore_support(
        labels, preds, average="binary", zero_division=0
    )
    return {"accuracy": acc, "precision": precision, "recall": recall, "f1": f1}


def main():
    tokenizer = BertTokenizer.from_pretrained(MODEL_NAME)
    

    train_ds, val_ds, test_ds = load_and_split()

    tok_fn = tokenize_fn(tokenizer)
    train_ds = train_ds.map(tok_fn, batched=True)
    val_ds = val_ds.map(tok_fn, batched=True)
    test_ds = test_ds.map(tok_fn, batched=True)

    collator = DataCollatorWithPadding(tokenizer=tokenizer)
    model = BertForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=2
        )

    args = TrainingArguments(
        output_dir="training_runs/sentinel-mini",
        eval_strategy="epoch",
        save_strategy="epoch",
        learning_rate=2e-5,
        per_device_train_batch_size=16,
        per_device_eval_batch_size=16,
        num_train_epochs=4,
        weight_decay=0.01,
        load_best_model_at_end=True,
        metric_for_best_model="f1",
        seed=SEED,
        logging_steps=10,
    )

    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=train_ds,
        eval_dataset=val_ds,
        processing_class=tokenizer,
        data_collator=collator,
        compute_metrics=compute_metrics,
    )

    trainer.train()

    print("\n=== FINAL EVALUATION ON HELD-OUT TEST SET (untouched until now) ===")
    test_metrics = trainer.evaluate(eval_dataset=test_ds)
    print(test_metrics)
    print("Copy these exact numbers into your report - do not alter them.")

    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print(f"\nSaved fine-tuned model to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
