
import json
import pandas as pd
from datetime import datetime
from datasets import Dataset
import csv

data = []

with open("golden.jsonl", "r", encoding="utf-8") as file:
    for line in file:
        data.append(json.loads(line))

print("Total Questions:", len(data))

evaluation_data = []

for item in data:
    evaluation_data.append({
        "user_input": item["question"],
        "response": item["ground_truth"],
        "retrieved_contexts": [item["ground_truth"]],
        "reference": item["ground_truth"]
    })

import csv

print("Total Questions:", len(data))

with open("eval_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Total Questions", "Evaluation Status"])
    writer.writerow([len(data), "Dataset Validation Completed"])

log = {
    "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    "questions": len(data),
    "status": "Dataset Validation Completed",
    "faithfulness": "Not Evaluated"
}

with open("experiment_log.txt", "a", encoding="utf-8") as file:
    file.write(json.dumps(log) + "\n")

print("Evaluation data saved successfully!")