import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

def train_diet_recommendation_model(data_path, model_output_path):
    """
    Trains a Random Forest classifier with hyperparameter tuning for diet recommendation.
    """
    print(f"--- Loading cleaned data from {data_path} ---")
    try:
        df = pd.read_csv(data_path)
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return

    # 1. Feature Selection
    # Drop identifier columns
    if 'Patient_ID' in df.columns:
        df = df.drop('Patient_ID', axis=1)

    # Define target and features
    X = df.drop('Diet_Recommendation', axis=1)
    y = df['Diet_Recommendation']

    # Identify numerical and categorical columns
    numerical_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = X.select_dtypes(include=['object']).columns.tolist()

    print(f"Numerical features: {numerical_cols}")
    print(f"Categorical features: {categorical_cols}")

    # 2. Preprocessing Pipeline
    numerical_transformer = StandardScaler()
    categorical_transformer = OneHotEncoder(handle_unknown='ignore')

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ])

    # 3. Model Pipeline
    rf_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(random_state=42))
    ])

    # 4. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # 5. Hyperparameter Tuning (GridSearch)
    print("\n--- Starting Hyperparameter Tuning (GridSearchCV) ---")
    param_grid = {
        'classifier__n_estimators': [100, 200, 300],
        'classifier__max_depth': [None, 10, 20, 30],
        'classifier__min_samples_split': [2, 5, 10],
        'classifier__min_samples_leaf': [1, 2, 4]
    }

    grid_search = GridSearchCV(rf_pipeline, param_grid, cv=5, n_jobs=-1, scoring='accuracy', verbose=1)
    grid_search.fit(X_train, y_train)

    print(f"\nBest parameters found: {grid_search.best_params_}")
    print(f"Best cross-validation accuracy: {grid_search.best_score_:.4f}")

    # 6. Evaluation
    best_model = grid_search.best_estimator_
    y_pred = best_model.predict(X_test)

    print("\n--- Model Evaluation on Test Set ---")
    print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # 7. Save Model and Pipeline
    model_dir = os.path.dirname(model_output_path)
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)

    joblib.dump(best_model, model_output_path)
    print(f"\nBest model saved to: {model_output_path}")

if __name__ == "__main__":
    DATA_PATH = r"d:\project_adeeba\diet_recommendation_planner\data\processed\cleaned_diet_recommendations.csv"
    MODEL_PATH = r"d:\project_adeeba\diet_recommendation_planner\models\diet_model.joblib"
    train_diet_recommendation_model(DATA_PATH, MODEL_PATH)
