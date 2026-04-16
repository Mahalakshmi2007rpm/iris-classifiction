"""
Configuration Module - Project settings and constants
"""

from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
RESULTS_DIR = PROJECT_ROOT / "results"
DOCS_DIR = PROJECT_ROOT / "docs"

# Model paths
MODEL_FILE = MODELS_DIR / "best_iris_model.joblib"
ENCODER_FILE = MODELS_DIR / "label_encoder.joblib"

# Dataset info
IRIS_FEATURES = ['sepal length (cm)', 'sepal width (cm)', 
                  'petal length (cm)', 'petal width (cm)']
IRIS_SPECIES = ['setosa', 'versicolor', 'virginica']

# Model parameters
RANDOM_STATE = 42
TEST_SIZE = 0.2
TRAIN_SIZE = 0.8

# Visualization settings
PLOT_STYLE = "whitegrid"
FIGURE_SIZE = (10, 6)

# Model settings
LOGISTIC_REGRESSION_PARAMS = {
    'max_iter': 200,
    'random_state': RANDOM_STATE,
}

KNN_PARAMS = {
    'n_neighbors': 3,
}

DECISION_TREE_PARAMS = {
    'max_depth': 5,
    'random_state': RANDOM_STATE,
}
