# Project Structure

```
iris-classification/
│
├── notebooks/                      # Jupyter notebooks
│   └── iris_classification.ipynb   # Main analysis notebook
│
├── models/                         # Saved trained models
│   ├── best_iris_model.joblib     # Trained classifier
│   └── label_encoder.joblib       # Label encoder
│
├── data/                          # Data files
│   └── README.md                  # Data documentation
│
├── src/                           # Source code
│   ├── __init__.py               # Package initialization
│   ├── config.py                 # Configuration and constants
│   ├── inference.py              # Model inference module
│   └── utils.py                  # Utility functions
│
├── results/                       # Output files
│   ├── figures/                  # Generated plots
│   ├── metrics/                  # Performance metrics
│   └── predictions/              # Prediction results
│
├── docs/                         # Documentation
│   ├── PROJECT_STRUCTURE.md     # This file
│   └── API.md                   # API documentation
│
├── README.md                     # Main project documentation
├── GITHUB_SETUP.md              # GitHub push instructions
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
└── .git/                        # Git repository
```

## Directory Descriptions

### `notebooks/`
Contains Jupyter notebooks for analysis and experimentation.
- **iris_classification.ipynb**: Complete ML pipeline with EDA, visualizations, model training, and evaluation.

### `models/`
Stores trained model files and serialized objects.
- **best_iris_model.joblib**: The trained classifier model.
- **label_encoder.joblib**: Label encoder for converting species names to/from numeric labels.

### `data/`
Contains input datasets and data-related files.
- Place CSV files here
- Add README.md with data source information

### `src/`
Python source code for the project.
- **config.py**: Centralized configuration (paths, parameters, constants)
- **inference.py**: `IrisClassifier` class for making predictions
- **utils.py**: Helper functions (metrics, visualization, data loading)

### `results/`
Output files generated during analysis.
- **figures/**: Generated plots and visualizations
- **metrics/**: Performance metrics and evaluation reports
- **predictions/**: Prediction results and logs

### `docs/`
Project documentation.
- **PROJECT_STRUCTURE.md**: This file
- **API.md**: Function and class documentation

## Key Files

### `README.md`
Master documentation file with:
- Project overview
- Setup instructions
- Usage examples
- Results summary

### `requirements.txt`
Python package dependencies for installation.

### `.gitignore`
Git ignore patterns to exclude unnecessary files.

## Usage Workflow

### 1. Data Input
Place datasets in `data/` directory.

### 2. Analysis
Run notebooks in `notebooks/` for exploration and training.

### 3. Model Training
Notebooks save trained models to `models/`.

### 4. Inference
Use `src/inference.py` for predictions on new data.

### 5. Results
Analyses and visualizations saved to `results/`.

## Important Notes

- Keep models in `models/` directory - .gitignore already configured
- Add data to `data/` with appropriate README
- All Python code should be in `src/` for reusability
- Document functions with docstrings
- Keep notebooks clean and updated

## Installation & Running

```bash
# Setup
pip install -r requirements.txt

# Run notebook
jupyter notebook notebooks/iris_classification.ipynb

# Make predictions
python src/inference.py

# Import in other scripts
from src.inference import IrisClassifier
from src.config import MODEL_FILE, ENCODER_FILE
```
