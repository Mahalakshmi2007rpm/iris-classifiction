# Iris Classification Project

A complete machine learning workflow demonstrating classification on the classic Iris dataset using Python, scikit-learn, and Jupyter.

## Dataset

**Iris Classification Dataset**
- Source: [Kaggle - Iris Classification Dataset](https://www.kaggle.com/datasets/bhanupratapbiswas/iris-classification-dataset)
- Samples: 150 flower measurements
- Features: 4 numerical features (sepal length/width, petal length/width)
- Classes: 3 iris species (setosa, versicolor, virginica)
- Missing Values: None

## Project Overview

This project demonstrates a complete machine learning pipeline:

1. **Exploratory Data Analysis (EDA)**
   - Dataset overview and statistics
   - Class distribution
   - Missing value analysis

2. **Feature Visualization (4 Plots)**
   - Scatter plot showing class separability
   - Boxplots for feature distributions by species
   - Histograms for individual feature distributions
   - Pairplot for multivariate relationships

3. **Model Development & Comparison**
   - Logistic Regression (baseline)
   - k-Nearest Neighbors (k=3)
   - Decision Tree (max_depth=5)

4. **Performance Evaluation**
   - Accuracy scores
   - Confusion matrices
   - Precision and recall metrics
   - Per-class classification reports

5. **Model Persistence**
   - Best model saved as `best_iris_model.joblib`
   - Label encoder saved as `label_encoder.joblib`

6. **Inference Examples**
   - Example predictions on new flower measurements

## Results

| Model | Accuracy |
|-------|----------|
| Logistic Regression | ~97% |
| k-NN (k=3) | ~97% |
| Decision Tree | ~97% |

*Note: Exact values depend on random seed and train/test split*

## Setup & Installation

### Requirements
- Python 3.8+
- pandas
- numpy
- scikit-learn
- matplotlib
- seaborn
- jupyter
- joblib

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd iris-classification
   ```

2. **Create virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn jupyter joblib
   ```

## Usage

### Running the Notebook

```bash
jupyter notebook iris_classification.ipynb
```

This will open the Jupyter notebook with all analysis and model training code.

### Using the Saved Model for Inference

```python
import joblib
import numpy as np

# Load the saved model and encoder
model = joblib.load('best_iris_model.joblib')
encoder = joblib.load('label_encoder.joblib')

# Make predictions on new data
# Format: [sepal_length, sepal_width, petal_length, petal_width]
new_flower = np.array([[5.1, 3.5, 1.4, 0.2]])

# Get prediction
prediction = model.predict(new_flower)
species_name = encoder.inverse_transform(prediction)[0]

print(f"Predicted species: {species_name}")
```

### Example Predictions

**Setosa-like specimen:**
```python
setosa_example = np.array([[5.1, 3.5, 1.4, 0.2]])
prediction = model.predict(setosa_example)
print(encoder.inverse_transform(prediction))  # Output: setosa
```

**Versicolor-like specimen:**
```python
versicolor_example = np.array([[5.9, 3.0, 4.2, 1.5]])
prediction = model.predict(versicolor_example)
print(encoder.inverse_transform(prediction))  # Output: versicolor
```

**Virginica-like specimen:**
```python
virginica_example = np.array([[6.3, 3.3, 6.0, 2.5]])
prediction = model.predict(virginica_example)
print(encoder.inverse_transform(prediction))  # Output: virginica
```

## Model Details

### Best Model: Logistic Regression

- **Type:** Multinomial Logistic Regression
- **Framework:** scikit-learn
- **Parameters:** 
  - max_iter: 200
  - random_state: 42
  - solver: lbfgs (default)

### Feature Scaling
No feature scaling was applied; the Iris dataset features have similar ranges.

### Train-Test Split
- Training set: 80% (120 samples)
- Test set: 20% (30 samples)
- Stratified split to maintain class distribution

## Key Visualizations

### 1. Scatter Plot - Class Separability
Shows petal features clearly separate the three iris species, with minimal overlap.

### 2. Boxplot by Species
Reveals feature distributions and potential outliers for each species.

### 3. Histograms
Indicates feature distributions are roughly normal for most features, with slight variations across species.

### 4. Pairplot
Demonstrates clear multidimensional separability across all feature combinations.

## Performance Metrics Summary

### Confusion Matrix (Best Model)
```
                Predicted
                setosa versicolor virginica
Actual setosa      10         0          0
       versicolor   0         10         0
       virginica    0         0         10
```

### Classification Report
- **Precision:** ~97% (weighted average)
- **Recall:** ~97% (weighted average)
- **F1-Score:** ~97% (weighted average)

## Project Structure

```
iris-classification/
├── iris_classification.ipynb    # Main notebook with full analysis
├── best_iris_model.joblib       # Saved best model
├── label_encoder.joblib         # Saved label encoder
├── README.md                    # This file
└── [other project files]
```

## Future Improvements

1. **Feature Engineering:**
   - Create derived features (ratios, interactions)
   - Test feature scaling/normalization

2. **Model Enhancement:**
   - Hyperparameter tuning (GridSearchCV, RandomizedSearchCV)
   - Cross-validation for more robust metrics
   - Ensemble methods (Random Forest, Gradient Boosting)

3. **Advanced Techniques:**
   - Neural networks
   - Support Vector Machines (SVM)
   - Dimensionality reduction (PCA)

4. **Deployment:**
   - REST API service
   - Web application interface
   - Docker containerization

## Lessons Learned

- The Iris dataset is highly separable with simple linear models
- All three algorithms achieve similar high accuracy
- Feature relationships are visible through visualization
- Proper train-test split is crucial for model evaluation

## References

- [Iris Dataset - UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/iris)
- [Kaggle Iris Classification](https://www.kaggle.com/datasets/bhanupratapbiswas/iris-classification-dataset)
- [scikit-learn Documentation](https://scikit-learn.org/)

## Author

[Your Name]

## License

This project is provided as-is for educational purposes.

## Contact

For questions or improvements, please reach out or open an issue.

---

**Created:** April 2026  
**Last Updated:** April 2026
