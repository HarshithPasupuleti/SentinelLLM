
import numpy as np
from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    DataCollatorWithPadding,
    Trainer,
    TrainingArguments
)
from sklearn.metrics import (
    accuracy_score,
    precision_recall_fscore_support,
    confusion_matrix
)

MODEL_PATH = r"training_runs\sentinel-mini\checkpoint-116"

# Load the original test dataset
test_dataset = load_dataset("deepset/prompt-injections")["test"]

# Load the best saved checkpoint
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)

# Tokenize test samples exactly as in training
def tokenize(batch):
    return tokenizer(
        batch["text"],
        truncation=True,
        max_length=128
    )

tokenized_test = test_dataset.map(
    tokenize,
    batched=True,
    remove_columns=["text"]
)

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)

    precision, recall, f1, _ = precision_recall_fscore_support(
        labels,
        predictions,
        average="binary",
        zero_division=0
    )

    return {
        "accuracy": accuracy_score(labels, predictions),
        "precision": precision,
        "recall": recall,
        "f1": f1
    }

args = TrainingArguments(
    output_dir="evaluation_output",
    per_device_eval_batch_size=16,
    report_to="none"
)

trainer = Trainer(
    model=model,
    args=args,
    processing_class=tokenizer,
    data_collator=DataCollatorWithPadding(tokenizer),
    compute_metrics=compute_metrics
)

# Evaluate on the untouched test split
results = trainer.evaluate(tokenized_test)

print("\n===== HELD-OUT TEST RESULTS =====")
for key, value in results.items():
    if isinstance(value, (int, float)):
        print(f"{key}: {value:.4f}")

# Generate confusion matrix
predictions = trainer.predict(tokenized_test)
predicted_labels = np.argmax(predictions.predictions, axis=-1)
actual_labels = predictions.label_ids

print("\n===== CONFUSION MATRIX =====")
print(confusion_matrix(actual_labels, predicted_labels, labels=[0, 1]))

print("\nLabel mapping:")
print(test_dataset.features["label"])
