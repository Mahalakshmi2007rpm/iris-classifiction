# API Documentation

## modules

### `src.inference` - Model Inference

#### `IrisClassifier` Class

Main class for making predictions using the saved model.

**Initialization:**
```python
from src.inference import IrisClassifier

classifier = IrisClassifier()
# or with custom paths:
classifier = IrisClassifier(
    model_path="path/to/model.joblib",
    encoder_path="path/to/encoder.joblib"
)
```

**Methods:**

##### `predict(features)`
Make predictions on iris features.

**Parameters:**
- `features` (array-like): Shape (1, 4) or (n_samples, 4)
  - Format: [sepal_length, sepal_width, petal_length, petal_width]

**Returns:**
- `list`: Predicted species names

**Example:**
```python
import numpy as np
from src.inference import IrisClassifier

classifier = IrisClassifier()

# Single prediction
sample = np.array([[5.1, 3.5, 1.4, 0.2]])
prediction = classifier.predict(sample)
print(prediction)  # ['setosa']

# Batch predictions
samples = np.array([
    [5.1, 3.5, 1.4, 0.2],
    [5.9, 3.0, 4.2, 1.5],
    [6.3, 3.3, 6.0, 2.5]
])
predictions = classifier.predict(samples)
print(predictions)  # ['setosa', 'versicolor', 'virginica']
```

##### `predict_with_probability(features)`
Get predictions with probability scores.

**Parameters:**
- `features` (array-like): Shape (1, 4) or (n_samples, 4)

**Returns:**
- `list`: List of dicts containing:
  - `species` (str): Predicted species name
  - `confidence` (float): Maximum probability score
  - `probabilities` (dict): Probability for each species

**Example:**
```python
results = classifier.predict_with_probability([[5.1, 3.5, 1.4, 0.2]])
print(results[0])
# Output:
# {
#     'species': 'setosa',
#     'confidence': 0.9876,
#     'probabilities': {
#         'setosa': 0.9876,
#         'versicolor': 0.0122,
#         'virginica': 0.0002
#     }
# }
```

---

### `src.utils` - Utility Functions

#### `save_confusion_matrix()`
Generate and optionally save a confusion matrix visualization.

**Parameters:**
- `y_true` (array): True labels
- `y_pred` (array): Predicted labels
- `labels` (list): Label names
- `title` (str): Plot title
- `save_path` (str, optional): Path to save the figure

**Example:**
```python
from src.utils import save_confusion_matrix
from sklearn.metrics import confusion_matrix

y_true = [0, 1, 2, 0, 1, 2]
y_pred = [0, 1, 1, 0, 2, 2]
labels = ['setosa', 'versicolor', 'virginica']

save_confusion_matrix(y_true, y_pred, labels,
                      title='Model Confusion Matrix',
                      save_path='results/confusion_matrix.png')
```

#### `print_model_evaluation()`
Print evaluation metrics for a classification model.

**Parameters:**
- `y_true` (array): True labels
- `y_pred` (array): Predicted labels
- `model_name` (str): Name of the model
- `labels` (list, optional): Label names

**Returns:**
- `dict`: Dictionary with metrics keys and values

**Example:**
```python
from src.utils import print_model_evaluation

metrics = print_model_evaluation(y_test, y_pred, 'Logistic Regression',
                                 labels=['setosa', 'versicolor', 'virginica'])
print(metrics['accuracy'])  # 0.9667
```

#### `compare_models()`
Compare multiple models and display results in a table.

**Parameters:**
- `results_dict` (dict): Dictionary with model names and metrics

**Returns:**
- `pd.DataFrame`: Comparison dataframe

**Example:**
```python
from src.utils import compare_models

results = {
    'Logistic Regression': {
        'accuracy': 0.9667,
        'precision': 0.9667,
        'recall': 0.9667
    },
    'k-NN': {
        'accuracy': 0.9667,
        'precision': 0.9667,
        'recall': 0.9667
    },
    'Decision Tree': {
        'accuracy': 0.9333,
        'precision': 0.9333,
        'recall': 0.9333
    }
}

comparison_df = compare_models(results)
```

#### `load_iris_data()`
Load iris dataset from sklearn.

**Returns:**
- `tuple`: (df, X, y)
  - `df`: Complete DataFrame with features and species
  - `X`: Features (4 columns)
  - `y`: Target species names

**Example:**
```python
from src.utils import load_iris_data

df, X, y = load_iris_data()
print(df.shape)      # (150, 5)
print(X.shape)       # (150, 4)
print(y.unique())    # ['setosa' 'versicolor' 'virginica']
```

---

### `src.config` - Configuration

Centralized configuration module with project constants.

**Important Constants:**

```python
from src.config import (
    PROJECT_ROOT,           # Project root directory path
    MODELS_DIR,             # models/ directory
    MODEL_FILE,             # Path to saved model
    ENCODER_FILE,           # Path to saved encoder
    IRIS_FEATURES,          # List of feature names
    IRIS_SPECIES,           # List of species names
    RANDOM_STATE,           # Random seed (42)
    TEST_SIZE,              # Test split size (0.2)
)
```

**Example:**
```python
from src.config import MODEL_FILE, IRIS_FEATURES
import joblib

model = joblib.load(MODEL_FILE)
print(f"Features: {IRIS_FEATURES}")
```

---

## Common Usage Patterns

### Pattern 1: Basic Inference
```python
import numpy as np
from src.inference import IrisClassifier

classifier = IrisClassifier()
sample = np.array([[5.1, 3.5, 1.4, 0.2]])
species = classifier.predict(sample)[0]
print(f"This is a {species}")
```

### Pattern 2: Batch Processing
```python
import numpy as np
from src.inference import IrisClassifier

classifier = IrisClassifier()
samples = np.array([...])  # n_samples x 4

predictions = classifier.predict(samples)
for i, species in enumerate(predictions):
    print(f"Sample {i+1}: {species}")
```

### Pattern 3: Confidence Assessment
```python
from src.inference import IrisClassifier

classifier = IrisClassifier()
results = classifier.predict_with_probability([[5.1, 3.5, 1.4, 0.2]])

for result in results:
    print(f"Species: {result['species']}")
    print(f"Confidence: {result['confidence']:.2%}")
    
    if result['confidence'] < 0.70:
        print("WARNING: Low confidence prediction!")
```

### Pattern 4: Model Evaluation
```python
from src.utils import print_model_evaluation, compare_models

# Single model
metrics = print_model_evaluation(y_test, y_pred, 'My Model')

# Compare models
comparison_df = compare_models({
    'Model A': metrics_a,
    'Model B': metrics_b,
    'Model C': metrics_c
})
```

---

## Error Handling

### Common Errors

**FileNotFoundError: Model not found**
```python
# Solution: Ensure model files exist in models/ directory
# Run the notebook to generate: best_iris_model.joblib and label_encoder.joblib
```

**ValueError: Invalid shape**
```python
# Ensure features have exactly 4 values in correct order:
# [sepal_length, sepal_width, petal_length, petal_width]
```

---

## Requirements

- pandas >= 1.3.0
- numpy >= 1.21.0
- scikit-learn >= 1.0.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- joblib >= 1.0.0

See `requirements.txt` for complete dependency list.
