#!/bin/bash
# setup.sh - macOS / Linux Setup Script for AI Meeting Assistant

echo "=========================================="
echo "🎙️  AI Meeting Assistant Setup (Mac/Linux) 🎙️"
echo "=========================================="

echo "[1/4] Creating virtual environment 'venv'..."
python3 -m venv venv
source venv/bin/activate

echo "[2/4] Installing dependencies..."
pip install -r requirements.txt

echo "[3/4] Creating .env file..."
if [ ! -f .env ]; then
  echo "OPENAI_API_KEY=your_openai_api_key" > .env
  echo "FLASK_SECRET_KEY=super-secret-key" >> .env
  echo ".env file created. Please edit it and add your actual API key."
else
  echo ".env file already exists, skipping."
fi

echo "[4/4] Setup complete!"
echo ""
echo "To run the application:"
echo "  source venv/bin/activate"
echo "  python backend/app.py"
echo "=========================================="
