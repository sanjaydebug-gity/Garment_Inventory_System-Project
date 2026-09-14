#!/bin/bash
# Garment Storez Setup Script for Mac/Linux
# This script sets up the Django project and MongoDB integration

echo ""
echo "==============================================="
echo "  Garment Storez - Inventory Management System"
echo "  Setup Script for Mac/Linux"
echo "==============================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed!"
    echo "Please install Python 3 from https://www.python.org/"
    exit 1
fi

echo "[1/6] Python version:"
python3 --version
echo ""

# Check if virtual environment exists
if [ -d "env" ]; then
    echo "[2/6] Virtual environment already exists. Activating..."
    source env/bin/activate
else
    echo "[2/6] Creating virtual environment..."
    python3 -m venv env
    echo "Activating virtual environment..."
    source env/bin/activate
fi
echo ""

# Install dependencies
echo "[3/6] Installing dependencies from requirements.txt..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies!"
    exit 1
fi
echo ""

# Run migrations
echo "[4/6] Running Django migrations..."
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "ERROR: Migration failed!"
    echo "Make sure MongoDB is running on localhost:27017"
    exit 1
fi
echo ""

# Create superuser (optional)
echo "[5/6] Creating admin user..."
echo "If you want to create an admin account, run:"
echo "python manage.py createsuperuser"
echo ""

# Start development server
echo "[6/6] Setup complete! Starting development server..."
echo ""
echo "==============================================="
echo "  Server is running at http://127.0.0.1:8000/"
echo "  Admin panel at http://127.0.0.1:8000/admin/"
echo ""
echo "  Press CTRL+C to stop the server"
echo "==============================================="
echo ""

python manage.py runserver
