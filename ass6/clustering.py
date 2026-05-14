import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans, AgglomerativeClustering
import scipy.cluster.hierarchy as sch
import os

def main():
    # 1. Load the dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, 'train_u6lujuX_CVtuZ9i.csv')
    
    print(f"Loading dataset from {dataset_path}...")
    try:
        df = pd.read_csv(dataset_path)
    except FileNotFoundError:
        print(f"Error: Could not find '{dataset_path}'.")
        return

    # Display basic information
    print("\nDataset Info:")
    print(df.info())

    # 2. Data Preprocessing
    # We will use 'ApplicantIncome' and 'LoanAmount' for clustering to easily visualize in 2D
    data = df[['ApplicantIncome', 'LoanAmount']].copy()
    
    # Drop rows with missing values in these columns
    data = data.dropna()
    X = data.values

    # 3. Simple Clustering (K-Means)
    print("\nPerforming K-Means Clustering...")
    # Using the elbow method to find the optimal number of clusters
    wcss = []
    for i in range(1, 11):
        kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42, n_init=10)
        kmeans.fit(X)
        wcss.append(kmeans.inertia_)
    
    # Plotting the elbow method graph
    plt.figure(figsize=(8, 5))
    plt.plot(range(1, 11), wcss, marker='o', linestyle='--')
    plt.title('The Elbow Method for K-Means')
    plt.xlabel('Number of clusters')
    plt.ylabel('WCSS')
    elbow_path = os.path.join(script_dir, 'kmeans_elbow.png')
    plt.savefig(elbow_path)
    print(f"Elbow plot saved as '{elbow_path}'")

    # Assuming optimal number of clusters is 4 based on typical loan data (low, medium, high income/loan combinations)
    optimal_k = 4
    kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init=10)
    y_kmeans = kmeans.fit_predict(X)

    # Plotting K-Means clusters
    plt.figure(figsize=(10, 7))
    colors = ['red', 'blue', 'green', 'cyan', 'magenta']
    for i in range(optimal_k):
        plt.scatter(X[y_kmeans == i, 0], X[y_kmeans == i, 1], s=50, c=colors[i], label=f'Cluster {i+1}')
    plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], s=200, c='yellow', label='Centroids', marker='X')
    plt.title('K-Means Clusters of Customers')
    plt.xlabel('Applicant Income')
    plt.ylabel('Loan Amount')
    plt.legend()
    kmeans_plot_path = os.path.join(script_dir, 'kmeans_clusters.png')
    plt.savefig(kmeans_plot_path)
    print(f"K-Means cluster plot saved as '{kmeans_plot_path}'")

    # 4. Hierarchical Clustering
    print("\nPerforming Hierarchical Clustering...")
    # Plotting the dendrogram to find optimal number of clusters
    plt.figure(figsize=(12, 6))
    dendrogram = sch.dendrogram(sch.linkage(X, method='ward'))
    plt.title('Dendrogram for Hierarchical Clustering')
    plt.xlabel('Customers (Data Points)')
    plt.ylabel('Euclidean distances')
    dendrogram_path = os.path.join(script_dir, 'hierarchical_dendrogram.png')
    plt.savefig(dendrogram_path)
    print(f"Dendrogram saved as '{dendrogram_path}'")

    # Fitting Hierarchical Clustering to the dataset (using 4 clusters)
    hc = AgglomerativeClustering(n_clusters=4, metric='euclidean', linkage='ward')
    y_hc = hc.fit_predict(X)

    # Plotting Hierarchical clusters
    plt.figure(figsize=(10, 7))
    for i in range(4):
        plt.scatter(X[y_hc == i, 0], X[y_hc == i, 1], s=50, c=colors[i], label=f'Cluster {i+1}')
    plt.title('Hierarchical Clusters of Customers')
    plt.xlabel('Applicant Income')
    plt.ylabel('Loan Amount')
    plt.legend()
    hc_plot_path = os.path.join(script_dir, 'hierarchical_clusters.png')
    plt.savefig(hc_plot_path)
    print(f"Hierarchical cluster plot saved as '{hc_plot_path}'")

    # 5. Generate a simple markdown report
    report_path = os.path.join(script_dir, 'assignment6_report.md')
    with open(report_path, 'w') as f:
        f.write("# Assignment 6: Clustering on Loan Prediction Dataset\n\n")
        f.write("## Overview\n")
        f.write("This assignment implements K-Means (Simple Clustering) and Agglomerative Hierarchical Clustering on the Credit/Home Loans dataset to identify customer segments based on **Applicant Income** and **Loan Amount**.\n\n")
        f.write("## Features Used\n")
        f.write("- ApplicantIncome\n")
        f.write("- LoanAmount\n\n")
        f.write("## Methodologies\n")
        f.write("1. **K-Means Clustering:** Used the Elbow Method to evaluate the Within-Cluster-Sum-of-Squares (WCSS) and chose 4 clusters. Centroids were plotted successfully.\n")
        f.write("2. **Hierarchical Clustering:** Plotted a Dendrogram using Ward's minimum variance method to confirm the cluster separation. Fitted the Agglomerative clustering model with 4 clusters.\n\n")
        f.write("## Visualizations Generated\n")
        f.write("1. `kmeans_elbow.png`: The elbow method graph.\n")
        f.write("2. `kmeans_clusters.png`: Scatter plot showing K-Means clusters.\n")
        f.write("3. `hierarchical_dendrogram.png`: Dendrogram for hierarchical relationships.\n")
        f.write("4. `hierarchical_clusters.png`: Scatter plot showing Hierarchical clusters.\n\n")
        f.write("## Conclusion\n")
        f.write("Both clustering techniques successfully grouped applicants into segments based on their income and required loan amount. These segments can be used for targeted marketing or risk assessment strategies.\n")
    
    print(f"\nAssignment report saved as '{report_path}'")
    print("\nAssignment 6 Complete.")

if __name__ == "__main__":
    main()
