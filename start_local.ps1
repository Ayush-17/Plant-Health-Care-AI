# Script to start both the Backend and Frontend locally using Conda

Write-Host "Starting FastAPI Backend on port 8000..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot'; conda activate plant-disease; cd backend; uvicorn app.main:app --port 8000"

Write-Host "Starting Streamlit Frontend..." -ForegroundColor Blue
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot'; conda activate plant-disease; streamlit run frontend\app.py"
