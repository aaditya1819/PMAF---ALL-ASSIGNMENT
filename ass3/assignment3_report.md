# Assignment 3: Clustering on Cereal Dataset

## Overview
This assignment implements K-Means (Simple Clustering) and Agglomerative Hierarchical Clustering on the Cereal dataset to identify segments based on **Sugars** and **Nutritional Rating**.

## Methodologies
1. **Data Preprocessing:** Handled missing values (represented as -1) and applied StandardScaler to ensure proper distance calculation.
2. **K-Means Clustering:** Used the Elbow Method and identified 3 as the optimal number of clusters.
3. **Hierarchical Clustering:** Plotted a Dendrogram using Ward's method. Fitted the Agglomerative clustering model with 3 clusters.

## Visualizations Generated
1. `kmeans_elbow.png`: The elbow method graph.
2. `kmeans_clusters.png`: Scatter plot showing K-Means clusters.
3. `hierarchical_dendrogram.png`: Dendrogram for hierarchical relationships.
4. `hierarchical_clusters.png`: Scatter plot showing Hierarchical clusters.
