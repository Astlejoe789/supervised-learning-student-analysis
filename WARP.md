# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Overview

This repository contains a simple supervised learning example that trains both a regression and a classification model on student data to predict final marks and pass/fail result.

The core logic currently lives in `main.py`, which:
- Loads tabular data from `student_data.csv` using pandas.
- Defines feature columns: `study_hours`, `attendance`, `assignment_score`.
- Defines two targets: `final_marks` (regression) and `result` (classification).
- Splits the dataset into training and test sets using `train_test_split` from scikit-learn.
- Trains a `LinearRegression` model for the regression task and a `LogisticRegression` model for the classification task.
- Prints predictions for both tasks on the held-out test set.

## Project structure

- `main.py`: Entrypoint script that loads data, performs train/test split, trains models, and prints predictions.
- `student_data.csv`: Expected CSV file containing the input dataset with the required feature and target columns. This file is referenced in `main.py` but may not be committed; ensure it exists locally before running.
- `README.md`: High-level description of the project name.

There are currently no dedicated packages, modules, or tests; everything is implemented as a single script.

## Development environment

This project is a plain Python script with scikit-learn and pandas as dependencies. There is no `requirements.txt` or `pyproject.toml` yet, so you may need to infer or add them as the project grows.

Expected Python dependencies based on imports in `main.py`:
- `pandas`
- `scikit-learn`

## Common commands (run from the repository root)

### Run the main script

On Windows PowerShell:
- Using the default `python` launcher:
  - `python main.py`
- If multiple Python versions are installed and `py` is configured:
  - `py -3 main.py`

Make sure `student_data.csv` is present in the repository root or adjust the path in `main.py`.

### Install dependencies (example)

If you create a virtual environment and want to install dependencies manually, you can use commands like:
- Create venv:
  - `python -m venv .venv`
- Activate venv in PowerShell:
  - `.venv\Scripts\Activate.ps1`
- Install libraries:
  - `pip install pandas scikit-learn`

If you later add a `requirements.txt`, prefer using that instead (e.g., `pip install -r requirements.txt`).

### Testing

No test framework or test files are currently configured in this repository. If you introduce tests (for example with `pytest`), document the test commands here and update this section accordingly.

## Architectural notes

- The script currently couples data loading, preprocessing, model training, and inference into a single file and synchronous flow.
- Both regression and classification tasks share the same feature matrix `x` and the same train/test split for features, but targets (`y_reg` and `y_clf`) are split separately.
- `train_test_split` is called twice: once for regression targets and once for classification targets. The second call discards the feature splits, reusing only the classification targets (`y_clf_train`, `y_clf_test`). If you later refactor the code into functions or classes, consider sharing a single split for `x` to keep features perfectly aligned for both tasks.
- All model configuration uses default scikit-learn hyperparameters. If you introduce hyperparameter tuning, cross-validation, or model persistence (via `joblib` or `pickle`), centralize that logic rather than duplicating it.

## Suggestions for future refactors (for agents)

When expanding this project, consider:
- Extracting the following into separate functions or modules:
  - Data loading and validation (e.g., a `load_student_data(path)` function that checks required columns).
  - Train/test splitting logic that returns shared `x_train`, `x_test` and both target splits.
  - Separate training functions for regression and classification models.
  - A small CLI or parameterization layer to change input paths or model settings without editing code.
- Adding a `requirements.txt` or `pyproject.toml` so dependency installation can be scripted.
- Adding a simple test suite around the data loading and model-training code once it is modularized.
