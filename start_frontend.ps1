# Script to start the Streamlit Frontend locally using Conda

Write-Host "Starting Streamlit Frontend..." -ForegroundColor Blue
conda activate plant-disease
streamlit run frontend\app.py
