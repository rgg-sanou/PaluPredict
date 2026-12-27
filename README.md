# PaluPredict

### A Secure Malaria Forecasting Research Prototype for Burkina Faso

**PaluPredict** is a research-oriented software project exploring secure, data-driven approaches to malaria forecasting in Burkina Faso.

The project aims to combine epidemiological data, climate information, statistical forecasting methods, and data integrity controls within a modular and reproducible architecture.

> **Project status:** Early development — security utilities and generic tabular data validation are implemented. Data ingestion, preprocessing, forecasting, and evaluation modules are planned.

---

## Research Objectives

PaluPredict is being developed around four main objectives:

1. **Data integrity:** Protect the reliability of input datasets through cryptographic hashing and integrity verification.
2. **Data quality:** Validate dataset structure, required fields, missing values, duplicate records, and numerical constraints.
3. **Climate and epidemiological analysis:** Explore relationships between annual precipitation patterns and estimated malaria cases.
4. **Forecasting research:** Evaluate parsimonious statistical forecasting approaches using chronological validation.

The project is intended as a research prototype, not as a clinical or operational public-health decision system.

## Planned Data Sources

The research design identifies the following sources:

| Source | Intended use |
|---|---|
| WHO World Malaria Report 2025 | Historical malaria case estimates and epidemiological indicators |
| CHIRPS precipitation data | Historical precipitation analysis |
| geoBoundaries | Burkina Faso administrative boundary data |

Data processing and source-specific validation are planned development tasks. The project will document source versions, units, transformations, and limitations.

## Current Implementation

The following components have been implemented:

### 1. Data Integrity and Security

- SHA-256 file hashing.
- SHA-256 reference storage.
- File integrity verification.
- Protection against accidental replacement of existing references.

### 2. Tabular Data Validation

- Required-column validation.
- Missing-value detection.
- Duplicate-key detection.
- Numeric-value validation.
- Minimum and maximum value constraints.
- Structured validation reports.

### 3. Automated Testing

The project uses Python's built-in `unittest` framework.

The current test suite contains **18 automated tests** covering the implemented security and validation functionality.

## Architecture

The project follows a modular Python architecture.

```text
PaluPredict/
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DATA_SOURCES.md
│   ├── METHODOLOGY.md
│   └── SPECIFICATION.md
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── security_state/
│
├── sql/
│
├── src/
│   └── palupredict/
│       ├── cli/
│       ├── ingestion/
│       ├── security/
│       │   ├── hash_utils.py
│       │   ├── integrity.py
│       │   └── reference_store.py
│       ├── validation/
│       │   └── tabular.py
│       ├── preprocessing/
│       ├── forecasting/
│       ├── evaluation/
│       ├── logging/
│       └── reporting/
│
└── tests/
```

## Technology Stack

- **Python** — Core development language.
- **SHA-256** — File integrity verification.
- **unittest** — Automated testing.
- **Git and GitHub** — Version control and project development.
- **MySQL** — Planned audit logging and database integration.

## Running the Tests

Clone the repository:

```bash
git clone https://github.com/rgg-sanou/PaluPredict.git
cd PaluPredict
```

On Windows PowerShell, configure the source path and run the test suite:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

The current implementation is designed to run using Python's standard library.

## Research Methodology

The planned forecasting research will investigate:

- Persistence as a baseline.
- ARIMA statistical forecasting.
- SARIMAX with precipitation as an exogenous variable.
- Chronological or rolling-origin evaluation.
- Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE).

Given the limited number of annual observations, model complexity and statistical conclusions will be treated cautiously.

Associations between precipitation and malaria estimates will not be interpreted as proof of causation.

## Development Roadmap

- [x] Initial project architecture.
- [x] SHA-256 hashing utilities.
- [x] Secure reference storage.
- [x] File integrity verification.
- [x] Generic tabular data validation.
- [ ] WHO dataset ingestion and validation.
- [ ] CHIRPS climate data ingestion and validation.
- [ ] Data preprocessing and transformation.
- [ ] Statistical forecasting models.
- [ ] Chronological model evaluation.
- [ ] Audit logging and reporting.
- [ ] End-to-end prototype integration.

## Limitations

PaluPredict is under active development.

It does not currently provide validated malaria forecasts, clinical recommendations, or operational public-health predictions.

Data availability, measurement uncertainty, spatial aggregation, and the limited length of historical time series will be considered throughout the research process.

## Author

**R. G. Sanou**

GitHub: [@rgg-sanou](https://github.com/rgg-sanou)

---

*PaluPredict — Exploring secure and reproducible approaches to malaria forecasting.*
