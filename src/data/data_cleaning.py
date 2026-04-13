import pandas as pd
import os

def clean_data(input_path, output_path):
    """
    Cleans the diet recommendations dataset.
    """
    print(f"--- Loading raw data from {input_path} ---")
    try:
        df = pd.read_csv(input_path)
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return

    # 1. Fill Missing Values
    print("\n--- Handling Missing Values ---")
    
    # Fill categorical columns with 'None'
    # These were the ones with missing values identified in EDA
    cols_to_fill = ['Disease_Type', 'Dietary_Restrictions', 'Allergies']
    for col in cols_to_fill:
        if col in df.columns:
            missing_count = df[col].isnull().sum()
            df[col] = df[col].fillna('None')
            print(f"Filled {missing_count} missing values in '{col}' with 'None'.")

    # 2. Check for Duplicates
    duplicates_count = df.duplicated().sum()
    if duplicates_count > 0:
        df = df.drop_duplicates()
        print(f"Removed {duplicates_count} duplicate rows.")
    else:
        print("No duplicate rows found.")

    # 3. Ensure Gender consistency (already seems clean, but good practice)
    if 'Gender' in df.columns:
        df['Gender'] = df['Gender'].str.strip()

    # 4. Save Cleaned Data
    output_dir = os.path.dirname(output_path)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    df.to_csv(output_path, index=False)
    print(f"\n--- Cleaned data saved to {output_path} ---")
    
    # Final check
    print("\nMissing values after cleaning:")
    print(df.isnull().sum())
    print(f"Total rows: {len(df)}")

if __name__ == "__main__":
    RAW_DATA_PATH = r"d:\project_adeeba\diet_recommendation_planner\data\raw\diet_recommendations_dataset.csv"
    CLEANED_DATA_PATH = r"d:\project_adeeba\diet_recommendation_planner\data\processed\cleaned_diet_recommendations.csv"
    clean_data(RAW_DATA_PATH, CLEANED_DATA_PATH)
