"""
Inference Module - Make predictions on new Iris samples
"""

import joblib
import numpy as np
import os
from pathlib import Path


class IrisClassifier:
    """
    Load and use the trained Iris classification model for predictions.
    """
    
    def __init__(self, model_path=None, encoder_path=None):
        """
        Initialize the classifier with saved model and encoder.
        
        Args:
            model_path (str): Path to saved model file
            encoder_path (str): Path to saved label encoder file
        """
        if model_path is None:
            # Default paths relative to project root
            project_root = Path(__file__).parent.parent
            model_path = project_root / "models" / "best_iris_model.joblib"
            encoder_path = project_root / "models" / "label_encoder.joblib"
        
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}")
        if not os.path.exists(encoder_path):
            raise FileNotFoundError(f"Encoder not found at {encoder_path}")
        
        self.model = joblib.load(model_path)
        self.encoder = joblib.load(encoder_path)
        print(f"✓ Model loaded from {model_path}")
        print(f"✓ Encoder loaded from {encoder_path}")
    
    def predict(self, features):
        """
        Make a prediction on iris features.
        
        Args:
            features (array-like): Shape (1, 4) or (n_samples, 4)
                [sepal_length, sepal_width, petal_length, petal_width]
        
        Returns:
            list: Predicted species names
        """
        if isinstance(features, list):
            features = np.array(features)
        
        # Ensure 2D array
        if features.ndim == 1:
            features = features.reshape(1, -1)
        
        predictions = self.model.predict(features)
        species_names = self.encoder.inverse_transform(predictions)
        
        return species_names
    
    def predict_with_probability(self, features):
        """
        Get predictions with probability scores.
        
        Args:
            features (array-like): Shape (1, 4) or (n_samples, 4)
        
        Returns:
            dict: Contains predictions and probabilities
        """
        if isinstance(features, list):
            features = np.array(features)
        
        if features.ndim == 1:
            features = features.reshape(1, -1)
        
        predictions = self.model.predict(features)
        probabilities = self.model.predict_proba(features)
        species_names = self.encoder.inverse_transform(predictions)
        
        results = []
        for i, species in enumerate(species_names):
            prob_dict = {
                self.encoder.classes_[j]: float(probabilities[i][j]) 
                for j in range(len(self.encoder.classes_))
            }
            results.append({
                'species': species,
                'confidence': float(max(probabilities[i])),
                'probabilities': prob_dict
            })
        
        return results


def main():
    """Example usage of the IrisClassifier"""
    
    print("=" * 70)
    print("IRIS CLASSIFICATION - INFERENCE EXAMPLE")
    print("=" * 70)
    
    # Initialize classifier
    try:
        classifier = IrisClassifier()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please run the notebook first to generate the model files.")
        return
    
    # Example 1: Setosa-like specimen
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Setosa-like Iris")
    print("=" * 70)
    setosa_example = np.array([[5.1, 3.5, 1.4, 0.2]])
    result1 = classifier.predict_with_probability(setosa_example)
    print(f"Features: [Sepal L: 5.1, Sepal W: 3.5, Petal L: 1.4, Petal W: 0.2]")
    print(f"Predicted Species: {result1[0]['species']}")
    print(f"Confidence: {result1[0]['confidence']:.4f}")
    print("Probabilities:")
    for species, prob in result1[0]['probabilities'].items():
        print(f"  {species:15}: {prob:.4f}")
    
    # Example 2: Versicolor-like specimen
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Versicolor-like Iris")
    print("=" * 70)
    versicolor_example = np.array([[5.9, 3.0, 4.2, 1.5]])
    result2 = classifier.predict_with_probability(versicolor_example)
    print(f"Features: [Sepal L: 5.9, Sepal W: 3.0, Petal L: 4.2, Petal W: 1.5]")
    print(f"Predicted Species: {result2[0]['species']}")
    print(f"Confidence: {result2[0]['confidence']:.4f}")
    print("Probabilities:")
    for species, prob in result2[0]['probabilities'].items():
        print(f"  {species:15}: {prob:.4f}")
    
    # Example 3: Virginica-like specimen
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Virginica-like Iris")
    print("=" * 70)
    virginica_example = np.array([[6.3, 3.3, 6.0, 2.5]])
    result3 = classifier.predict_with_probability(virginica_example)
    print(f"Features: [Sepal L: 6.3, Sepal W: 3.3, Petal L: 6.0, Petal W: 2.5]")
    print(f"Predicted Species: {result3[0]['species']}")
    print(f"Confidence: {result3[0]['confidence']:.4f}")
    print("Probabilities:")
    for species, prob in result3[0]['probabilities'].items():
        print(f"  {species:15}: {prob:.4f}")
    
    # Example 4: Batch predictions
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Batch Predictions (Multiple Samples)")
    print("=" * 70)
    batch_samples = np.array([
        [5.1, 3.5, 1.4, 0.2],  # Setosa
        [5.9, 3.0, 4.2, 1.5],  # Versicolor
        [6.3, 3.3, 6.0, 2.5]   # Virginica
    ])
    results_batch = classifier.predict(batch_samples)
    print("Batch Predictions:")
    for i, species in enumerate(results_batch):
        print(f"  Sample {i+1}: {species}")
    
    print("\n✓ Inference completed successfully!")
    print("=" * 70)


if __name__ == "__main__":
    main()
