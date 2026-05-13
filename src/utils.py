"""
Utility Functions - Helper functions for model training and evaluation
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report
from pathlib import Path


def save_confusion_matrix(y_true, y_pred, labels, title, save_path=None):
    """
    Generate and optionally save a confusion matrix visualization.
    
    Args:
        y_true (array): True labels
        y_pred (array): Predicted labels
        labels (list): Label names
        title (str): Plot title
        save_path (str): Path to save the figure (optional)
    """
    cm = confusion_matrix(y_true, y_pred)
    
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=labels, yticklabels=labels)
    plt.title(title, fontweight='bold', fontsize=12)
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Confusion matrix saved to {save_path}")
    
    plt.show()


def print_model_evaluation(y_true, y_pred, model_name, labels=None):
    """
    Print evaluation metrics for a classification model.
    
    Args:
        y_true (array): True labels
        y_pred (array): Predicted labels
        model_name (str): Name of the model
        labels (list): Label names (optional)
    """
    from sklearn.metrics import accuracy_score, precision_score, recall_score
    
    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, average='weighted', zero_division=0)
    recall = recall_score(y_true, y_pred, average='weighted', zero_division=0)
    
    print("\n" + "=" * 60)
    print(f"MODEL: {model_name}")
    print("=" * 60)
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    
    cm = confusion_matrix(y_true, y_pred)
    print("\nConfusion Matrix:")
    print(cm)
    
    if labels is not None:
        print("\nClassification Report:")
        print(classification_report(y_true, y_pred, target_names=labels))
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'confusion_matrix': cm
    }


def compare_models(results_dict):
    """
    Compare multiple models and display results in a table.
    
    Args:
        results_dict (dict): Dictionary with model names as keys and metrics as values
    
    Returns:
        pd.DataFrame: Comparison dataframe
    """
    comparison_data = []
    
    for model_name, metrics in results_dict.items():
        comparison_data.append({
            'Model': model_name,
            'Accuracy': f"{metrics['accuracy']:.4f}",
            'Precision': f"{metrics['precision']:.4f}",
            'Recall': f"{metrics['recall']:.4f}"
        })
    
    df_comparison = pd.DataFrame(comparison_data)
    
    print("\n" + "=" * 60)
    print("MODEL COMPARISON TABLE")
    print("=" * 60)
    print(df_comparison.to_string(index=False))
    
    return df_comparison


def ensure_directory(*paths):
    """
    Ensure directories exist, create if they don't.
    
    Args:
        *paths: Variable number of path arguments
    """
    for path in paths:
        Path(path).mkdir(parents=True, exist_ok=True)


def load_iris_data():
    """
    Load iris dataset from sklearn.
    
    Returns:
        tuple: (df, X, y) - dataframe, features, target
    """
    from sklearn.datasets import load_iris
    
    iris = load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df['species'] = iris.target_names[iris.target]
    
    X = df.drop('species', axis=1)
    y = df['species']
    
    return df, X, y
