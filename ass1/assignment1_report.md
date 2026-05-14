# Assignment 1: Data Exploration and Visualization

## Objective

The objective of this assignment is to perform data exploration and visualization on two different datasets. The first dataset contains sales transactions, while the second dataset contains student academic performance records.

## Dataset 1: Sales Data

### Dataset Overview

- File used: `sales_data_sample.csv`
- Number of rows: 2823
- Number of columns: 26
- Total missing values: 5157
- Total sales amount: 10,032,628.85
- Average sales per order line: 3,553.89

### Visualizations Created

1. Top 10 countries by sales: `charts/sales_top_countries.png`
2. Sales by product line: `charts/sales_by_product_line.png`
3. Monthly sales trend: `charts/sales_monthly_trend.png`
4. Deal size distribution: `charts/sales_deal_size_distribution.png`
5. Correlation heatmap: `charts/sales_correlation_heatmap.png`

### Observations

- The highest sales contribution comes from **USA**.
- The strongest product category by revenue is **Classic Cars**.
- The most frequent deal size is **Medium**.
- The monthly trend chart shows that sales are not constant across time, so seasonality and monthly demand changes should be considered in business planning.
- The correlation heatmap helps identify how order quantity, listed price, MSRP, and final sales amount are related.

## Dataset 2: Student Performance Data

### Dataset Overview

- File used: `StudentsPerformance.csv`
- Number of rows: 1000
- Number of columns after adding average score: 9
- Total missing values: 0
- Average math score: 66.09
- Average reading score: 69.17
- Average writing score: 68.05

### Visualizations Created

1. Average subject scores by gender: `charts/students_scores_by_gender.png`
2. Average score by test preparation course: `charts/students_test_preparation_boxplot.png`
3. Average score by parental education: `charts/students_parental_education.png`
4. Reading score vs writing score scatter plot: `charts/students_reading_writing_scatter.png`
5. Student score correlation heatmap: `charts/students_correlation_heatmap.png`

### Observations

- Students whose parents have **master's degree** show the highest average score group.
- Students who completed the test preparation course have an average score of **72.67**, compared with **65.04** for students who did not complete it.
- Reading and writing scores have a strong positive relationship, which is visible in both the scatter plot and correlation heatmap.
- The boxplot shows that test preparation is associated with better overall performance.
- Comparing subject scores by gender helps identify differences across math, reading, and writing performance.

## Conclusion

Both datasets show how exploratory data analysis can convert raw data into useful information. The sales dataset helps identify revenue patterns by geography, product line, month, and deal size. The student performance dataset shows how academic scores vary by gender, parental education, and test preparation status. Visualizations make these patterns easier to understand and support better decision making.
