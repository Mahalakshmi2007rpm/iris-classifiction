@echo off
set "PROJECT_ROOT=%~dp0"
set "JUPYTER_EXE=%PROJECT_ROOT%.venv\Scripts\jupyter-notebook.exe"
set "NOTEBOOK_PATH=%PROJECT_ROOT%notebooks\iris_classification.ipynb"

if not exist "%JUPYTER_EXE%" (
    echo Jupyter notebook launcher not found at: %JUPYTER_EXE%
    echo Run: python -m pip install jupyter notebook
    exit /b 1
)

"%JUPYTER_EXE%" "%NOTEBOOK_PATH%"
