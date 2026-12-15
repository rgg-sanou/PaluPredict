# PaluPredict — Research and Forecasting Methodology

**Version:** 1.0  
**Status:** Proposed Methodology  
**Study Area:** Burkina Faso  
**Initial Study Period:** 2000–2024

## 1. Introduction

This document describes the scientific and technical methodology adopted by PaluPredict to analyze historical malaria trends and generate experimental annual forecasts in Burkina Faso.

The methodology combines historical malaria estimates, climate data, statistical analysis, and time series forecasting techniques.

It also defines the procedures used to prepare datasets, evaluate forecasting performance, and interpret the results.

## 2. Research Objective

The main objective is to investigate whether historical malaria estimates and annual rainfall data can be used to forecast annual malaria trends in Burkina Faso.

The analysis will focus on the relationship between the annual estimated number of malaria cases and national annual precipitation.

The study is exploratory and predictive. It does not aim to establish a causal relationship between rainfall and malaria.

## 3. Research Data

The initial analysis will cover the period 2000–2024.

Two main variables will be considered:

### 3.1. Target Variable

The target variable is the annual estimated number of malaria cases in Burkina Faso, obtained from the World Health Organization (WHO).

The central estimate (`Cases Point`) will be used as the primary target series.

The lower and upper estimates (`Cases Lower` and `Cases Upper`) will also be preserved for uncertainty-related analysis and documentation.

### 3.2. Climate Variable

The climate variable is annual accumulated precipitation from CHIRPS v3.

The initial national statistic will be the spatial mean of annual precipitation over Burkina Faso.

The national geographical boundary from geoBoundaries will be used to define the spatial extent of the calculation.

The rainfall processing procedure must account for raster coverage, NoData values, and differences in pixel area where relevant.

## 4. Data Preparation

Data preparation will follow a controlled sequence.

### 4.1. Source Preservation

Original downloaded datasets will be stored in `data/raw/`.

They must remain unchanged throughout the analysis.

### 4.2. Integrity Verification

SHA-256 hashes will be calculated for imported source files.

Files will be checked against previously recorded reference hashes before being used.

A mismatch will prevent the affected file from proceeding through the normal processing workflow until it has been investigated.

### 4.3. Data Validation

Validation will include:

- Checking expected columns and data types.
- Identifying missing observations.
- Detecting duplicate records.
- Checking year coverage.
- Verifying plausible values and units.
- Checking consistency between related variables.
- Flagging statistical anomalies for human review.

Unusual observations will not be automatically removed simply because they differ from the general pattern.

### 4.4. Temporal Alignment

Malaria and rainfall observations will be aligned by calendar year.

Only years with the required information will be included in the corresponding analysis.

Any missing observations and their treatment must be documented.

### 4.5. Preprocessing Output

Validated and transformed datasets will be stored separately from original source files.

Intermediate datasets will be placed in `data/interim/`, while prepared datasets intended for analysis will be placed in `data/processed/`.

## 5. Exploratory Data Analysis

Exploratory analysis will be conducted before model development.

It will include:

- Annual malaria trend visualization.
- Annual rainfall trend visualization.
- Descriptive statistical summaries.
- Examination of missing values and unusual observations.
- Exploration of the relationship between rainfall and estimated malaria cases.

Correlation analysis may be used to describe statistical associations.

However, correlation alone cannot demonstrate causality.

The analysis must also consider the limitations of annual national data, particularly the loss of seasonal and regional information.

## 6. Forecasting Strategy

The forecasting stage will compare a simple baseline with selected statistical forecasting models.

### 6.1. Baseline Model

A simple persistence baseline will be implemented.

For each forecast origin, the most recently observed malaria value will be used as the forecast for the next year.

This baseline provides a reference against which more complex models can be evaluated.

### 6.2. Candidate Forecasting Models

Candidate models may include:

- Simple statistical time series models.
- Autoregressive models.
- ARIMA-based models.
- SARIMAX models incorporating an external climate variable.

The final selection will depend on the characteristics of the available observations and the results of validation.

SARIMAX will be treated as a statistical forecasting model, not automatically as a superior artificial intelligence method.

### 6.3. Model Complexity

The initial dataset contains approximately 25 annual observations.

This is a small sample for time series forecasting.

Consequently, model complexity must remain limited.

Models with too many parameters may overfit the available historical observations and produce unreliable forecasts.

## 7. Model Evaluation

Forecasting performance will be evaluated using chronological validation procedures.

Random train/test splitting will not be used because it can introduce information from future observations into model training.

### 7.1. Chronological Evaluation

The evaluation process will preserve the temporal order of observations.

Where appropriate, rolling-origin evaluation will be used to assess performance across multiple forecast origins.

At each evaluation stage, only observations available at that point in time may be used for model training.

Any preprocessing transformations that learn parameters from data must be fitted using training observations only.

### 7.2. Evaluation Metrics

Two primary metrics will be used.

**Mean Absolute Error (MAE)**

Measures the average absolute difference between actual and predicted values.

**Root Mean Squared Error (RMSE)**

Measures the square root of the average squared prediction errors and gives greater weight to larger errors.

Both metrics will be calculated on the same evaluation observations to support fair model comparison.

### 7.3. Model Comparison

Candidate models will be compared against the baseline using the same evaluation procedure.

A more complex model will not be considered better merely because of its complexity.

Its performance must be supported by evaluation results.

If a candidate model does not outperform the baseline consistently, this limitation will be reported.

## 8. Use of Climate Information

Rainfall will be investigated as an explanatory variable in the forecasting process.

For models that use rainfall as an external predictor, the availability of future rainfall information must be considered.

A model using observed rainfall from a future year cannot be presented as a fully operational forecast for that year unless that rainfall information is independently available through a justified forecasting or scenario process.

Historical analyses using observed rainfall and genuine forecasts using only information available at the forecast date must therefore be clearly distinguished.

## 9. Uncertainty and Interpretation

Forecast results will be interpreted with caution.

The analysis must distinguish between:

- Historical WHO estimates.
- Historical rainfall observations or estimates.
- Model predictions.
- Prediction uncertainty, where supported by the selected method.

WHO uncertainty bounds and model prediction intervals represent different sources of uncertainty and must not be treated as interchangeable.

All conclusions must reflect the limited temporal resolution, geographical aggregation, and sample size of the available data.

## 10. Reproducibility

To support reproducibility, PaluPredict will document:

- Source dataset versions.
- Data download dates.
- File integrity hashes.
- Data preparation procedures.
- Model configurations.
- Training and evaluation periods.
- Evaluation metrics.
- Software dependencies.
- Relevant execution records.

The same documented inputs and configurations should allow the analysis to be repeated under the same software environment.

## 11. Methodological Limitations

The initial methodology has several limitations:

- Only approximately 25 annual observations are available.
- Annual observations do not capture seasonal malaria patterns.
- National rainfall averages hide regional differences.
- Malaria trends are influenced by factors beyond rainfall.
- WHO estimates include uncertainty.
- Statistical associations do not establish causality.
- Forecast performance may vary across evaluation periods.

These limitations will be explicitly considered when presenting the results.

## 12. Expected Methodological Outcome

The methodology is expected to produce:

- Validated and documented datasets.
- Exploratory analyses of annual malaria and rainfall trends.
- A baseline forecasting model.
- Candidate statistical forecasting models.
- Chronological model evaluation results.
- Comparative performance metrics.
- Experimental forecasts accompanied by appropriate limitations.

The final objective is to develop a transparent and reproducible forecasting prototype rather than to claim operational public health forecasting capability.