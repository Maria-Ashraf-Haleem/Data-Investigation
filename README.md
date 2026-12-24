# DATA INVESTIGATION
## Automated Data Analysis & Visualization Platform

**Project Documentation**

**Student Name:** Maria Ashraf Haleem  
**Student ID:** 20720236117  
**Supervisor:** Dr. Mohamed Elsayed  

**Project Title:** Automated Data Analysis & Visualization Platform  
**Development Framework:** Flask  
**Programming Language:** Python  

---

# Table of Contents

1. Abstract
2. Introduction
3. Problem Statement
4. Project Objectives
5. Project Scope
6. System Requirements
7. Technologies and Tools
8. System Architecture
9. System Implementation
10. Data Analysis Methodology
11. Web Application Features
12. Bonus Features
13. Testing and Validation
14. Results and Discussion
15. Limitations
16. Future Improvements
17. Conclusion
18. References

---

# 1. Abstract

Data analysis is an essential process for transforming raw datasets into meaningful information that supports informed decision-making. However, performing data investigation manually requires multiple tools, technical knowledge, and considerable time.

Data Investigation is a web-based platform developed to simplify and automate important stages of the data analysis workflow.

The platform allows users to upload CSV and Excel datasets, explore their structure, identify data quality issues, perform cleaning operations, conduct exploratory data analysis, generate interactive visualizations, and prepare datasets for further analysis and machine learning applications.

The project combines a practical data investigation case study using the Stack Overflow Developer Survey 2026 with a dynamic web application designed to work with different user-provided datasets.

The application is developed using Python and Flask, with Pandas and NumPy for data manipulation, Plotly for interactive visualizations, and Scikit-learn for selected preprocessing operations.

The project also includes additional features such as automated data quality assessment, advanced filtering, automatic data type detection, and PDF report generation.

---

# 2. Introduction

The increasing availability of digital data has created a growing need for efficient tools that can transform raw information into useful insights.

Data analysis typically involves several stages, including data collection, exploration, quality assessment, cleaning, transformation, visualization, and interpretation.

Each stage plays an important role in ensuring that the final results are accurate, consistent, and meaningful.

Data Investigation was developed to integrate these stages into a single web-based environment.

The project has two main components:

1. A practical data analysis study based on the Stack Overflow Developer Survey 2026.
2. A dynamic web application that enables users to investigate and prepare different datasets without modifying the application source code.

---

# 3. Problem Statement

Working with raw datasets often involves several challenges:

- Missing and incomplete values.
- Duplicate records.
- Inconsistent text formatting.
- Incorrect data types.
- Invalid values and potential outliers.
- Difficulty understanding large datasets.
- Time-consuming manual data preparation.
- Limited access to integrated analysis and visualization tools.

These challenges can affect the reliability of analytical results and make the data preparation process more complicated.

The project addresses these problems by providing an integrated platform for dataset investigation, cleaning, analysis, visualization, and export.

---

# 4. Project Objectives

The main objectives are:

1. Develop a dynamic web application for dataset investigation.
2. Support CSV and Excel file uploads.
3. Automatically examine dataset structure and characteristics.
4. Identify common data quality issues.
5. Provide configurable data cleaning operations.
6. Perform exploratory data analysis.
7. Generate interactive statistical visualizations.
8. Provide preprocessing techniques for machine learning preparation.
9. Allow users to export processed datasets and analytical reports.
10. Apply the complete data analysis workflow to the Stack Overflow Developer Survey 2026.
11. Implement additional features that improve usability and data quality assessment.

---

# 5. Project Scope

The project covers two connected areas.

## 5.1 Practical Data Analysis

The Stack Overflow Developer Survey 2026 is used as the main dataset for the analytical case study.

The analysis includes:

- Dataset understanding and exploration.
- Data quality assessment.
- Missing values investigation.
- Duplicate detection.
- Data cleaning and transformation.
- Post-cleaning validation.
- Exploratory data analysis.
- Statistical analysis.
- Data visualization.
- Answering the 22 assigned analytical questions.

## 5.2 Dynamic Web Application

The web application is designed to accept different CSV and Excel datasets.

Unlike a fixed analysis script, the application identifies the uploaded dataset structure dynamically and provides available operations according to its columns and data types.

Users can perform data exploration, cleaning, analysis, visualization, preprocessing, and export through the application interface.

The application is not restricted to the Stack Overflow dataset.

---

# 6. System Requirements

## 6.1 Functional Requirements

The system provides the following functionality:

| ID | Requirement |
|---|---|
| FR-01 | Upload CSV and Excel datasets. |
| FR-02 | Select worksheets from Excel workbooks. |
| FR-03 | Display dataset dimensions and previews. |
| FR-04 | Examine column names and data types. |
| FR-05 | Calculate descriptive statistics. |
| FR-06 | Detect missing values and duplicates. |
| FR-07 | Identify potential outliers. |
| FR-08 | Apply data cleaning operations. |
| FR-09 | Perform exploratory data analysis. |
| FR-10 | Generate interactive visualizations. |
| FR-11 | Apply preprocessing techniques. |
| FR-12 | Filter datasets using multiple conditions. |
| FR-13 | Detect and suggest data type conversions. |
| FR-14 | Generate data quality reports. |
| FR-15 | Export processed datasets and reports. |

## 6.2 Non-Functional Requirements

The system is designed to provide:

- Usability: A clear and consistent interface.
- Reliability: Validation of user inputs and operations.
- Maintainability: Organized application components.
- Flexibility: Support for different datasets.
- Performance: Efficient data manipulation using Python libraries.
- Compatibility: Access through modern web browsers.
- Responsiveness: Adaptation to different screen sizes.

---

# 7. Technologies and Tools

The following technologies are used in the project:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| SciPy | Scientific and statistical operations |
| Scikit-learn | Data preprocessing |
| Plotly | Interactive visualizations |
| Matplotlib | Statistical plotting support |
| HTML5 | Web page structure |
| CSS3 | Interface styling |
| JavaScript | Interactive interface behavior |
| Bootstrap 5 | Responsive interface components |
| Jupyter Notebook | Practical data analysis |
| Pytest | Automated testing |
| Git & GitHub | Version control and project management |

---

# 8. System Architecture

## 8.1 Architecture Overview

The application follows a modular Flask architecture.

The system separates application routing, business logic, data processing, and user interface components.

The main architectural components are:

1. Presentation Layer: HTML templates, CSS, and JavaScript.
2. Routing Layer: Flask Blueprints responsible for handling application requests.
3. Service Layer: Python services responsible for data processing and analytical operations.
4. Data Layer: Uploaded datasets, processed files, and generated exports.

## 8.2 Application Structure

The project is organized into the following main directories:

```text
Data-Investigation/
│
├── app/
│   ├── routes/
│   ├── services/
│   └── __init__.py
│
├── data/
│   ├── raw/
│   ├── uploads/
│   ├── processed/
│   ├── exports/
│   └── sample/
│
├── documentation/
│   ├── screenshots/
│   └── diagrams/
│
├── notebooks/
│   └── data_analysis.ipynb
│
├── reports/
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│
├── tests/
│
├── config.py
├── run.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 8.3 Application Factory

The application uses the Flask Application Factory pattern.

The `create_app()` function initializes the Flask application, loads configuration settings, creates the required directories, and registers the application Blueprints.

This approach improves organization and makes application testing easier.

## 8.4 Routing and Services

The routing layer handles incoming requests and communicates with the service layer.

The service layer contains reusable operations for:

- Loading datasets.
- Profiling data.
- Detecting quality issues.
- Cleaning data.
- Filtering records.
- Detecting data types.
- Performing statistical analysis.
- Generating visualizations.
- Creating reports.

---

# 9. System Implementation

The implementation is divided into several development stages.

## 9.1 Dataset Upload

The application accepts CSV and XLSX files.

After uploading an Excel workbook containing multiple worksheets, users can select the worksheet they want to investigate.

The application validates supported file extensions and applies a maximum upload size of 50 MB.

## 9.2 Dataset Exploration

After uploading a dataset, the application examines its basic structure.

The exploration process includes:

- Number of rows and columns.
- Dataset preview.
- Column names.
- Data types.
- Numeric and categorical variables.
- Descriptive statistics.
- Memory usage.

## 9.3 Data Quality Assessment

The platform investigates common data quality problems, including:

- Missing values.
- Duplicate records.
- Constant columns.
- Column-level completeness.
- Data type information.

Potential quality issues are presented through structured reports.

## 9.4 Data Cleaning

The cleaning component provides configurable operations such as:

- Removing duplicate records.
- Handling missing values.
- Filling missing values using statistical methods.
- Removing extra spaces.
- Standardizing text formatting.
- Handling potential outliers.
- Converting data values where appropriate.

Users can configure cleaning operations and review previews before applying changes.

## 9.5 Exploratory Data Analysis

The EDA component provides statistical summaries and analytical operations.

These include:

- Descriptive statistics.
- Frequency distributions.
- Grouped analysis.
- Aggregation operations.
- Correlation analysis.
- Relationships between variables.

## 9.6 Data Visualization

The application supports seven interactive visualization types:

1. Histogram.
2. Bar Chart.
3. Pie Chart.
4. Box Plot.
5. Scatter Plot.
6. Line Chart.
7. Correlation Heatmap.

Users select the visualization type and the required dataset columns.

## 9.7 Data Preprocessing

The preprocessing component prepares datasets for further analytical and machine learning tasks.

Supported techniques include:

**Missing Value Treatment**
- Mean Imputation.
- Median Imputation.
- Mode Imputation.
- Constant Value Imputation.

**Categorical Encoding**
- Label Encoding.
- One-Hot Encoding.

**Numerical Scaling**
- StandardScaler.
- MinMaxScaler.

The application provides configurable preprocessing operations based on the selected dataset columns.

## 9.8 Data Export

The application allows users to download:

- Processed datasets in CSV format.
- Processed datasets in Excel format.
- Generated PDF analysis reports.
- Interactive visualizations in HTML format.

---

# 10. Data Analysis Methodology

## 10.1 Dataset Description

The practical analytical component uses the Stack Overflow Developer Survey 2026.

The dataset contains information related to developers, including demographic characteristics, education, employment, professional experience, programming technologies, compensation, job satisfaction, and AI adoption.

The dataset is investigated through a structured analytical workflow.

## 10.2 Data Understanding

The first stage focuses on understanding the dataset before applying any cleaning operations.

This includes:

- Importing the required libraries.
- Loading the original workbook.
- Examining dataset dimensions.
- Reviewing sample records.
- Understanding column names.
- Identifying data types.
- Separating numerical and categorical variables.
- Calculating descriptive statistics.

## 10.3 Data Quality Assessment

The second stage identifies potential data quality issues.

The investigation includes:

- Missing values.
- Duplicate records.
- Hidden missing-value markers.
- Text inconsistencies.
- Incorrect data types.
- Invalid values.
- Potential numerical outliers using the Interquartile Range method.

An initial data quality report is generated to document the detected issues.

## 10.4 Data Cleaning

The cleaning stage applies appropriate transformations based on the identified problems.

These operations include:

- Removing unnecessary spaces.
- Standardizing text values.
- Handling missing-value markers.
- Removing duplicate records.
- Converting numerical columns.
- Investigating and handling invalid age values.
- Applying appropriate missing-value strategies.
- Reviewing compensation values.

The cleaned dataset is exported for further analysis.

## 10.5 Post-Cleaning Validation

After cleaning, the dataset is examined again to evaluate the effectiveness of the applied transformations.

The validation process includes:

- Checking dataset dimensions.
- Verifying duplicate removal.
- Comparing missing values before and after cleaning.
- Checking data types.
- Validating numerical ranges.
- Investigating remaining outliers.

A final data quality report is generated.

## 10.6 Exploratory Data Analysis

The final analytical stage examines patterns and relationships within the cleaned dataset.

It includes statistical analysis, frequency distributions, comparisons between groups, and visual exploration.

The study also addresses the 22 assigned analytical questions.

The questions are answered through appropriate calculations, tables, visualizations, and analytical interpretations.

---

# 11. Web Application Features

The application interface is organized into dedicated sections.

## 11.1 Dashboard

The Dashboard provides a summary of the active dataset.

It displays key indicators, dataset information, quality metrics, and quick access to frequently used tools.

**Screenshot:**

![Dashboard](screenshots/01_dashboard.png)

## 11.2 Upload Dataset

Users can upload CSV or Excel files and load their selected datasets into the application.

**Screenshot:**

![Upload Dataset](screenshots/02_upload_dataset.png)

## 11.3 Data Explorer

The Data Explorer provides an overview of dataset structure, sample records, column information, and descriptive statistics.

**Screenshot:**

![Data Explorer](screenshots/03_data_explorer.png)

## 11.4 Data Cleaning

The Data Cleaning interface allows users to configure operations for handling missing values, duplicates, text inconsistencies, and potential outliers.

**Screenshot:**

![Data Cleaning](screenshots/04_data_cleaning.png)

## 11.5 EDA & Insights

The EDA section provides statistical summaries and analytical operations for understanding the dataset.

**Screenshot:**

![EDA and Insights](screenshots/05_eda_insights.png)

## 11.6 Visualizations

Users can generate interactive charts to investigate distributions, comparisons, and relationships between variables.

**Screenshot:**

![Visualizations](screenshots/06_visualizations.png)

## 11.7 Data Preprocessing

This section provides missing-value treatment, categorical encoding, and numerical scaling operations.

**Screenshot:**

![Data Preprocessing](screenshots/07_preprocessing.png)

## 11.8 Quality Report

The Quality Report provides an overview of data completeness, duplicate records, column-level quality information, and potential issues.

**Screenshot:**

![Quality Report](screenshots/08_quality_report.png)

## 11.9 Advanced Filters

The Advanced Filters component allows users to build multiple filtering conditions using AND logic.

**Screenshot:**

![Advanced Filters](screenshots/09_advanced_filters.png)

## 11.10 Automatic Type Detection

This component examines dataset columns and suggests suitable data types, together with confidence information and conversion options.

**Screenshot:**

![Type Detection](screenshots/10_type_detection.png)

## 11.11 Export Center

The Export Center provides access to processed datasets, PDF reports, and generated visualization exports.

**Screenshot:**

![Export Center](screenshots/11_export_center.png)

---

# 12. Bonus Features

In addition to the main project requirements, the application includes additional features that improve its functionality.

## 12.1 Automated Data Quality Report

The application generates a structured report containing overall quality indicators and column-level information.

## 12.2 PDF Report Generation

Users can generate downloadable PDF reports containing dataset overviews, column information, and numerical statistics.

## 12.3 Advanced Data Filtering

Users can construct multiple filtering conditions to isolate records according to selected criteria.

## 12.4 Automatic Data Type Detection

The system examines column values and suggests suitable data types before applying conversions.

## 12.5 Modular Application Architecture

The application separates routes and reusable services to improve maintainability, organization, and testing.

---

# 13. Testing and Validation

Testing is an essential part of the development process.

The project uses Pytest to verify application functionality and important data processing operations.

## 13.1 Testing Approach

The testing process includes:

- Application initialization tests.
- Dashboard and route tests.
- Dataset upload tests.
- Excel worksheet selection tests.
- Data cleaning tests.
- Data preprocessing tests.
- Statistical analysis tests.
- Visualization tests.
- Data filtering tests.
- Bonus feature tests.
- Dataset export tests.

## 13.2 Automated Testing Results

The application test suite was executed using:

```bash
python -m pytest -v
```

**Recorded Test Results:**

| Metric | Result |
|---|---:|
| Total Tests | 59 |
| Passed Tests | 59 |
| Failed Tests | 0 |
| Test Status | Passed |

The recorded test execution completed successfully in approximately 2.81 seconds.

These results indicate that all 59 automated tests passed during the recorded test run.

---

# 14. Results and Discussion

The project demonstrates how data investigation tasks can be integrated into a single web application.

The practical analysis of the Stack Overflow Developer Survey demonstrates the application of data understanding, quality assessment, cleaning, validation, and exploratory analysis.

The web application extends these capabilities by providing a reusable environment for investigating different datasets.

The implemented features reduce the need to perform every operation manually through separate scripts and tools.

The additional reporting, filtering, and type detection features further improve the data preparation workflow.

The successful execution of the automated test suite provides evidence that the tested application components operate as expected.

---

# 15. Limitations

Despite its implemented functionality, the project has several limitations:

- Processing very large datasets may require additional memory and computational resources.
- Automatic type detection provides suggestions that may require user verification.
- Outlier detection requires interpretation based on the dataset context.
- The quality score is an indicative metric and does not represent every dimension of data quality.
- The application currently focuses on CSV and Excel file formats.

---

# 16. Future Improvements

Potential future improvements include:

1. Supporting additional dataset formats.
2. Introducing database connectivity.
3. Improving large dataset processing efficiency.
4. Adding more advanced statistical analysis methods.
5. Introducing automated analytical recommendations.
6. Improving data visualization customization.
7. Adding user authentication and workspace management.
8. Supporting cloud deployment.
9. Introducing automated machine learning preparation workflows.

---

# 17. Conclusion

Data Investigation provides an integrated solution for important stages of the data analysis process.

The project combines a practical data investigation study with a dynamic Flask web application that supports dataset upload, exploration, cleaning, statistical analysis, visualization, preprocessing, and export.

The implementation also includes additional capabilities such as automated quality reporting, PDF generation, advanced filtering, and automatic data type detection.

By integrating these functionalities into a single application, the project demonstrates the practical use of Python-based data analysis technologies and web development in building a reusable data investigation platform.

The project also provides an opportunity to apply data analysis concepts to a real-world survey dataset while developing a system that can be extended to other datasets.

---

# 18. References

1. Stack Overflow. (2026). *Stack Overflow Developer Survey*. https://survey.stackoverflow.co/
2. Python Software Foundation. *Python Documentation*. https://docs.python.org/3/
3. Flask Documentation. https://flask.palletsprojects.com/
4. Pandas Documentation. https://pandas.pydata.org/docs/
5. NumPy Documentation. https://numpy.org/doc/
6. Scikit-learn Documentation. https://scikit-learn.org/stable/
7. Plotly Python Documentation. https://plotly.com/python/
8. Bootstrap Documentation. https://getbootstrap.com/docs/5.3/
9. Pytest Documentation. https://docs.pytest.org/

---

**End of Project Documentation**

**Data Investigation — Automated Data Analysis & Visualization Platform**

**Prepared by:** Maria Ashraf Haleem  
**Student ID:** 20720236117  
**Supervisor:** Dr. Mohamed Elsayed