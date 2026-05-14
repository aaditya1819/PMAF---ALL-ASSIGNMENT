import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
import os

def main():
    # 1. Load the dataset
    # Get the directory of the current script to find the dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, 'Social_Network_Ads.csv')
    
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
    # We will use 'Gender', 'Age' and 'EstimatedSalary' as features for predicting 'Purchased'
    # Encoding categorical variable 'Gender'
    df['Gender'] = df['Gender'].map({'Male': 0, 'Female': 1})

    X = df[['Gender', 'Age', 'EstimatedSalary']].values
    y = df['Purchased'].values

    # Splitting the dataset into the Training set and Test set (75% train, 25% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

    # Feature Scaling - Important for Logistic Regression to perform well
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # 3. Model Training
    print("\nTraining Logistic Regression Model...")
    classifier = LogisticRegression(random_state=42)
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
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Not Purchased (0)', 'Purchased (1)'], 
                yticklabels=['Not Purchased (0)', 'Purchased (1)'])
    plt.ylabel('Actual Label')
    plt.xlabel('Predicted Label')
    plt.title('Confusion Matrix - Logistic Regression')
    
    plot_path = os.path.join(script_dir, 'confusion_matrix.png')
    plt.savefig(plot_path)
    print(f"\nConfusion matrix plot saved as '{plot_path}'")
    
    # 7. Generate a simple markdown report
    report_path = os.path.join(script_dir, 'assignment4_report.md')
    with open(report_path, 'w') as f:
        f.write("# Assignment 4: Logistic Regression on Social Network Ads\n\n")
        f.write("## Overview\n")
        f.write("This assignment implements a Logistic Regression model to predict whether a user will purchase a product based on their Gender, Age, and Estimated Salary.\n\n")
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
        f.write("The logistic regression model performs well in classifying purchasing behavior based on demographic features.")
    
    print(f"Assignment report saved as '{report_path}'")
    print("\nAssignment 4 Complete.")

if __name__ == "__main__":
    main()
