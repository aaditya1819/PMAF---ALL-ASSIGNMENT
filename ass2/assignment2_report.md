# Assignment 2: Data Cleaning and Pre Processing

## Objective

The objective of this assignment is to perform data cleaning and preprocessing on different datasets. The work includes handling missing values, removing duplicate records, converting data types, standardizing column names, cleaning categorical data, and creating useful derived features for future analysis or modeling.

## Dataset: Sales Data

### Dataset Overview

- Input file: `sales_data_sample.csv`
- Cleaned output file: `cleaned_data/sales_data_cleaned.csv`
- Original rows: 2823
- Original columns: 25
- Original missing values: 5157
- Original duplicate rows: 0
- Cleaned rows: 2823
- Cleaned columns: 30
- Missing values after cleaning: 0
- Duplicate rows after cleaning: 0

### Cleaning and Preprocessing Steps

- Standardized column names to lowercase.
- Removed duplicate records.
- Converted order date into datetime format.
- Converted numeric transaction columns into numeric data types.
- Trimmed extra spaces from text columns.
- Filled optional address fields with 'Not Available'.
- Removed rows missing required order, quantity, price, sales, or date values.
- Created year, month, quarter, revenue per unit, and discount from MSRP features.

## Dataset: Student Performance Data

### Dataset Overview

- Input file: `StudentsPerformance.csv`
- Cleaned output file: `cleaned_data/students_performance_cleaned.csv`
- Original rows: 1000
- Original columns: 8
- Original missing values: 0
- Original duplicate rows: 0
- Cleaned rows: 1000
- Cleaned columns: 12
- Missing values after cleaning: 0
- Duplicate rows after cleaning: 0

### Cleaning and Preprocessing Steps

- Standardized column names into lowercase snake_case format.
- Removed duplicate records.
- Converted score columns into numeric data types.
- Clipped score values to the valid 0 to 100 range.
- Filled missing numeric values with median scores.
- Cleaned categorical values by trimming spaces and converting text to lowercase.
- Filled missing categorical values with the most frequent category.
- Created average score, total score, pass/fail result, and test preparation flag features.


## Importance of Data Cleaning and Preprocessing

Data cleaning improves dataset quality by correcting missing, duplicate, inconsistent, or wrongly typed values. Preprocessing converts raw data into a more usable format, making it easier to analyze and reducing errors during visualization, reporting, or machine learning.

## Conclusion

Two different datasets were cleaned and preprocessed successfully. The sales dataset was prepared by handling missing address fields, fixing date and numeric columns, and creating time and revenue features. The student performance dataset was prepared by standardizing categorical data, validating score columns, and creating academic performance features. Both cleaned datasets are saved in the `cleaned_data` folder.
