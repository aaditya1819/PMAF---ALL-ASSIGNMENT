import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import confusion_matrix, accuracy_score, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
import os

def main():
    # 1. Load the dataset
    # Get the directory of the current script to find the dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, 'diabetes.csv')
    
    print(f"Loading dataset from {dataset_path}...")
    try:
        df = pd.read_csv(dataset_path)
    except FileNotFoundError:
        print(f"Error: Could not find '{dataset_path}'. Please ensure the CSV file is in the same directory.")
        return

    # Display basic information
    print("\nDataset Info:")
    print(df.info())
    print("\nFirst 5 rows:")
    print(df.head())

    # 2. Data Preprocessing
    # Features (X) and Target (y)
    X = df.drop('Outcome', axis=1).values
    y = df['Outcome'].values
    
    feature_names = df.drop('Outcome', axis=1).columns.tolist()

    # Splitting the dataset into the Training set and Test set (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)

    # Note: Decision Trees do not strictly require feature scaling.
    
    # 3. Model Training
    print("\nTraining Decision Tree Model...")
    classifier = DecisionTreeClassifier(criterion='entropy', random_state=42, max_depth=5)
    classifier.fit(X_train, y_train)

    # 4. Predictions
    y_pred = classifier.predict(X_test)

    # 5. Model Evaluation
    print("\n--- Model Evaluation ---")
    cm = confusion_matrix(y_test, y_pred)
    acc = accuracy_score(y_test, y_pred)
    
    print(f"Accuracy Score: {acc * 100:.2f}%")
    print("\nConfusion Matrix:")
    print(cm)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # 6. Plotting the confusion matrix
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Greens', 
                xticklabels=['Negative (0)', 'Positive (1)'], 
                yticklabels=['Negative (0)', 'Positive (1)'])
    plt.ylabel('Actual Label')
    plt.xlabel('Predicted Label')
    plt.title('Confusion Matrix - Decision Tree')
    
    cm_plot_path = os.path.join(script_dir, 'confusion_matrix.png')
    plt.savefig(cm_plot_path)
    print(f"\nConfusion matrix plot saved as '{cm_plot_path}'")
    
    # 7. Plotting the Decision Tree
    plt.figure(figsize=(20,10))
    plot_tree(classifier, feature_names=feature_names, class_names=['Negative', 'Positive'], filled=True, rounded=True, fontsize=10)
    tree_plot_path = os.path.join(script_dir, 'decision_tree_plot.png')
    plt.savefig(tree_plot_path)
    print(f"Decision Tree plot saved as '{tree_plot_path}'")

    # 8. Generate a simple markdown report
    report_path = os.path.join(script_dir, 'assignment5_report.md')
    with open(report_path, 'w') as f:
        f.write("# Assignment 5: Decision Tree on Diabetes Dataset\n\n")
        f.write("## Overview\n")
        f.write("This assignment implements a Decision Tree Classifier to predict the onset of diabetes based on diagnostic measures.\n\n")
        f.write("## Model Performance\n")
        f.write(f"- **Accuracy:** {acc * 100:.2f}%\n\n")
        f.write("### Confusion Matrix\n")
        f.write("```text\n")
        f.write(f"{cm}\n")
        f.write("```\n\n")
        f.write("### Classification Report\n")
        f.write("```text\n")
        f.write(f"{classification_report(y_test, y_pred)}\n")
        f.write("```\n\n")
        f.write("## Conclusion\n")
        f.write("The decision tree model successfully learned patterns to classify diabetes outcomes. Decision tree depth was limited to 5 to prevent overfitting.")
    
    print(f"Assignment report saved as '{report_path}'")
    print("\nAssignment 5 Complete.")

if __name__ == "__main__":
    main()
