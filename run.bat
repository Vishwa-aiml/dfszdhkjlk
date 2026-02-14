@echo off
echo ========================================
echo Universal Triage Protocol (UTP)
echo ========================================
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting application...
echo.
echo The app will open in your browser at http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.
streamlit run app.py
