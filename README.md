Enterprise Knowledge Assistant – RAG Evaluation

1. Project Overview

This project focuses on evaluating and improving a Retrieval-Augmented Generation (RAG) system using a 20-question golden dataset.

2. Architecture

The evaluation workflow includes:

- Golden question dataset
- RAG evaluation process
- Evaluation results
- Experiment log

3. Project Files

- "golden.jsonl" – Contains the 20 evaluation questions.
- "run_eval.py" – Runs dataset validation and saves evaluation information.
- "eval_results.csv" – Stores evaluation status.
- "experiment_log.txt" – Records experiment details.

4. Setup Instructions

1. Clone the repository.
2. Open the project folder in VS Code.
3. Create and activate a Python virtual environment.
4. Install the required dependencies.
5. Run the evaluation script:

python run_eval.py

5. Evaluation Results

Metric| Result
Golden Dataset Questions| 20
Dataset Validation| Completed
RAGAS Evaluation| Not Evaluated
Faithfulness Score| Not Available

Note: RAGAS evaluation has not been executed. Therefore, the faithfulness target of above 0.85 has not yet been verified.

6. Limitations

- Actual RAGAS metrics are not available.
- Faithfulness score has not been calculated.
- Before/after metric comparison is pending.
- Retrieval improvements have not been evaluated.

7. Conclusion

The 20-question dataset validation and experiment logging setup have been completed. Full RAGAS evaluation and performance improvement are pending.