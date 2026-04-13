import joblib
import pandas as pd
import numpy as np
import os

class DietRecommender:
    def __init__(self, model_path):
        self.model_path = model_path
        if os.path.exists(model_path):
            self.model = joblib.load(model_path)
            print(f"Model loaded from {model_path}")
        else:
            self.model = None
            print(f"Warning: Model not found at {model_path}")

        # Robust universal recommendations mapping
        self.diet_plans = {
            "Balanced": {
                "description": "A well-rounded diet that provides a steady flow of energy and essential nutrients.",
                "meals": {
                    "Breakfast": "Oatmeal with berries and a handful of nuts",
                    "Lunch": "Grilled chicken/tofu salad with quinoa and varied greens",
                    "Dinner": "Baked salmon with steamed broccoli and brown rice",
                    "Snacks": "Greek yogurt or an apple with peanut butter"
                },
                "foods_to_include": ["Whole grains", "Lean proteins", "Colorful vegetables", "Fruits", "Healthy fats (avocado, nuts)"],
                "foods_to_avoid": ["Sugary drinks", "Highly processed snacks", "Excessive saturated fats"],
                "tips": ["Stay hydrated (8+ glasses of water)", "Practice portion control", "Eat slowly and mindfully"]
            },
            "Low_Carb": {
                "description": "Focuses on protein and healthy fats while minimizing sugars and starches.",
                "meals": {
                    "Breakfast": "Scrambled eggs with spinach and avocado",
                    "Lunch": "Zucchini noodles (zoodles) with pesto and grilled shrimp",
                    "Dinner": "Steak or roasted cauliflower steak with asparagus",
                    "Snacks": "Almonds, cheese cubes, or celery sticks with cream cheese"
                },
                "foods_to_include": ["Leafy greens", "Eggs", "Poultry", "Fish", "Seeds", "Berries in moderation"],
                "foods_to_avoid": ["Bread, pasta, rice", "Potatoes", "Sweetened yogurts", "Fruit juices"],
                "tips": ["Increase healthy fat intake to maintain energy", "Watch for hidden carbs in sauces", "Electrolyte balance is key"]
            },
            "Low_Sodium": {
                "description": "Designed to help lower blood pressure and reduce water retention.",
                "meals": {
                    "Breakfast": "Sliced banana on whole-grain toast (no salt added butter)",
                    "Lunch": "Fresh turkey wrap with plenty of crisp veggies",
                    "Dinner": "Lemon-herb cod with roasted sweet potatoes",
                    "Snacks": "Unsalted popcorn or fresh fruit"
                },
                "foods_to_include": ["Fresh fruits and vegetables", "Dry beans/lentils", "Fresh meats", "Herbs and spices for flavor"],
                "foods_to_avoid": ["Canned soups", "Processed deli meats", "Salted snacks", "Pickled foods", "Soy sauce"],
                "tips": ["Read labels for 'Low Sodium' or 'No Salt Added'", "Squeeze lemon or lime over meals instead of salt", "Rinse canned beans before cooking"]
            },
            "High_Protein": {
                "description": "Increases protein intake to support muscle maintenance and satiety.",
                "meals": {
                    "Breakfast": "Protein pancakes or Greek yogurt with hemp seeds",
                    "Lunch": "Tuna salad with chickpeas and balsamic vinaigrette",
                    "Dinner": "Grilled turkey burgers (no bun) with a large side salad",
                    "Snacks": "Cottage cheese or protein shake"
                },
                "foods_to_include": ["Chicken breast", "Greek yogurt", "Lentils", "Egg whites", "Whey or plant protein"],
                "foods_to_avoid": ["Refined carbohydrates", "Sugary snacks", "Excessive alcohol"],
                "tips": ["Spread protein intake throughout the day", "Stay active with strength training", "Ensure adequate fiber intake"]
            }
        }

    def recommend(self, user_metrics: dict):
        """
        Predicts diet type and returns detailed plan.
        user_metrics: dict containing keys matching model features
        """
        if not self.model:
            return {"error": "Model not loaded"}

        # Convert user metrics dictionary to DataFrame
        X = pd.DataFrame([user_metrics])
        
        # Predict
        prediction = self.model.predict(X)[0]
        
        # Get detailed plan
        plan = self.diet_plans.get(prediction, self.diet_plans["Balanced"])
        
        return {
            "diet_type": prediction,
            "plan": plan
        }

if __name__ == "__main__":
    # Test block
    MODEL_PATH = r"d:\project_adeeba\diet_recommendation_planner\models\diet_model.joblib"
    recommender = DietRecommender(MODEL_PATH)
    
    # Example user metrics
    sample_user = {
        "Age": 45,
        "Gender": "Male",
        "Weight_kg": 85.0,
        "Height_cm": 175.0,
        "BMI": 27.7,
        "Disease_Type": "Hypertension",
        "Severity": "Mild",
        "Physical_Activity_Level": "Moderate",
        "Daily_Caloric_Intake": 2500,
        "Cholesterol_mg/dL": 210.0,
        "Blood_Pressure_mmHg": 140,
        "Glucose_mg/dL": 100.0,
        "Dietary_Restrictions": "None",
        "Allergies": "None",
        "Preferred_Cuisine": "Indian",
        "Weekly_Exercise_Hours": 3.0,
        "Adherence_to_Diet_Plan": 80.0,
        "Dietary_Nutrient_Imbalance_Score": 2.5
    }
    
    result = recommender.recommend(sample_user)
    print(f"Prediction: {result['diet_type']}")
    print(f"Result: {result['plan']['description']}")
