# PaluPredict — System Architecture

**Version:** 1.1  
**Status:** Proposed Architecture  
**Project Type:** Modular Data Processing and Forecasting Prototype

## 1. Architectural Overview

PaluPredict follows a modular architecture designed to separate data ingestion, security, validation, preprocessing, forecasting, evaluation, logging, and reporting.

Each module has a specific responsibility and communicates with other modules through clearly defined interfaces.

This separation is intended to improve maintainability, testability, traceability, and the ability to evolve individual components without unnecessarily affecting the entire system.

The architecture is a design proposal. Its components will be implemented and validated progressively.

## 2. Architectural Principles

The system will follow these principles:

- **Modularity:** Each component has a clearly defined responsibility.
- **Separation of Concerns:** Data processing, security, forecasting, and reporting remain logically independent.
- **Data Integrity:** Original datasets are preserved and checked before use.
- **Reproducibility:** Data preparation and forecasting operations should be repeatable.
- **Traceability:** Important operations and system events are recorded.
- **Testability:** Modules should be testable independently.
- **Maintainability:** The project structure should support future improvements.

## 3. High-Level Architecture

The main processing workflow is:

1. Data ingestion
2. File integrity verification
3. Data validation
4. Data preprocessing
5. Exploratory analysis
6. Forecasting
7. Model evaluation
8. Reporting

Logging and security mechanisms support the relevant stages of this workflow.

## 4. Module Responsibilities

### 4.1. CLI Module

**Directory:** `src/palupredict/cli/`

Provides the initial command-line interface.

Responsibilities:
- Accept user commands.
- Trigger the appropriate application workflows.
- Display execution status and relevant results.
- Report errors in a clear manner.

### 4.2. Ingestion Module

**Directory:** `src/palupredict/ingestion/`

Handles the loading of external datasets.

Responsibilities:
- Read supported data formats.
- Import the selected datasets.
- Preserve original source files.
- Provide imported data to subsequent processing stages.

### 4.3. Security Module

**Directory:** `src/palupredict/security/`

Implements mechanisms for verifying file integrity and supporting secure data handling.

Responsibilities:
- Calculate SHA-256 file hashes.
- Verify files against previously recorded reference hashes.
- Detect unexpected modifications.
- Manage the reference integrity state.

A reference hash stored in a separate file can help detect modifications, but it does not guarantee protection against an attacker who can modify both the dataset and its reference. Stronger protection requires an independently protected reference.

### 4.4. Validation Module

**Directory:** `src/palupredict/validation/`

Checks the structural and logical quality of imported datasets.

Responsibilities:
- Detect missing values.
- Identify duplicate records.
- Check expected columns and data types.
- Verify acceptable value ranges.
- Flag statistical anomalies for human review.
- Report validation results.

Statistical anomalies will not be automatically rejected solely because they are unusual. They will be flagged for investigation.

### 4.5. Logging Module

**Directory:** `src/palupredict/logging/`

Records important system events.

Responsibilities:
- Record data import operations.
- Record integrity verification results.
- Record validation outcomes.
- Record forecasting and evaluation operations.
- Store relevant timestamps and event information.

MySQL will be used as the initial logging database.

The database schema will be maintained in the `sql/` directory so that its structure can be recreated consistently.

Database logging alone does not provide protection against an administrator who can modify the database. Additional protection and independent backups may be considered in later versions.

### 4.6. Preprocessing Module

**Directory:** `src/palupredict/preprocessing/`

Transforms validated data into suitable inputs for analysis and forecasting.

Responsibilities:
- Select relevant variables.
- Align observations by year.
- Handle missing data according to documented rules.
- Calculate the national annual rainfall statistic.
- Produce structured datasets for subsequent analysis.

Original source files must remain unchanged.

### 4.7. Forecasting Module

**Directory:** `src/palupredict/forecasting/`

Implements and manages forecasting methods.

Responsibilities:
- Define a simple baseline model.
- Implement selected statistical forecasting models.
- Generate forecasts.
- Preserve model configurations and relevant outputs.

Candidate models will be selected according to the characteristics and limitations of the available data.

### 4.8. Evaluation Module

**Directory:** `src/palupredict/evaluation/`

Evaluates and compares forecasting performance.

Responsibilities:
- Apply chronological train/test evaluation.
- Compare candidate models with the baseline.
- Calculate Mean Absolute Error (MAE).
- Calculate Root Mean Squared Error (RMSE).
- Present comparative evaluation results.

The evaluation process must avoid data leakage. Information from future observations must not be used during model training.

### 4.9. Reporting Module

**Directory:** `src/palupredict/reporting/`

Produces structured outputs from the analysis and forecasting workflows.

Responsibilities:
- Present historical trends.
- Display forecast results.
- Summarize evaluation metrics.
- Report data validation and integrity outcomes.
- Communicate methodological limitations.

## 5. Project Directory Structure

The proposed project structure is:

```text
PaluPredict/
│
├── docs/
│   ├── SPECIFICATION.md
│   ├── ARCHITECTURE.md
│   ├── DATA_SOURCES.md
│   └── METHODOLOGY.md
│
├── src/
│   └── palupredict/
│       ├── __init__.py
│       ├── cli/
│       ├── ingestion/
│       ├── security/
│       ├── validation/
│       ├── logging/
│       ├── preprocessing/
│       ├── forecasting/
│       ├── evaluation/
│       └── reporting/
│
├── tests/
│
├── sql/
│   └── 001_init_logging.sql
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── security_state/
│
├── README.md
├── AI_USAGE.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
└── .env.example
```

The directory structure represents the planned organization. Some files and directories will be created only when their implementation is required.

## 6. Data Storage Organization

The data directory separates datasets according to their processing stage.

- `data/raw/`: Original downloaded datasets, preserved without modification.
- `data/interim/`: Intermediate datasets generated during processing.
- `data/processed/`: Validated and prepared datasets used for analysis and forecasting.

This separation supports data traceability and reproducibility.

## 7. Database and Configuration

### Database

The initial MySQL database will support event logging.

Its schema will be defined in:

`sql/001_init_logging.sql`

This script will allow the initial logging database structure to be recreated.

### Configuration

Environment-specific settings and sensitive values will be provided through environment variables.

The `.env.example` file will contain placeholders and configuration examples only. Actual secrets must not be committed to version control.

## 8. Python Packaging

The project will use a `src/` layout and a `pyproject.toml` file.

This configuration will define project metadata, dependencies, and development tools.

The package will be installed in editable mode during development to support consistent imports and testing.

## 9. Security State Management

The `security_state/` directory is intended to hold runtime-generated integrity reference information.

It should not contain fabricated reference values or empty placeholder files.

The integrity reference must be created from a verified dataset and protected appropriately.

Because a file stored on the same machine may be modified by an attacker with sufficient access, this mechanism must not be presented as complete protection against host compromise.

## 10. Testing Strategy

Automated tests will be developed progressively.

They will cover:
- Data ingestion.
- Hash calculation and verification.
- Data validation.
- Preprocessing operations.
- Forecasting functions.
- Evaluation metrics.
- Reporting outputs.

Where practical, modules will be tested independently before integration.

## 11. Implementation Strategy

Development will follow incremental stages:

1. Project setup and documentation.
2. Data source auditing.
3. Data ingestion.
4. Integrity verification.
5. Data validation.
6. Data preprocessing.
7. Exploratory analysis.
8. Forecasting implementation.
9. Model evaluation.
10. Logging and reporting integration.
11. Automated testing and documentation improvements.

Each stage must be tested before being considered complete.

## 12. Future Extensions

Potential future extensions include:

- A graphical user interface.
- More detailed geographical analysis.
- Additional climate variables.
- More extensive forecasting methods.
- Stronger protection of integrity references.
- Additional reporting and visualization capabilities.

These extensions are not part of the initial implementation unless explicitly added to the project scope.