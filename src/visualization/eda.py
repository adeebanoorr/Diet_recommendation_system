import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style for visualizations
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

def perform_eda(file_path, output_dir):
    """
    Performs basic Exploratory Data Analysis on the diet recommendations dataset.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"--- Loading data from {file_path} ---")
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return

    # 1. Basic Overview
    print("\n--- Data Information ---")
    print(df.info())
    
    print("\n--- Summary Statistics (Numerical) ---")
    print(df.describe())
    
    print("\n--- Summary Statistics (Categorical) ---")
    print(df.describe(include=['object']))

    # 2. Check for Missing Values and Duplicates
    print("\n--- Missing Values Check ---")
    print(df.isnull().sum())
    
    print("\n--- Duplicate Rows Check ---")
    print(f"Total duplicates: {df.duplicated().sum()}")

    # 3. Univariate Analysis - Numerical Features
    numerical_cols = ['Age', 'Weight_kg', 'Height_cm', 'BMI', 'Daily_Caloric_Intake', 
                      'Cholesterol_mg/dL', 'Blood_Pressure_mmHg', 'Glucose_mg/dL', 
                      'Weekly_Exercise_Hours', 'Adherence_to_Diet_Plan', 
                      'Dietary_Nutrient_Imbalance_Score']
    
    print("\n--- Generating Numerical Distribution Plots ---")
    for col in numerical_cols:
        plt.figure()
        sns.histplot(df[col], kde=True, color='skyblue')
        plt.title(f'Distribution of {col}')
        plt.savefig(os.path.join(output_dir, f'distribution_{col.replace("/", "_")}.png'))
        plt.close()

    # 4. Outlier Detection - Box Plots
    print("\n--- Generating Box Plots for Outliers ---")
    plt.figure(figsize=(15, 8))
    df_melted = df[numerical_cols].melt()
    sns.boxplot(x='variable', y='value', data=df_melted)
    plt.xticks(rotation=45)
    plt.title('Outlier Detection - Box Plots')
    plt.savefig(os.path.join(output_dir, 'outliers_boxplot.png'))
    plt.close()

    # 5. Univariate Analysis - Categorical Features
    categorical_cols = ['Gender', 'Disease_Type', 'Severity', 'Physical_Activity_Level', 
                        'Dietary_Restrictions', 'Allergies', 'Preferred_Cuisine', 'Diet_Recommendation']
    
    print("\n--- Generating Categorical Count Plots ---")
    for col in categorical_cols:
        plt.figure(figsize=(10, 6))
        sns.countplot(y=df[col], hue=df[col], palette='viridis', legend=False)
        plt.title(f'Count of {col}')
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, f'count_{col.replace(" ", "_")}.png'))
        plt.close()

    # 6. Bivariate Analysis - Disease Type vs Diet Recommendation
    print("\n--- Generating Bivariate Plots ---")
    plt.figure(figsize=(12, 6))
    sns.countplot(x='Disease_Type', hue='Diet_Recommendation', data=df, palette='magma')
    plt.title('Disease Type vs. Diet Recommendation')
    plt.savefig(os.path.join(output_dir, 'disease_vs_diet.png'))
    plt.close()

    # BMI vs Diet Recommendation
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='Diet_Recommendation', y='BMI', data=df, hue='Diet_Recommendation', palette='Set2', legend=False)
    plt.title('BMI distribution by Diet Recommendation')
    plt.savefig(os.path.join(output_dir, 'bmi_by_diet.png'))
    plt.close()

    # 7. Correlation Analysis
    print("\n--- Generating Correlation Heatmap ---")
    plt.figure(figsize=(12, 10))
    # Select only numeric columns for correlation
    corr = df[numerical_cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Correlation Heatmap of Health Metrics')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'correlation_heatmap.png'))
    plt.close()

    print(f"\nEDA completed. All plots are saved in: {output_dir}")

if __name__ == "__main__":
    DATA_PATH = r"d:\project_adeeba\diet_recommendation_planner\data\raw\diet_recommendations_dataset.csv"
    OUTPUT_PATH = r"d:\project_adeeba\diet_recommendation_planner\reports\figures"
    perform_eda(DATA_PATH, OUTPUT_PATH)
