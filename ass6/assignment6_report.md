# Assignment 6: Clustering on Loan Prediction Dataset

## Overview
This assignment implements K-Means (Simple Clustering) and Agglomerative Hierarchical Clustering on the Credit/Home Loans dataset to identify customer segments based on **Applicant Income** and **Loan Amount**.

## Features Used
- ApplicantIncome
- LoanAmount

## Methodologies
1. **K-Means Clustering:** Used the Elbow Method to evaluate the Within-Cluster-Sum-of-Squares (WCSS) and chose 4 clusters. Centroids were plotted successfully.
2. **Hierarchical Clustering:** Plotted a Dendrogram using Ward's minimum variance method to confirm the cluster separation. Fitted the Agglomerative clustering model with 4 clusters.

## Visualizations Generated
1. `kmeans_elbow.png`: The elbow method graph.
2. `kmeans_clusters.png`: Scatter plot showing K-Means clusters.
3. `hierarchical_dendrogram.png`: Dendrogram for hierarchical relationships.
4. `hierarchical_clusters.png`: Scatter plot showing Hierarchical clusters.

## Conclusion
Both clustering techniques successfully grouped applicants into segments based on their income and required loan amount. These segments can be used for targeted marketing or risk assessment strategies.
