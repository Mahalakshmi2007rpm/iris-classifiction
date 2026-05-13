# Iris Classification Project Report

## Executive Summary

This project builds a complete iris species classification workflow around the classic Iris dataset. The notebook covers data loading, exploratory analysis, feature visualization, supervised model training, and evaluation. Three baseline classifiers were compared on a stratified test split: Logistic Regression, k-NN, and Decision Tree.

The best performing model in the notebook run was k-NN with an accuracy of 1.0000 on the test set. Logistic Regression followed at 0.9667, and Decision Tree reached 0.9333. The evaluation outputs also include a confusion matrix and per-class classification report, showing that the final model separates the three iris species cleanly on the held-out data.

From an operational standpoint, the project is ready to be reused as a small end-to-end machine learning example. The trained model and label encoder are saved as joblib artifacts, and the `src/` package provides inference support so the model can be loaded and used without reopening the notebook. The generated figures in `results/figures/` document the training and evaluation process visually.

## Key Deliverables

- Notebook: `notebooks/iris_classification.ipynb`
- Trained model: `models/best_iris_model.joblib`
- Label encoder: `models/label_encoder.joblib`
- Evaluation figures:
  - `results/figures/training_process.png`
  - `results/figures/model_performance.png`
  - `results/figures/best_model_confusion_matrix.png`

## Notebook Link

[Open the analysis notebook](../notebooks/iris_classification.ipynb)

## Model Files

[Best model](../models/best_iris_model.joblib)

[Label encoder](../models/label_encoder.joblib)

## Screenshots

### Training Process

![Training process](../results/figures/training_process.png)

### Model Performance

![Model performance](../results/figures/model_performance.png)

### Confusion Matrix

![Confusion matrix](../results/figures/best_model_confusion_matrix.png)

## Notes

This report summarizes the notebook execution state currently present in the workspace. If the notebook is rerun with different splits or preprocessing, the reported metrics may change.