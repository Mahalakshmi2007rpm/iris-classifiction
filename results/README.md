# Results Directory

This directory contains output files generated during analysis and model evaluation.

## Subdirectories

### figures/
Visualization plots generated during EDA and model evaluation
- Scatter plots
- Boxplots
- Histograms
- Pairplots
- Confusion matrices
- ROC curves (if applicable)

### metrics/
Performance metrics and evaluation reports
- Accuracy scores
- Precision/Recall tables
- Confusion matrices (text format)
- Classification reports
- Model comparison summaries

### predictions/
Prediction results and inference outputs
- Batch prediction results
- Individual prediction logs
- Confidence scores
- Confusion matrix data

## Usage

Results are generated automatically during notebook execution and can be saved to these subdirectories.

### Example: Saving Outputs

```python
import matplotlib.pyplot as plt
from pathlib import Path

# Create figure
plt.figure()
plt.scatter(X[:, 0], X[:, 1])
plt.title('Feature Plot')

# Save to results
output_dir = Path('results/figures')
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / 'scatter_plot.png', dpi=300)
print(f"Saved to {output_dir / 'scatter_plot.png'}")
```

## File Organization

```
results/
├── figures/
│   ├── scatter_plot.png
│   ├── boxplots.png
│   ├── histograms.png
│   ├── pairplot.png
│   └── confusion_matrix.png
│
├── metrics/
│   ├── model_comparison.txt
│   ├── classification_report.txt
│   └── accuracy_scores.csv
│
└── predictions/
    ├── batch_predictions.csv
    ├── prediction_log.txt
    └── confidence_scores.csv
```

## Cleaning Results

To clean outdated results:

```bash
# Remove all results (keep folder structure)
rm -r results/**/*

# Or selective cleanup
rm results/figures/*.png
rm results/metrics/*.txt
```

## Adding New Results

When generating new outputs:
1. Place plots in `figures/` 
2. Place metrics/reports in `metrics/`
3. Place predictions in `predictions/`
4. Use descriptive filenames
5. Include timestamps if multiple versions

## Notes

- Results are generated outputs, not source files
- Consider adding to .gitignore if files are large
- Archive old results periodically
- Document what each file contains
