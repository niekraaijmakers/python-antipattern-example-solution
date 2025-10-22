#!/bin/bash

# Startup script for Good Solution
echo "🎯 Starting Good Solution - Student Management System"
echo "================================================"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Run the application
echo "================================================"
echo "✅ Starting Flask application on http://localhost:5001"
echo "================================================"
python app.py

