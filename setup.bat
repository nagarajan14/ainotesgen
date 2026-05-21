@echo off
echo ==========================================
echo 🎙️  AI Meeting Assistant Setup (Windows) 🎙️
echo ==========================================

echo [1/4] Creating virtual environment 'venv'...
python -m venv venv
call venv\Scripts\activate.bat

echo [2/4] Installing dependencies...
pip install -r requirements.txt

echo [3/4] Creating .env file...
if not exist .env (
    echo OPENAI_API_KEY=your_openai_api_key > .env
    echo FLASK_SECRET_KEY=super-secret-key >> .env
    echo .env file created. Please edit it and add your actual API key.
) else (
    echo .env file already exists, skipping.
)

echo [4/4] Setup complete!
echo.
echo To run the application:
echo   venv\Scripts\activate
echo   python backend\app.py
echo ==========================================
pause
