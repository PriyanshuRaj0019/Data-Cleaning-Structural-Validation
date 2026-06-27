# Data Cleaning & Structural Validation using Python

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green)
![Status](https://img.shields.io/badge/Project-Completed-success)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This project demonstrates a complete data cleaning and structural validation workflow using the Metropolitan Museum of Art Open Access dataset. The objective was to transform a raw dataset into a reliable, analysis-ready format while maintaining data integrity and documenting every cleaning decision.

The project follows industry-standard data preprocessing practices, including duplicate detection, missing value analysis, data type validation, text standardization, and quality reporting.

---

## Dataset Information

* **Dataset:** Metropolitan Museum of Art Open Access Dataset
* **Records:** 448,203
* **Columns:** 43
* **Source:** https://github.com/metmuseum/openaccess

> **Note:** Due to GitHub's 100 MB file size limit, the dataset is not included in this repository. Download the dataset from the official source and place it in:

```text
data/raw/MetObjects.csv
```

---

## Project Objectives

* Inspect dataset structure
* Analyze missing values
* Detect duplicate records
* Standardize text data
* Validate unique identifiers
* Verify data types
* Generate data quality reports
* Export a cleaned dataset

---

## Project Structure

```text
Data-Cleaning-Structural-Validation/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│   └── Data_Cleaning.ipynb
│
├── src/
│   ├── cleaning.py
│   ├── validation.py
│   └── utils.py
│
├── reports/
│   ├── data_quality_summary.csv
│   └── Data_Cleaning_Report.pdf
│
├── images/
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Jupyter Notebook
* Git
* GitHub

---

## Data Cleaning Workflow

```
Raw Dataset
      │
      ▼
Data Inspection
      │
      ▼
Duplicate Detection
      │
      ▼
Missing Value Analysis
      │
      ▼
Text Standardization
      │
      ▼
Data Type Validation
      │
      ▼
Structural Validation
      │
      ▼
Quality Report
      │
      ▼
Clean Dataset
```

---

## Data Cleaning Performed

* Removed duplicate records (if present)
* Validated unique `Object ID` values
* Standardized missing value representations
* Removed leading and trailing whitespace from text fields
* Converted appropriate columns to numeric data types
* Preserved genuine missing values to maintain data integrity
* Exported a cleaned dataset

---

## Structural Validation

The cleaned dataset was validated using the following checks:

* Duplicate row validation
* Primary key (`Object ID`) validation
* Missing value analysis
* Data type verification
* Empty string detection
* Leading/trailing whitespace validation
* Numeric column inspection
* Outlier detection (reported only)

---

## Project Results

| Metric                   |     Value |
| ------------------------ | --------: |
| Original Rows            |   448,203 |
| Cleaned Rows             |   448,203 |
| Columns                  |        43 |
| Duplicate Rows Removed   |         0 |
| Duplicate Object IDs     |         0 |
| Remaining Missing Values | 9,501,070 |

### Key Findings

* No duplicate records were found.
* Every object has a unique `Object ID`.
* A significant number of missing values remain because many metadata fields are optional and intentionally left blank in the original dataset.
* Missing values were preserved rather than filled with arbitrary values to maintain data authenticity.

---

## Visualizations

The project includes visualizations for:

* Missing value distribution
* Object classification distribution
* Department-wise distribution
* Numeric feature distributions

Example:

```python
plt.savefig("../images/missing_values.png", dpi=300)
```

---

## How to Run

### Clone the repository

```bash
git clone https://github.com/PriyanshuRaj0019/Data-Cleaning-Structural-Validation.git
```

### Navigate to the project

```bash
cd Data-Cleaning-Structural-Validation
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Place the dataset

Download the Metropolitan Museum dataset and place it in:

```text
data/raw/MetObjects.csv
```

### Run the cleaning pipeline

```bash
python src/cleaning.py
```

---

## Future Improvements

* Automated data quality testing
* Interactive Power BI dashboard
* ETL pipeline automation
* Data quality scoring framework
* Docker support
* Continuous Integration (CI) with GitHub Actions

---

## Skills Demonstrated

* Data Cleaning
* Data Validation
* Exploratory Data Analysis (EDA)
* Missing Value Analysis
* Duplicate Detection
* Data Quality Assessment
* Data Visualization
* Python Programming
* Pandas
* Git & GitHub
* Technical Documentation

---

## Author

**Priyanshu Raj**

GitHub: https://github.com/PriyanshuRaj0019

LinkedIn: *https://www.linkedin.com/in/priyanshu-raj-ml/*

---

## License

This project is licensed under the MIT License.
