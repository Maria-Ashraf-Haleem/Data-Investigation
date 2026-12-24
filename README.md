# Data Investigation
### Automated Data Analysis & Visualization Platform

**Developed by Maria Ashraf Haleem**

---

## Overview

Data Investigation is a web-based platform designed to simplify and automate the data analysis workflow.

It enables users to upload different datasets, explore their structure, assess data quality, clean and preprocess data, perform exploratory analysis, generate interactive visualizations, and export results.

The project combines a practical analysis of the **Stack Overflow Developer Survey 2026** with a dynamic Flask web application that supports user-provided datasets.

## Application Preview

### Dashboard
![Dashboard](screenshots/01_dashboard.png)

### Dataset Upload
![Dataset Upload](screenshots/02_upload_dataset.png)

### Data Explorer
![Data Explorer](screenshots/03_data_explorer.png)

### Data Cleaning
![Data Cleaning](screenshots/04_data_cleaning.png)

### Exploratory Data Analysis
![EDA Insights](screenshots/05_eda_insights.png)

### Data Visualization
![Visualizations](screenshots/06_visualizations.png)

### Data Preprocessing
![Preprocessing](screenshots/07_preprocessing.png)

### Data Quality Report
![Quality Report](screenshots/08_quality_report.png)

### Advanced Filtering
![Advanced Filters](screenshots/09_advanced_filters.png)

### Automatic Data Type Detection
![Type Detection](screenshots/10_type_detection.png)

### Export Center
![Export Center](screenshots/11_export_center.png)

---

## Key Features

- **Dataset Upload:** Import CSV and Excel files.
- **Data Exploration:** Examine dataset dimensions, columns, data types, and statistics.
- **Data Quality Assessment:** Detect missing values, duplicates, invalid values, and potential outliers.
- **Data Cleaning:** Apply cleaning operations and validate the results.
- **Exploratory Data Analysis:** Generate statistical summaries and analytical insights.
- **Interactive Visualization:** Create different types of charts.
- **Data Preprocessing:** Apply encoding, scaling, and missing-value handling.
- **Advanced Filtering:** Filter datasets using multiple conditions.
- **Automatic Type Detection:** Identify and suggest appropriate data types.
- **Report Generation:** Generate data quality reports in PDF format.
- **Data Export:** Download processed datasets in CSV and Excel formats.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web framework |
| Pandas & NumPy | Data manipulation |
| SciPy | Scientific computing |
| Scikit-learn | Data preprocessing |
| Plotly | Interactive visualizations |
| HTML, CSS & JavaScript | Frontend development |
| Bootstrap 5 | Responsive interface |
| Jupyter Notebook | Data analysis |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## Project Structure

```text
Data-Investigation/
│
├── app/
│   ├── routes/
│   └── services/
│
├── data/
│   ├── uploads/
│   ├── processed/
│   └── exports/
│
├── documentation/
├── notebooks/
├── reports/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
├── tests/
├── screenshots/
│
├── config.py
├── run.py
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Data-Investigation
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python run.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

## Testing

The project includes automated tests using Pytest.

Run the test suite:

```bash
python -m pytest -v
```

**Latest recorded test results:**

- Total Tests: 59
- Passed: 59
- Failed: 0

## Practical Data Analysis

The Stack Overflow Developer Survey 2026 was used as the primary case study.

The analysis covers:

- Data understanding and exploration.
- Data quality assessment.
- Data cleaning and validation.
- Exploratory data analysis.
- Statistical investigation.
- Technology and programming trends.
- Developer demographics and employment.
- Annual compensation analysis.
- AI adoption and usage.
- Answers to 22 assigned analytical questions.

## Bonus Features

Additional functionality includes:

- Automated data quality reporting.
- Advanced multi-condition filtering.
- Automatic data type detection and conversion.
- Machine learning data preprocessing.
- PDF report generation.

## Documentation

The complete project documentation and academic presentation are available in the repository.

---

**Data Investigation — Turning Raw Data into Meaningful Insights.**