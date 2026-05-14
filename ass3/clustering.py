import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans, AgglomerativeClustering
import scipy.cluster.hierarchy as sch
from sklearn.preprocessing import StandardScaler
import os

def main():
    # 1. Load the dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, 'cereal.csv')
    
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
    # We will use 'sugars' and 'rating' for clustering to visualize in 2D
    # Replacing missing/invalid values (-1) with NaN, then dropping them
    df = df.replace(-1, np.nan)
    data = df[['sugars', 'rating']].copy()
    data = data.dropna()
    
    X = data.values

    # Feature Scaling (Important for distances)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 3. Simple Clustering (K-Means)
    print("\nPerforming K-Means Clustering...")
    wcss = []
    for i in range(1, 11):
        kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        wcss.append(kmeans.inertia_)
    
    # Plotting the elbow method graph
    plt.figure(figsize=(8, 5))
    plt.plot(range(1, 11), wcss, marker='o', linestyle='--')
    plt.title('The Elbow Method for K-Means (Cereal Dataset)')
    plt.xlabel('Number of clusters')
    plt.ylabel('WCSS')
    elbow_path = os.path.join(script_dir, 'kmeans_elbow.png')
    plt.savefig(elbow_path)
    print(f"Elbow plot saved as '{elbow_path}'")

    optimal_k = 3
    kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init=10)
    y_kmeans = kmeans.fit_predict(X_scaled)

    # Plotting K-Means clusters (Inverse transform to show original scale)
    plt.figure(figsize=(10, 7))
    colors = ['red', 'blue', 'green', 'cyan', 'magenta']
    for i in range(optimal_k):
        plt.scatter(X[y_kmeans == i, 0], X[y_kmeans == i, 1], s=50, c=colors[i], label=f'Cluster {i+1}')
    
    centroids_orig = scaler.inverse_transform(kmeans.cluster_centers_)
    plt.scatter(centroids_orig[:, 0], centroids_orig[:, 1], s=200, c='yellow', label='Centroids', marker='X')
    plt.title('K-Means Clusters of Cereals')
    plt.xlabel('Sugars (grams)')
    plt.ylabel('Nutritional Rating')
    plt.legend()
    kmeans_plot_path = os.path.join(script_dir, 'kmeans_clusters.png')
    plt.savefig(kmeans_plot_path)
    print(f"K-Means cluster plot saved as '{kmeans_plot_path}'")

    # 4. Hierarchical Clustering
    print("\nPerforming Hierarchical Clustering...")
    # Plotting the dendrogram
    plt.figure(figsize=(12, 6))
    dendrogram = sch.dendrogram(sch.linkage(X_scaled, method='ward'))
    plt.title('Dendrogram for Hierarchical Clustering (Cereals)')
    plt.xlabel('Cereals')
    plt.ylabel('Euclidean distances')
    dendrogram_path = os.path.join(script_dir, 'hierarchical_dendrogram.png')
    plt.savefig(dendrogram_path)
    print(f"Dendrogram saved as '{dendrogram_path}'")

    # Fitting Hierarchical Clustering
    hc = AgglomerativeClustering(n_clusters=optimal_k, metric='euclidean', linkage='ward')
    y_hc = hc.fit_predict(X_scaled)

    # Plotting Hierarchical clusters
    plt.figure(figsize=(10, 7))
    for i in range(optimal_k):
        plt.scatter(X[y_hc == i, 0], X[y_hc == i, 1], s=50, c=colors[i], label=f'Cluster {i+1}')
    plt.title('Hierarchical Clusters of Cereals')
    plt.xlabel('Sugars (grams)')
    plt.ylabel('Nutritional Rating')
    plt.legend()
    hc_plot_path = os.path.join(script_dir, 'hierarchical_clusters.png')
    plt.savefig(hc_plot_path)
    print(f"Hierarchical cluster plot saved as '{hc_plot_path}'")

    # 5. Generate a simple markdown report
    report_path = os.path.join(script_dir, 'assignment3_report.md')
    with open(report_path, 'w') as f:
        f.write("# Assignment 3: Clustering on Cereal Dataset\n\n")
        f.write("## Overview\n")
        f.write("This assignment implements K-Means (Simple Clustering) and Agglomerative Hierarchical Clustering on the Cereal dataset to identify segments based on **Sugars** and **Nutritional Rating**.\n\n")
        f.write("## Methodologies\n")
        f.write("1. **Data Preprocessing:** Handled missing values (represented as -1) and applied StandardScaler to ensure proper distance calculation.\n")
        f.write("2. **K-Means Clustering:** Used the Elbow Method and identified 3 as the optimal number of clusters.\n")
        f.write("3. **Hierarchical Clustering:** Plotted a Dendrogram using Ward's method. Fitted the Agglomerative clustering model with 3 clusters.\n\n")
        f.write("## Visualizations Generated\n")
        f.write("1. `kmeans_elbow.png`: The elbow method graph.\n")
        f.write("2. `kmeans_clusters.png`: Scatter plot showing K-Means clusters.\n")
        f.write("3. `hierarchical_dendrogram.png`: Dendrogram for hierarchical relationships.\n")
        f.write("4. `hierarchical_clusters.png`: Scatter plot showing Hierarchical clusters.\n")
    
    print(f"\nAssignment report saved as '{report_path}'")
    print("\nAssignment 3 Complete.")

if __name__ == "__main__":
    main()
