from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "cleaned_data"
OUTPUT_DIR.mkdir(exist_ok=True)


def missing_table(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.isna()
        .sum()
        .rename("missing_values")
        .reset_index()
        .rename(columns={"index": "column"})
        .query("missing_values > 0")
        .sort_values("missing_values", ascending=False)
    )


def clean_sales_data() -> dict:
    sales = pd.read_csv(BASE_DIR / "sales_data_sample.csv", encoding="latin1")
    original_rows = len(sales)
    original_columns = len(sales.columns)
    original_missing = int(sales.isna().sum().sum())
    original_duplicates = int(sales.duplicated().sum())

    cleaned = sales.copy()
    cleaned.columns = cleaned.columns.str.lower()
    cleaned = cleaned.drop_duplicates()

    cleaned["orderdate"] = pd.to_datetime(cleaned["orderdate"], errors="coerce")
    cleaned["year"] = cleaned["orderdate"].dt.year
    cleaned["month"] = cleaned["orderdate"].dt.month
    cleaned["quarter"] = cleaned["orderdate"].dt.quarter

    numeric_cols = [
        "quantityordered",
        "priceeach",
        "orderlinenumber",
        "sales",
        "qtr_id",
        "month_id",
        "year_id",
        "msrp",
    ]
    for col in numeric_cols:
        cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")

    text_cols = cleaned.select_dtypes(include="object").columns
    for col in text_cols:
        cleaned[col] = cleaned[col].str.strip()

    cleaned["addressline2"] = cleaned["addressline2"].fillna("Not Available")
    cleaned["state"] = cleaned["state"].fillna("Not Available")
    cleaned["postalcode"] = cleaned["postalcode"].fillna("Not Available")
    cleaned["territory"] = cleaned["territory"].fillna("Not Available")

    required_cols = ["ordernumber", "quantityordered", "priceeach", "sales", "orderdate"]
    cleaned = cleaned.dropna(subset=required_cols)

    cleaned["revenue_per_unit"] = (cleaned["sales"] / cleaned["quantityordered"]).round(2)
    cleaned["discount_from_msrp"] = (cleaned["msrp"] - cleaned["priceeach"]).round(2)

    cleaned.to_csv(OUTPUT_DIR / "sales_data_cleaned.csv", index=False)

    return {
        "name": "Sales Data",
        "file": "sales_data_sample.csv",
        "output": "cleaned_data/sales_data_cleaned.csv",
        "original_rows": original_rows,
        "original_columns": original_columns,
        "original_missing": original_missing,
        "original_duplicates": original_duplicates,
        "cleaned_rows": len(cleaned),
        "cleaned_columns": len(cleaned.columns),
        "cleaned_missing": int(cleaned.isna().sum().sum()),
        "cleaned_duplicates": int(cleaned.duplicated().sum()),
        "steps": [
            "Standardized column names to lowercase.",
            "Removed duplicate records.",
            "Converted order date into datetime format.",
            "Converted numeric transaction columns into numeric data types.",
            "Trimmed extra spaces from text columns.",
            "Filled optional address fields with 'Not Available'.",
            "Removed rows missing required order, quantity, price, sales, or date values.",
            "Created year, month, quarter, revenue per unit, and discount from MSRP features.",
        ],
    }


def clean_student_data() -> dict:
    students = pd.read_csv(BASE_DIR / "StudentsPerformance.csv")
    original_rows = len(students)
    original_columns = len(students.columns)
    original_missing = int(students.isna().sum().sum())
    original_duplicates = int(students.duplicated().sum())

    cleaned = students.copy()
    cleaned.columns = (
        cleaned.columns.str.lower()
        .str.strip()
        .str.replace("/", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )
    cleaned = cleaned.drop_duplicates()

    score_cols = ["math_score", "reading_score", "writing_score"]
    for col in score_cols:
        cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")
        cleaned[col] = cleaned[col].clip(lower=0, upper=100)
        cleaned[col] = cleaned[col].fillna(cleaned[col].median())

    text_cols = cleaned.select_dtypes(include="object").columns
    for col in text_cols:
        cleaned[col] = cleaned[col].str.strip().str.lower()
        cleaned[col] = cleaned[col].fillna(cleaned[col].mode()[0])

    cleaned["average_score"] = cleaned[score_cols].mean(axis=1).round(2)
    cleaned["total_score"] = cleaned[score_cols].sum(axis=1)
    cleaned["result"] = cleaned["average_score"].apply(lambda value: "pass" if value >= 40 else "fail")
    cleaned["test_preparation_completed"] = (
        cleaned["test_preparation_course"].eq("completed").astype(int)
    )

    cleaned.to_csv(OUTPUT_DIR / "students_performance_cleaned.csv", index=False)

    return {
        "name": "Student Performance Data",
        "file": "StudentsPerformance.csv",
        "output": "cleaned_data/students_performance_cleaned.csv",
        "original_rows": original_rows,
        "original_columns": original_columns,
        "original_missing": original_missing,
        "original_duplicates": original_duplicates,
        "cleaned_rows": len(cleaned),
        "cleaned_columns": len(cleaned.columns),
        "cleaned_missing": int(cleaned.isna().sum().sum()),
        "cleaned_duplicates": int(cleaned.duplicated().sum()),
        "steps": [
            "Standardized column names into lowercase snake_case format.",
            "Removed duplicate records.",
            "Converted score columns into numeric data types.",
            "Clipped score values to the valid 0 to 100 range.",
            "Filled missing numeric values with median scores.",
            "Cleaned categorical values by trimming spaces and converting text to lowercase.",
            "Filled missing categorical values with the most frequent category.",
            "Created average score, total score, pass/fail result, and test preparation flag features.",
        ],
    }


def write_report(sales_summary: dict, student_summary: dict) -> None:
    sections = []
    for summary in [sales_summary, student_summary]:
        steps = "\n".join(f"- {step}" for step in summary["steps"])
        sections.append(
            f"""## Dataset: {summary["name"]}

### Dataset Overview

- Input file: `{summary["file"]}`
- Cleaned output file: `{summary["output"]}`
- Original rows: {summary["original_rows"]}
- Original columns: {summary["original_columns"]}
- Original missing values: {summary["original_missing"]}
- Original duplicate rows: {summary["original_duplicates"]}
- Cleaned rows: {summary["cleaned_rows"]}
- Cleaned columns: {summary["cleaned_columns"]}
- Missing values after cleaning: {summary["cleaned_missing"]}
- Duplicate rows after cleaning: {summary["cleaned_duplicates"]}

### Cleaning and Preprocessing Steps

{steps}

"""
        )

    report = f"""# Assignment 2: Data Cleaning and Pre Processing

## Objective

The objective of this assignment is to perform data cleaning and preprocessing on different datasets. The work includes handling missing values, removing duplicate records, converting data types, standardizing column names, cleaning categorical data, and creating useful derived features for future analysis or modeling.

{"".join(sections)}
## Importance of Data Cleaning and Preprocessing

Data cleaning improves dataset quality by correcting missing, duplicate, inconsistent, or wrongly typed values. Preprocessing converts raw data into a more usable format, making it easier to analyze and reducing errors during visualization, reporting, or machine learning.

## Conclusion

Two different datasets were cleaned and preprocessed successfully. The sales dataset was prepared by handling missing address fields, fixing date and numeric columns, and creating time and revenue features. The student performance dataset was prepared by standardizing categorical data, validating score columns, and creating academic performance features. Both cleaned datasets are saved in the `cleaned_data` folder.
"""
    (BASE_DIR / "assignment2_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    sales_summary = clean_sales_data()
    student_summary = clean_student_data()
    write_report(sales_summary, student_summary)
    print("Data cleaning and preprocessing completed.")
    print(f"Report saved: {BASE_DIR / 'assignment2_report.md'}")
    print(f"Cleaned files saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
