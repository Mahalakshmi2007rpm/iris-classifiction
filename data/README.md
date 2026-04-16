# Data Directory

This directory should contain input datasets for the Iris classification project.

## Dataset Information

### Official Iris Dataset
- **Source**: [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/iris)
- **Alternative Source**: [Kaggle Iris Dataset](https://www.kaggle.com/datasets/bhanupratapbiswas/iris-classification-dataset)
- **Samples**: 150 iris flower measurements
- **Features**: 4 numerical features
- **Classes**: 3 iris species

### Features
1. **Sepal Length** (cm) - Length of the sepals
2. **Sepal Width** (cm) - Width of the sepals
3. **Petal Length** (cm) - Length of the petals
4. **Petal Width** (cm) - Width of the petals

### Target Variable
- **Species**: setosa, versicolor, or virginica

## Data Files

Place your CSV files here:
- `iris.csv` - Raw iris dataset
- `iris_processed.csv` - Processed data (if applicable)

## Data Loading

The notebook automatically loads the iris dataset from scikit-learn, so no separate CSV file is required.

However, if you want to use a CSV file:

```python
import pandas as pd

df = pd.read_csv('data/iris.csv')
```

## Data Statistics

- Total samples: 150
- Missing values: None
- Class distribution: 50 samples per species (balanced)
- Feature ranges: All features scale from 0 to 8 cm (approximately)

## Notes

- The dataset is used directly from sklearn's built-in datasets
- No data preprocessing/cleaning is needed (already clean dataset)
- Stratified train-test split maintains class distribution
