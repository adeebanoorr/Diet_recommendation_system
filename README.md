# 🥗 DietAI: Intelligent Personalized Diet Planner

DietAI is a complete, end-to-end data science application designed to empower users with personalized dietary guidance. Unlike generic diet trackers, DietAI leverages a **Random Forest Machine Learning model** to analyze a user's unique health profile—including Age, BMI, Blood Pressure, and existing Medical Conditions—to recommend a scientifically backed diet category. It then transforms these categories into actionable, daily meal plans.

---

## 📽️ System Architecture

```mermaid
graph TD
    User((User)) -->|Auth/Data| Frontend[Premium Web UI]
    Frontend -->|API Request| FastAPI[FastAPI Backend]
    FastAPI -->|Check Auth| SQLite[(SQLite DB)]
    FastAPI -->|User Metrics| RecEngine[Recommendation Engine]
    RecEngine -->|Inference| MLModel[Random Forest Model]
    MLModel -->|Predict Category| RecEngine
    RecEngine -->|Map to Meal Plan| FastAPI
    FastAPI -->|JSON Response| Frontend
    Frontend -->|Display| User
```

---

## ✨ Key Features

### 🔐 Secure User Management
- **Token-based Authentication**: Uses **JWT (JSON Web Tokens)** for secure user sessions.
- **Profile Persistence**: Your health metrics (Weight, Height, History) are encrypted and saved in a SQLite database, so you don't have to re-enter them.
- **Save History**: Every recommendation generated is saved to your history, allowing you to track changes over time.

### 🧠 Intelligent Recommendation Engine
The core of DietAI isn't just a label; it's a comprehensive diet transformation layer:
- **Predictive Modeling**: Analyzes complex relationships between dozens of health metrics.
- **Robust Meal Mapping**: Transforms simple categories (e.g., "Low Carb") into:
    - **Meal Examples**: Specific suggestions for Breakfast, Lunch, Dinner, and Snacks.
    - **Food Philosophy**: Explanations of why a specific diet was chosen.
    - **Foods to Avoid**: Critical safety warnings for each diet type.
- **Health Tips**: Actionable micro-advice for hydration, exercise, and mindfulness.

### 🎨 Premium User Experience
- **Modern Dashboard**: A glassmorphism-inspired UI built for clarity and focus.
- **Responsive Animations**: Smooth transitions and interactive cards for an expensive, premium feel.
- **One-Click Execution**: A simple `run.bat` file to start the entire stack instantly.

---

## 🔬 The Data Science Process

### 1. Data Cleaning
Raw data is processed to handle missing values (like `Disease_Type` or `Allergies`), remove outliers, and ensure column consistency, resulting in a cleaner dataset in `data/processed/`.

### 2. Exploratory Data Analysis (EDA)
Comprehensive analysis was performed to understand:
- Correlation between BMI and Diet Recommendations.
- Distribution of medical conditions across age groups.
- Feature importance for the machine learning model.

### 3. Model Training
A **Random Forest Classifier** was trained using hyperparameter tuning (`GridSearchCV`). The model achieved high accuracy on the test set and is saved as a complete production pipeline in `models/diet_model.joblib`.

---

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python), SQLAlchemy, SQLite, Bcrypt (Auth), Joblib.
- **ML/DS**: Scikit-Learn, Pandas, NumPy, Matplotlib, Seaborn.
- **Frontend**: Vanilla HTML5, CSS3 (Glassmorphic Design), ES6+ JavaScript.

---

## 🚀 Installation & Running

### **The Quickest Way (Windows)**
Simply run the included batch file:
```bash
.\run.bat
```
*This will automatically activate your environment, train the model (if missing), initialize the database, launch your browser, and start the server.*

---

### **The Manual Way**

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Initialization Scripts**:
   ```bash
   python src/api/database.py
   python src/models/train_model.py
   ```

3. **Start the API Server**:
   ```bash
   python -m src.api.main
   ```

4. **Access the App**:
   Navigate to `http://localhost:8000/ui/index.html` in your browser.

---

## 📊 Dataset Attribution
The dataset used in this project is sourced from Kaggle: [Diet Recommendations Dataset](https://www.kaggle.com/datasets/ziya07/diet-recommendations-dataset). 

---

## 💡 Future Improvements
- **Recipe API Integration**: Connect to an external API to provide actual recipes with ingredients.
- **Mobile App**: Develop a React Native companion app.
- **Deeper Health Integration**: Connect with wearable devices (Apple Health / Google Fit) for real-time tracking.

Created with ❤️ by **Adeeba Noor**.
