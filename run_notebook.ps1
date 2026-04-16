$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$jupyterExe = Join-Path $projectRoot ".venv\Scripts\jupyter-notebook.exe"
$notebookPath = Join-Path $projectRoot "notebooks\iris_classification.ipynb"

if (-not (Test-Path $jupyterExe)) {
    Write-Host "Jupyter notebook launcher not found at: $jupyterExe" -ForegroundColor Red
    Write-Host "Run: python -m pip install jupyter notebook" -ForegroundColor Yellow
    exit 1
}

& $jupyterExe $notebookPath
