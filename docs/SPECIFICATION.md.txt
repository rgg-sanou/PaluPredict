# PaluPredict — Project Specification

**Version:** 1.0  
**Status:** Initial Specification  
**Project Type:** Statistical Forecasting and Trend Analysis Prototype

## 1. Project Overview

PaluPredict is a software prototype designed to analyze and forecast annual malaria trends in Burkina Faso using historical malaria data and climate variables.

The project combines data processing, statistical forecasting methods, and security mechanisms designed to strengthen the integrity and traceability of the data used.

## 2. Problem Statement

Malaria remains a major public health concern in Burkina Faso. Analyzing its evolution over time can help improve the understanding of observed trends and explore their relationship with certain climatic factors.

The central research question is:

**To what extent can historical malaria data and rainfall data be used to forecast annual malaria trends in Burkina Faso?**

## 3. General Objective

To develop a prototype capable of analyzing historical malaria data and climate data in order to generate annual forecasts of malaria trends in Burkina Faso.

## 4. Specific Objectives

- Collect public data from documented sources.
- Verify the quality, consistency, and integrity of imported files.
- Prepare and structure the data for analysis.
- Study the annual evolution of estimated malaria cases.
- Examine the relationship between annual rainfall and malaria trends.
- Compare several forecasting methods.
- Evaluate model performance using appropriate metrics.
- Maintain records of important operations performed by the system.

## 5. Functional Scope

The prototype will include the following functionalities:

1. **Data Ingestion:** Read and import data files.
2. **Integrity Verification:** Calculate and verify SHA-256 hashes.
3. **Data Validation:** Check for missing values, duplicates, and inconsistencies.
4. **Data Preprocessing:** Clean and prepare datasets.
5. **Exploratory Data Analysis:** Examine trends and relationships between variables.
6. **Forecasting:** Train and compare statistical forecasting methods.
7. **Model Evaluation:** Measure performance using chronologically separated data.
8. **Logging:** Maintain records of important system events.
9. **Reporting:** Present results, forecasts, and limitations.

## 6. Data Sources

The project will primarily use publicly available datasets:

- **Health Data:** Annual estimated malaria cases published by the World Health Organization (WHO).
- **Climate Data:** Rainfall data from the Climate Hazards Group InfraRed Precipitation with Station data (CHIRPS).
- **Geographical Data:** Burkina Faso's national administrative boundary from geoBoundaries.

The initial study period is 2000–2024.

The target variable is the annual estimated number of malaria cases. Rainfall will initially be represented by the national spatial mean of annual precipitation.

Health estimates and their uncertainty bounds will be retained and documented.

## 7. Methodological Approach

The project will follow a progressive methodology:

- Data source auditing and documentation.
- Exploratory data analysis.
- Data preparation and validation.
- Statistical analysis.
- Comparison of a simple baseline model with candidate forecasting models.
- Chronological evaluation of forecasts.
- Interpretation of results.

Data will not be randomly divided into training and testing sets. Future observations must not be used to train a model evaluated on past observations.

The primary evaluation metrics will be Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE).

## 8. Security and Quality Requirements

The system shall:

- Verify file integrity using SHA-256 hashes.
- Flag statistical anomalies for human review.
- Prevent the use of a file when its hash does not match the previously recorded reference.
- Maintain records of important system operations.
- Keep original data separate from transformed datasets.
- Avoid storing passwords and other secrets directly in source code.
- Document the limitations of its security mechanisms.

Hash verification can detect modifications relative to a known reference. However, it does not independently guarantee the authenticity of the source or the scientific accuracy of the data.

## 9. Constraints and Limitations

- The project relies on public datasets rather than individual medical records.
- Health observations are annual, not monthly.
- The number of available observations is limited.
- A national rainfall average does not capture all local and seasonal variations.
- A statistical relationship between rainfall and malaria does not establish causation.
- Results are experimental and do not constitute medical recommendations or official public health forecasts.

## 10. Proposed Technical Environment

- **Primary Programming Language:** Python.
- **Code Organization:** Modular architecture.
- **Database:** MySQL for event logging.
- **Security:** SHA-256 cryptographic hashing.
- **Data Analysis and Processing:** Python libraries suited to data analysis and time series.
- **Initial Interface:** Command-Line Interface (CLI).
- **Testing:** Automated tests for the main modules.

## 11. Expected Deliverables

- Organized source code.
- Technical and methodological documentation.
- Documented source datasets.
- Data preparation and validation scripts.
- Compared and evaluated forecasting models.
- Automated tests.
- Analysis and forecasting reports.
- Documentation describing the use of artificial intelligence during development.

## 12. Expected Outcome

At the end of development, PaluPredict is expected to be a functional, documented, and testable prototype capable of processing the selected datasets, analyzing annual malaria trends, and generating experimental forecasts accompanied by evaluation metrics and clearly stated limitations.