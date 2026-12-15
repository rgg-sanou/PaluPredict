# PaluPredict — Data Sources and Data Documentation

**Version:** 1.0  
**Status:** Initial Data Source Documentation  
**Study Area:** Burkina Faso  
**Initial Study Period:** 2000–2024

## 1. Purpose

This document describes the external datasets selected for PaluPredict.

It identifies their providers, purpose, geographical and temporal coverage, expected variables, and the precautions required before using them.

All source files must be documented and preserved in their original form.

## 2. Data Source Overview

PaluPredict initially relies on three main data sources:

| Source | Provider | Purpose |
|---|---|---|
| Malaria estimates | World Health Organization (WHO) | Target variable |
| Rainfall data | Climate Hazards Center (CHIRPS) | Climate variable |
| Administrative boundary | geoBoundaries | Geographic clipping and spatial analysis |

## 3. WHO Malaria Data

### 3.1. Source Identification

- **Provider:** World Health Organization (WHO)
- **Publication:** World Malaria Report 2025
- **Dataset:** Annex 4H
- **Dataset title:** Population denominator for case incidence and mortality rate, and estimated malaria cases and deaths, 2000–2024.
- **Country:** Burkina Faso
- **Country ISO code:** BFA
- **Study period:** 2000–2024
- **Local filename:** `wmr2025_annex_4h.xlsx`

**Official source:**

https://www.who.int/publications/m/item/annexes-world-malaria-report-2025

### 3.2. Purpose

This dataset provides annual estimates of malaria cases and deaths, together with population-at-risk information.

For PaluPredict, the primary target variable is the annual estimated number of malaria cases in Burkina Faso.

### 3.3. Relevant Variables

The following indicators are relevant:

- `Cases Point`: Central estimate of malaria cases.
- `Cases Lower`: Lower estimate of malaria cases.
- `Cases Upper`: Upper estimate of malaria cases.
- `Population at risk`: Estimated population at risk of malaria.

The lower and upper estimates must be retained to preserve information about uncertainty.

### 3.4. Data Interpretation

WHO estimates must not be confused with raw counts of cases reported by health facilities.

The estimates are produced using methods that depend on country-specific surveillance systems and data availability.

Consequently, PaluPredict must identify the target variable explicitly as an estimated number of malaria cases.

The interpretation of uncertainty bounds must follow the WHO documentation. They must not be described as a specific confidence level unless that interpretation is verified in the source methodology.

## 4. CHIRPS Rainfall Data

### 4.1. Source Identification

- **Provider:** Climate Hazards Center, University of California, Santa Barbara.
- **Dataset:** Climate Hazards Center InfraRed Precipitation with Stations (CHIRPS).
- **Version:** CHIRPS v3.
- **Selected temporal product:** Annual precipitation.
- **Study area:** Burkina Faso.

**Official source:**

https://chc.ucsb.edu/data/chirps3

**Data access portal:**

https://data.chc.ucsb.edu/

### 4.2. Dataset Description

CHIRPS combines satellite-based rainfall estimates with in-situ station observations to produce gridded precipitation data.

The dataset provides approximately 0.05-degree spatial resolution and covers the period beginning in 1981.

It is available at several temporal resolutions, including monthly and annual accumulations.

### 4.3. Purpose

CHIRPS will provide the climate variable used to examine the relationship between annual rainfall and malaria trends.

The initial analysis will use annual accumulated precipitation.

### 4.4. Selected Variable

The relevant variable is precipitation, expressed in millimeters (mm) over the corresponding accumulation period.

For the initial model, the selected national statistic is the spatial mean of annual precipitation over Burkina Faso.

This statistic will be calculated after applying the national geographical boundary.

### 4.5. Data Processing Considerations

The processing workflow must:

- Verify the selected CHIRPS version.
- Verify the temporal product and its units.
- Confirm that the annual values represent accumulated precipitation.
- Apply the Burkina Faso national boundary.
- Handle pixels outside the boundary and NoData values appropriately.
- Consider the effect of unequal pixel areas when calculating the national spatial mean.
- Document the raster processing method and the resulting annual values.

The national mean is a simplified representation of rainfall. It does not capture all local or seasonal variations.

## 5. Geographic Boundary Data

### 5.1. Source Identification

- **Provider:** geoBoundaries.
- **Dataset:** geoBoundaries Open (gbOpen).
- **Country:** Burkina Faso.
- **ISO-3 code:** BFA.
- **Administrative level:** ADM0.
- **Purpose:** National geographical boundary.

**Official API documentation:**

https://www.geoboundaries.org/api

**Burkina Faso ADM0 API endpoint:**

https://www.geoboundaries.org/api/current/gbOpen/BFA/ADM0/

### 5.2. Purpose

The national administrative boundary will be used to identify the geographical extent of Burkina Faso when processing CHIRPS raster data.

It will support spatial clipping and the calculation of national rainfall statistics.

### 5.3. Data Management

The following information must be recorded when the boundary is downloaded:

- geoBoundaries release or version.
- Country and administrative level.
- Download date.
- Source metadata.
- Boundary license.
- Downloaded file format.
- File checksum.

The exact boundary file and its metadata must be preserved so that the spatial analysis can be reproduced.

The use of a changing API endpoint such as `current` requires recording the actual release and metadata used for each analysis.

## 6. Data Storage

Original downloaded datasets will be stored in:

`data/raw/`

Intermediate files generated during processing will be stored in:

`data/interim/`

Validated and prepared datasets will be stored in:

`data/processed/`

Original source files must not be overwritten by preprocessing operations.

## 7. Data Quality and Integrity

Before a dataset is used, PaluPredict must perform appropriate checks.

These include:

- File readability.
- Expected file structure.
- Relevant variables and metadata.
- Temporal coverage.
- Missing values.
- Duplicate observations where applicable.
- Geographic coverage.
- Measurement units.
- File integrity.

SHA-256 hashes will be used to detect changes relative to previously recorded reference hashes.

A successful hash verification does not independently establish the authenticity or scientific correctness of a dataset.

## 8. Data Limitations

The selected sources have limitations that must be considered.

### WHO

- Malaria case values are estimates.
- Estimates may be revised in later WHO publications.
- Uncertainty bounds must be preserved and interpreted carefully.

### CHIRPS

- Rainfall values are gridded estimates.
- Spatial resolution does not represent every local rainfall condition.
- A national annual mean removes local and seasonal information.

### geoBoundaries

- Administrative boundaries depend on the selected release and underlying source.
- Changes in boundary geometry can affect spatial statistics.
- The selected release must therefore be recorded.

## 9. Source Versioning and Reproducibility

For each downloaded dataset, PaluPredict should maintain a record containing:

- Dataset name.
- Provider.
- Version or publication.
- Download date.
- Original filename.
- Source URL.
- Temporal coverage.
- Geographical coverage.
- File format.
- SHA-256 checksum.
- Relevant processing notes.

This information will help reproduce the data preparation and forecasting workflow.

## 10. References

1. World Health Organization. *World Malaria Report 2025 — Annexes, Annex 4H.*
   https://www.who.int/publications/m/item/annexes-world-malaria-report-2025

2. Climate Hazards Center, University of California, Santa Barbara. *CHIRPS v3.*
   https://chc.ucsb.edu/data/chirps3

3. geoBoundaries. *API Documentation.*
   https://www.geoboundaries.org/api