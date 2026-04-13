@echo off
setlocal

:: Title of the console window
title Diet Recommendation System - Runner

echo ****************************************************
echo *   Starting Diet Recommendation System (DietAI)   *
echo ****************************************************

:: Check if virtual environment exists and activate it
if exist "venv\Scripts\activate.bat" (
    echo [INFO] Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo [WARNING] Virtual environment not found. Running with global python.
)

:: Check if model exists, if not, offer to train it
if not exist "models\diet_model.joblib" (
    echo [INFO] Model not found. Training model first...
    python src\models\train_model.py
)

:: Initialize Database if it doesn't exist
if not exist "data\diet_planner.db" (
    echo [INFO] Initializing Database...
    python src\api\database.py
)

:: Automatically open the browser
echo [INFO] Launching browser to http://localhost:8000/ui/index.html...
start http://localhost:8000/ui/index.html

:: Start the FastAPI server
echo [INFO] Starting Backend Server...
python -m src.api.main

endlocal
pause
