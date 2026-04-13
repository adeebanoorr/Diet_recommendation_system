from fastapi import FastAPI, Depends, HTTPException, status, Body
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List, Optional
import json
import os

from .database import get_db, User, Profile, Recommendation, init_db
from .auth import (
    authenticate_user, 
    create_access_token, 
    get_current_user, 
    get_password_hash,
    verify_password
)
from ..models.recommendation_engine import DietRecommender

# Initialize FastAPI
app = FastAPI(title="Diet Recommendation System API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Recommendation Engine
MODEL_PATH = r"d:\project_adeeba\diet_recommendation_planner\models\diet_model.joblib"
recommender = DietRecommender(MODEL_PATH)

# --- Routes ---

@app.post("/auth/signup")
async def signup(username: str = Body(...), email: str = Body(...), password: str = Body(...), db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    hashed_password = get_password_hash(password)
    new_user = User(username=username, email=email, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Initialize empty profile
    new_profile = Profile(user_id=new_user.id)
    db.add(new_profile)
    db.commit()
    
    return {"message": "User created successfully"}

@app.post("/auth/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/profile")
async def get_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    return profile

@app.post("/profile")
async def update_profile(
    metrics: dict = Body(...), 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id)
        db.add(profile)
    
    for key, value in metrics.items():
        if hasattr(profile, key.lower()):
            setattr(profile, key.lower(), value)
    
    db.commit()
    db.refresh(profile)
    return {"message": "Profile updated successfully", "profile": profile}

@app.get("/recommend")
async def get_recommendation(
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile or profile.age is None:
        raise HTTPException(status_code=400, detail="Please complete your profile first")
    
    # Prepare metrics for model (matching expected column names exactly)
    user_metrics = {
        "Age": profile.age,
        "Gender": profile.gender,
        "Weight_kg": profile.weight_kg,
        "Height_cm": profile.height_cm,
        "BMI": profile.bmi,
        "Disease_Type": profile.disease_type or "None",
        "Severity": profile.severity or "None",
        "Physical_Activity_Level": profile.activity_level or "Sedentary",
        "Daily_Caloric_Intake": 2000, # Default if not in profile
        "Cholesterol_mg/dL": 200.0,
        "Blood_Pressure_mmHg": 120,
        "Glucose_mg/dL": 100.0,
        "Dietary_Restrictions": profile.dietary_restrictions or "None",
        "Allergies": profile.allergies or "None",
        "Preferred_Cuisine": profile.preferred_cuisine or "Standard",
        "Weekly_Exercise_Hours": 2.0,
        "Adherence_to_Diet_Plan": 70.0,
        "Dietary_Nutrient_Imbalance_Score": 2.0
    }
    
    # Get prediction and plan
    result = recommender.recommend(user_metrics)
    
    # Save to history
    new_rec = Recommendation(
        user_id=current_user.id,
        diet_type=result["diet_type"],
        content_json=json.dumps(result["plan"])
    )
    db.add(new_rec)
    db.commit()
    
    return result

@app.get("/history")
async def get_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    recommendations = db.query(Recommendation).filter(Recommendation.user_id == current_user.id).order_by(Recommendation.created_at.desc()).all()
    # Parse JSON content back to dict
    history = []
    for r in recommendations:
        history.append({
            "diet_type": r.diet_type,
            "created_at": r.created_at,
            "plan": json.loads(r.content_json)
        })
    return history

# Static files for web UI
WEB_PATH = r"d:\project_adeeba\diet_recommendation_planner\src\web"
if os.path.exists(WEB_PATH):
    app.mount("/ui", StaticFiles(directory=WEB_PATH, html=True), name="ui")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
