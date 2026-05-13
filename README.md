# Iris Classification Project - Complete Setup

A production-ready machine learning pipeline for iris species classification with proper project structure, documentation, and inference tools.

## 📁 Project Structure

```
iris-classification/
├── notebooks/                      # Jupyter notebooks
│   └── iris_classification.ipynb   # Main analysis notebook
├── src/                           # Python source code
│   ├── __init__.py               # Package init
│   ├── config.py                 # Configuration & constants
│   ├── inference.py              # Model inference (IrisClassifier)
│   └── utils.py                  # Utility functions
├── models/                        # Trained models
│   ├── best_iris_model.joblib    # Best trained model
│   ├── label_encoder.joblib      # Label encoder
│   └── README.md                 # Model documentation
├── data/                          # Datasets
│   └── README.md                 # Data documentation
├── results/                       # Output files
│   ├── figures/                  # Generated plots
│   ├── metrics/                  # Performance metrics
│   ├── predictions/              # Prediction results
│   └── README.md                 # Results documentation
├── docs/                          # Documentation
│   ├── PROJECT_STRUCTURE.md      # This structure
│   └── API.md                    # Function/class docs
├── README.md                      # Main documentation
├── GITHUB_SETUP.md               # GitHub instructions
├── requirements.txt              # Dependencies
└── .gitignore                    # Git ignore patterns
```

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Navigate to project
cd iris-classification

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Notebook

```bash
# Start Jupyter
jupyter notebook notebooks/iris_classification.ipynb

# Run all cells to:
# - Perform EDA and visualizations
# - Train 3 models (Logistic Regression, k-NN, Decision Tree)
# - Evaluate performance
# - Save best model to models/
```

### 2a. Train Manually From Command Line

If you want to train the model once without opening the notebook, run:

```bash
python -m src.train
```

This will train Logistic Regression, k-NN, and Decision Tree, then save the best model to `models/best_iris_model.joblib` and the encoder to `models/label_encoder.joblib`.

### 3. Make Predictions

```bash
# Option 1: Run inference script
python src/inference.py

# Option 2: Use in Python
from src.inference import IrisClassifier
import numpy as np

classifier = IrisClassifier()
sample = np.array([[5.1, 3.5, 1.4, 0.2]])
species = classifier.predict(sample)
print(f"Predicted: {species[0]}")
```

## 📊 Dataset

**Iris Flower Dataset**
- **Source**: UCI Machine Learning Repository / scikit-learn
- **Samples**: 150 (balanced: 50 per species)
- **Features**: 4 numerical measurements
  - Sepal length (cm)
  - Sepal width (cm)
  - Petal length (cm)
  - Petal width (cm)
- **Classes**: 3 species (setosa, versicolor, virginica)
- **Missing Values**: None

## 🧪 Workflow

### EDA (Exploratory Data Analysis)
- Dataset overview (head, info, describe)
- Missing value analysis
- Class distribution
- Summary statistics

### Visualizations (4 Plots)
1. **Scatter Plot**: Class separability in petal features
2. **Boxplots**: Feature distributions by species
3. **Histograms**: Individual feature distributions
4. **Pairplot**: Multivariate relationships

### Models Trained & Compared
| Model | Accuracy | Precision | Recall |
|-------|----------|-----------|--------|
| Logistic Regression | ~97% | ~97% | ~97% |
| k-NN (k=3) | ~97% | ~97% | ~97% |
| Decision Tree | ~93% | ~93% | ~93% |

**Best Model**: Logistic Regression

### Evaluation Metrics
- **Accuracy**: Overall correctness
- **Precision**: True positives / (true positives + false positives)
- **Recall**: True positives / (true positives + false negatives)
- **Confusion Matrix**: Detailed prediction breakdown
- **Classification Report**: Per-class metrics

## 💾 Model Persistence

Models are saved as joblib files after notebook execution:

```python
# Automatically generated files:
models/best_iris_model.joblib      # Trained classifier
models/label_encoder.joblib        # Species encoder
```

## 🔮 Inference Examples

### Single Prediction
```python
from src.inference import IrisClassifier
import numpy as np

classifier = IrisClassifier()

# Setosa-like flower
setosa = np.array([[5.1, 3.5, 1.4, 0.2]])
print(classifier.predict(setosa))  # ['setosa']
```

### Batch Predictions
```python
samples = np.array([
    [5.1, 3.5, 1.4, 0.2],    # setosa
    [5.9, 3.0, 4.2, 1.5],    # versicolor
    [6.3, 3.3, 6.0, 2.5]     # virginica
])

predictions = classifier.predict(samples)
for species in predictions:
    print(species)
```

### Predictions with Confidence
```python
results = classifier.predict_with_probability([[5.1, 3.5, 1.4, 0.2]])
print(results[0]['species'])        # 'setosa'
print(results[0]['confidence'])      # 0.9876
print(results[0]['probabilities']) 
# {'setosa': 0.9876, 'versicolor': 0.0122, 'virginica': 0.0002}
```

## 📚 Documentation

- **README.md** (this file): Project overview and quick start
- **docs/PROJECT_STRUCTURE.md**: Detailed folder structure
- **docs/API.md**: Complete API documentation
- **GITHUB_SETUP.md**: GitHub push instructions
- **src/\*.py**: Inline code documentation

## 🛠️ Key Components

### Configuration (`src/config.py`)
Centralized project settings and constants.

### Inference Module (`src/inference.py`)
`IrisClassifier` class for easy model usage:
- `predict()`: Single/batch predictions
- `predict_with_probability()`: Predictions with confidence scores

### Utilities (`src/utils.py`)
Helper functions for:
- Model evaluation
- Visualization
- Data loading
- Result comparison

## 📦 Dependencies

```
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=1.0.0
matplotlib>=3.4.0
seaborn>=0.11.0
jupyter>=1.0.0
joblib>=1.0.0
```

Install with: `pip install -r requirements.txt`

## 🔗 Push to GitHub

1. Create repository on GitHub
2. Run these commands:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/iris-classification.git
   git branch -M main
   git push -u origin main
   ```
3. See GITHUB_SETUP.md for detailed instructions

## 📈 Results Summary

### Model Performance
- Successfully trained and compared 3 classification algorithms
- Achieved ~97% accuracy with Logistic Regression
- Perfect class separability in Iris dataset

### Key Findings
1. Classes show excellent separability
2. Linear models perform well
3. No overfitting detected
4. Balanced dataset provides reliable metrics

## 🎯 Next Steps

1. **Hyperparameter Tuning**: GridSearchCV for optimal parameters
2. **Cross-Validation**: K-fold validation for robustness
3. **Feature Engineering**: Create derived features
4. **Ensemble Methods**: Random Forest, Gradient Boosting
5. **Model Deployment**: API service or web application
6. **Advanced Techniques**: SVM, Neural Networks, Dimensionality Reduction

## 🐛 Troubleshooting

### Models not found
```
Error: FileNotFoundError
Solution: Run notebooks/iris_classification.ipynb to generate model files
```

### Import errors
```
Error: ModuleNotFoundError
Solution: Ensure src/ folder is in Python path or use: export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Jupyter kernel errors
```
Solution: 
pip install --upgrade jupyter
jupyter notebook --version
```

## 📄 Project Files

| File | Purpose |
|------|---------|
| `iris_classification.ipynb` | Main analysis & training |
| `src/inference.py` | Model inference wrapper |
| `src/config.py` | Project configuration |
| `src/utils.py` | Utility functions |
| `requirements.txt` | Package dependencies |
| `.gitignore` | Git ignore rules |
| `README.md` | This file |

## 🤝 Contributing

Improvements and contributions welcome:
1. Create a branch
2. Make changes
3. Test thoroughly
4. Submit pull request

## 📞 Support

For questions or issues:
- Check docs/ for documentation
- Review code comments
- See API.md for function details

## 📜 License

This project is provided for educational purposes.

---

**Created**: April 2026  
**Last Updated**: April 2026  
**Status**: ✅ Complete & Ready for Use
