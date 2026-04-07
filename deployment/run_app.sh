#!/bin/bash
# Security Threat Detection System - Linux/Mac Startup Script

clear
echo ""
echo "╔════════════════════════════════════════════════╗"
echo "║  Security Threat Detection System              ║"
echo "║  Web Application Launcher                      ║"
echo "╚════════════════════════════════════════════════╝"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    read -p "Press Enter to exit..."
    exit 1
fi

# Navigate to script directory
cd "$(dirname "$0")"

# Check if app.py exists
if [ ! -f "app.py" ]; then
    echo "ERROR: app.py not found in current directory"
    read -p "Press Enter to exit..."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install/upgrade requirements
echo "Installing dependencies..."
pip install -r requirements.txt --upgrade -q

# Run the application
echo ""
echo "╔════════════════════════════════════════════════╗"
echo "║  Starting Web Application...                   ║"
echo "║                                                ║"
echo "║  Open your browser and go to:                 ║"
echo "║  http://localhost:5000                        ║"
echo "║                                                ║"
echo "║  Press Ctrl+C to stop the server              ║"
echo "╚════════════════════════════════════════════════╝"
echo ""

python3 app.py

# Deactivate virtual environment
deactivate
