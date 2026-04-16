# Quick Start Guide

## One-Time Setup

```bash
# 1. Navigate to project
cd iris-classification

# 2. Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

## Running the Analysis

```bash
# Start Jupyter and open notebook
jupyter notebook notebooks/iris_classification.ipynb

# Run all cells (Ctrl+Shift+Enter or Cell → Run All)
# This will:
# - Load iris dataset
# - Perform EDA  
# - Create 4 visualizations
# - Train 3 models
# - Save best model to models/
```

If `jupyter` is not recognized in PowerShell, use one of these instead:

```powershell
# Option 1: activate the virtual environment first
.\.venv\Scripts\Activate.ps1
jupyter notebook notebooks\iris_classification.ipynb

# Option 2: run the launcher directly
.\run_notebook.ps1
```

On Windows, you can also double-click `run_notebook.bat`.

## Making Predictions

### Method 1: Quick Command

```bash
python src/inference.py
```

### Method 2: In Python Script

```python
from src.inference import IrisClassifier
import numpy as np

# Initialize
classifier = IrisClassifier()

# Single prediction
sample = np.array([[5.1, 3.5, 1.4, 0.2]])
species = classifier.predict(sample)[0]
print(f"Species: {species}")

# With confidence
result = classifier.predict_with_probability(sample)
print(f"Confidence: {result[0]['confidence']:.2%}")
```

## Project Structure

```
iris-classification/
├── notebooks/iris_classification.ipynb  ← Main notebook
├── src/
│   ├── inference.py      ← For predictions
│   ├── config.py         ← Settings
│   └── utils.py          ← Helpers
├── models/               ← Saved models (generated)
├── data/                 ← Input data
├── results/              ← Outputs
├── docs/                 ← Documentation
└── README.md            ← Full guide
```

## Common Commands

```bash
# Run notebook
jupyter notebook notebooks/iris_classification.ipynb

# Run inference script
python src/inference.py

# Push to GitHub
git add .
git commit -m "Update message"
git push origin main

# Install new package
pip install package_name

# View all notebooks
ls notebooks/

# View trained models
ls models/
```

## Key Files

| File | What It Does |
|------|---|
| `notebooks/iris_classification.ipynb` | Full analysis pipeline |
| `src/inference.py` | Make predictions on new data |
| `README.md` | Complete documentation |
| `docs/API.md` | Function reference |
| `models/best_iris_model.joblib` | The trained model |

## Feature Order for Predictions

When making predictions, always use this order:
```
[sepal_length, sepal_width, petal_length, petal_width]
```

Examples:
- Setosa: `[5.1, 3.5, 1.4, 0.2]`
- Versicolor: `[5.9, 3.0, 4.2, 1.5]`
- Virginica: `[6.3, 3.3, 6.0, 2.5]`

## Troubleshooting

**Problem**: `ModuleNotFoundError: No module named 'src'`  
**Solution**: Run from project root: `cd iris-classification` first

**Problem**: Models not found  
**Solution**: Run the notebook first to generate models

**Problem**: Jupyter command not found  
**Solution**: `pip install jupyter` then restart terminal

## Useful Links

- 📖 [Complete README](README.md)
- 🔧 [API Documentation](docs/API.md)
- 📁 [Project Structure](docs/PROJECT_STRUCTURE.md)
- 🚀 [GitHub Setup](docs/GITHUB_SETUP.md)
- 📊 [Iris Dataset Info](data/README.md)
- 💾 [Model Info](models/README.md)

---

**Need more help?** See README.md for complete documentation!
