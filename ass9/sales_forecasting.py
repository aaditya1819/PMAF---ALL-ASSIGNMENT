import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.inspection import permutation_importance
import warnings
warnings.filterwarnings('ignore')

def main():
    print("Loading data...")
    df = pd.read_csv('train.csv')

    # Preprocessing
    # The date format is dd/mm/yyyy
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['DayOfWeek'] = df['Order Date'].dt.dayofweek

    # Select features
    features = ['Ship Mode', 'Segment', 'Region', 'Category', 'Sub-Category', 'Year', 'Month', 'DayOfWeek']
    target = 'Sales'

    X = df[features]
    y = df[target]

    categorical_cols = ['Ship Mode', 'Segment', 'Region', 'Category', 'Sub-Category']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
        ],
        remainder='passthrough'
    )

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Models
    models = {
        'Linear Regression': LinearRegression(),
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
        'XGBoost': XGBRegressor(n_estimators=100, random_state=42)
    }

    print("\nTraining and Comparing Models...")
    best_model_name = None
    best_r2 = -float('inf')
    best_pipeline = None

    for name, model in models.items():
        pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                                   ('model', model)])
        
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)
        
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        
        print(f"{name} -> MAE: {mae:.2f}, RMSE: {rmse:.2f}, R2: {r2:.4f}")
        
        if r2 > best_r2:
            best_r2 = r2
            best_model_name = name
            best_pipeline = pipeline

    print(f"\nBest Model: {best_model_name} with R2 = {best_r2:.4f}")

    # Explainability
    print("\n--- Model Explainability ---")
    
    # 1. Permutation Importance
    print("Calculating Permutation Importance...")
    result = permutation_importance(best_pipeline, X_test, y_test, n_repeats=5, random_state=42, n_jobs=-1)
    
    sorted_idx = result.importances_mean.argsort()
    
    plt.figure(figsize=(10, 6))
    plt.boxplot(result.importances[sorted_idx].T, vert=False, labels=np.array(features)[sorted_idx])
    plt.title(f"Permutation Importances ({best_model_name})")
    plt.xlabel("Importance Score")
    plt.tight_layout()
    plt.savefig('permutation_importance.png')
    plt.close()
    print("Saved permutation_importance.png")

    # 2. Tree-based Feature Importance (if applicable)
    if best_model_name in ['Random Forest', 'XGBoost']:
        model_step = best_pipeline.named_steps['model']
        feature_names = best_pipeline.named_steps['preprocessor'].get_feature_names_out()
        importances = model_step.feature_importances_
        
        indices = np.argsort(importances)[-15:]
        
        plt.figure(figsize=(10, 8))
        plt.barh(range(len(indices)), importances[indices], align='center')
        plt.yticks(range(len(indices)), [feature_names[i].replace('cat__', '') for i in indices])
        plt.title(f"Top 15 Feature Importances ({best_model_name})")
        plt.xlabel("Importance")
        plt.tight_layout()
        plt.savefig('feature_importance.png')
        plt.close()
        print("Saved feature_importance.png")

    print("\nExplainability analysis complete. Visualizations saved.")

if __name__ == "__main__":
    main()
