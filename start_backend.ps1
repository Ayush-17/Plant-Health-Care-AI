# Script to start the FastAPI Backend locally using Conda

Write-Host "Starting FastAPI Backend on port 8000..." -ForegroundColor Green
conda activate plant-disease
cd backend
uvicorn ap





 p.main:app --port 8000 --reload
