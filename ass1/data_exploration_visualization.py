from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="Set2")


def save_chart(filename: str) -> None:
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=180, bbox_inches="tight")
    plt.close()


def analyze_sales_data() -> dict:
    sales = pd.read_csv(BASE_DIR / "sales_data_sample.csv", encoding="latin1")
    sales["ORDERDATE"] = pd.to_datetime(sales["ORDERDATE"])
    sales["MONTH"] = sales["ORDERDATE"].dt.to_period("M").astype(str)

    summary = {
        "rows": len(sales),
        "columns": len(sales.columns),
        "missing_values": int(sales.isna().sum().sum()),
        "total_sales": float(sales["SALES"].sum()),
        "average_order_line_sales": float(sales["SALES"].mean()),
        "top_country": sales.groupby("COUNTRY")["SALES"].sum().idxmax(),
        "top_productline": sales.groupby("PRODUCTLINE")["SALES"].sum().idxmax(),
        "largest_dealsize": sales["DEALSIZE"].value_counts().idxmax(),
    }

    country_sales = sales.groupby("COUNTRY", as_index=False)["SALES"].sum()
    country_sales = country_sales.sort_values("SALES", ascending=False).head(10)
    plt.figure(figsize=(10, 5))
    sns.barplot(data=country_sales, x="SALES", y="COUNTRY")
    plt.title("Top 10 Countries by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("Country")
    save_chart("sales_top_countries.png")

    product_sales = sales.groupby("PRODUCTLINE", as_index=False)["SALES"].sum()
    product_sales = product_sales.sort_values("SALES", ascending=False)
    plt.figure(figsize=(10, 5))
    sns.barplot(data=product_sales, x="SALES", y="PRODUCTLINE")
    plt.title("Sales by Product Line")
    plt.xlabel("Total Sales")
    plt.ylabel("Product Line")
    save_chart("sales_by_product_line.png")

    monthly_sales = sales.groupby("MONTH", as_index=False)["SALES"].sum()
    plt.figure(figsize=(12, 5))
    sns.lineplot(data=monthly_sales, x="MONTH", y="SALES", marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=60, ha="right")
    save_chart("sales_monthly_trend.png")

    plt.figure(figsize=(7, 5))
    sns.countplot(data=sales, x="DEALSIZE", order=["Small", "Medium", "Large"])
    plt.title("Deal Size Distribution")
    plt.xlabel("Deal Size")
    plt.ylabel("Number of Order Lines")
    save_chart("sales_deal_size_distribution.png")

    numeric_sales = sales[["QUANTITYORDERED", "PRICEEACH", "SALES", "MSRP"]]
    plt.figure(figsize=(7, 5))
    sns.heatmap(numeric_sales.corr(), annot=True, cmap="YlGnBu", fmt=".2f")
    plt.title("Sales Dataset Numeric Correlation")
    save_chart("sales_correlation_heatmap.png")

    return summary


def analyze_student_data() -> dict:
    students = pd.read_csv(BASE_DIR / "StudentsPerformance.csv")
    score_cols = ["math score", "reading score", "writing score"]
    students[score_cols] = students[score_cols].apply(pd.to_numeric)
    students["average score"] = students[score_cols].mean(axis=1)

    summary = {
        "rows": len(students),
        "columns": len(students.columns),
        "missing_values": int(students.isna().sum().sum()),
        "math_mean": float(students["math score"].mean()),
        "reading_mean": float(students["reading score"].mean()),
        "writing_mean": float(students["writing score"].mean()),
        "top_parent_education": students.groupby("parental level of education")[
            "average score"
        ].mean().idxmax(),
        "prep_completed_average": float(
            students.loc[
                students["test preparation course"] == "completed", "average score"
            ].mean()
        ),
        "prep_none_average": float(
            students.loc[
                students["test preparation course"] == "none", "average score"
            ].mean()
        ),
    }

    gender_scores = students.groupby("gender", as_index=False)[score_cols].mean()
    gender_scores_melted = gender_scores.melt(
        id_vars="gender", var_name="subject", value_name="average score"
    )
    plt.figure(figsize=(8, 5))
    sns.barplot(data=gender_scores_melted, x="subject", y="average score", hue="gender")
    plt.title("Average Subject Scores by Gender")
    plt.xlabel("Subject")
    plt.ylabel("Average Score")
    save_chart("students_scores_by_gender.png")

    plt.figure(figsize=(8, 5))
    sns.boxplot(
        data=students,
        x="test preparation course",
        y="average score",
        order=["none", "completed"],
    )
    plt.title("Average Score by Test Preparation Course")
    plt.xlabel("Test Preparation Course")
    plt.ylabel("Average Score")
    save_chart("students_test_preparation_boxplot.png")

    parent_scores = students.groupby("parental level of education", as_index=False)[
        "average score"
    ].mean()
    parent_scores = parent_scores.sort_values("average score", ascending=False)
    plt.figure(figsize=(10, 5))
    sns.barplot(data=parent_scores, x="average score", y="parental level of education")
    plt.title("Average Score by Parental Education")
    plt.xlabel("Average Score")
    plt.ylabel("Parental Level of Education")
    save_chart("students_parental_education.png")

    plt.figure(figsize=(7, 5))
    sns.scatterplot(
        data=students,
        x="reading score",
        y="writing score",
        hue="test preparation course",
        alpha=0.75,
    )
    plt.title("Reading Score vs Writing Score")
    plt.xlabel("Reading Score")
    plt.ylabel("Writing Score")
    save_chart("students_reading_writing_scatter.png")

    plt.figure(figsize=(7, 5))
    sns.heatmap(students[score_cols + ["average score"]].corr(), annot=True, cmap="YlGnBu", fmt=".2f")
    plt.title("Student Score Correlation")
    save_chart("students_correlation_heatmap.png")

    return summary


def write_summary(sales_summary: dict, student_summary: dict) -> None:
    report = f"""# Assignment 1: Data Exploration and Visualization

## Objective

The objective of this assignment is to perform data exploration and visualization on two different datasets. The first dataset contains sales transactions, while the second dataset contains student academic performance records.

## Dataset 1: Sales Data

### Dataset Overview

- File used: `sales_data_sample.csv`
- Number of rows: {sales_summary["rows"]}
- Number of columns: {sales_summary["columns"]}
- Total missing values: {sales_summary["missing_values"]}
- Total sales amount: {sales_summary["total_sales"]:,.2f}
- Average sales per order line: {sales_summary["average_order_line_sales"]:,.2f}

### Visualizations Created

1. Top 10 countries by sales: `charts/sales_top_countries.png`
2. Sales by product line: `charts/sales_by_product_line.png`
3. Monthly sales trend: `charts/sales_monthly_trend.png`
4. Deal size distribution: `charts/sales_deal_size_distribution.png`
5. Correlation heatmap: `charts/sales_correlation_heatmap.png`

### Observations

- The highest sales contribution comes from **{sales_summary["top_country"]}**.
- The strongest product category by revenue is **{sales_summary["top_productline"]}**.
- The most frequent deal size is **{sales_summary["largest_dealsize"]}**.
- The monthly trend chart shows that sales are not constant across time, so seasonality and monthly demand changes should be considered in business planning.
- The correlation heatmap helps identify how order quantity, listed price, MSRP, and final sales amount are related.

## Dataset 2: Student Performance Data

### Dataset Overview

- File used: `StudentsPerformance.csv`
- Number of rows: {student_summary["rows"]}
- Number of columns after adding average score: {student_summary["columns"]}
- Total missing values: {student_summary["missing_values"]}
- Average math score: {student_summary["math_mean"]:.2f}
- Average reading score: {student_summary["reading_mean"]:.2f}
- Average writing score: {student_summary["writing_mean"]:.2f}

### Visualizations Created

1. Average subject scores by gender: `charts/students_scores_by_gender.png`
2. Average score by test preparation course: `charts/students_test_preparation_boxplot.png`
3. Average score by parental education: `charts/students_parental_education.png`
4. Reading score vs writing score scatter plot: `charts/students_reading_writing_scatter.png`
5. Student score correlation heatmap: `charts/students_correlation_heatmap.png`

### Observations

- Students whose parents have **{student_summary["top_parent_education"]}** show the highest average score group.
- Students who completed the test preparation course have an average score of **{student_summary["prep_completed_average"]:.2f}**, compared with **{student_summary["prep_none_average"]:.2f}** for students who did not complete it.
- Reading and writing scores have a strong positive relationship, which is visible in both the scatter plot and correlation heatmap.
- The boxplot shows that test preparation is associated with better overall performance.
- Comparing subject scores by gender helps identify differences across math, reading, and writing performance.

## Conclusion

Both datasets show how exploratory data analysis can convert raw data into useful information. The sales dataset helps identify revenue patterns by geography, product line, month, and deal size. The student performance dataset shows how academic scores vary by gender, parental education, and test preparation status. Visualizations make these patterns easier to understand and support better decision making.
"""
    (BASE_DIR / "assignment1_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    sales_summary = analyze_sales_data()
    student_summary = analyze_student_data()
    write_summary(sales_summary, student_summary)
    print("Assignment completed.")
    print(f"Charts saved in: {CHART_DIR}")
    print(f"Report saved as: {BASE_DIR / 'assignment1_report.md'}")


if __name__ == "__main__":
    main()
