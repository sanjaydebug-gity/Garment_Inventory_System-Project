@echo off
REM Garment Storez Setup Script for Windows
REM This script sets up the Django project and MongoDB integration

echo.
echo ===============================================
echo   Garment Storez - Inventory Management System
echo   Setup Script for Windows
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/6] Python version:
python --version
echo.

REM Check if virtual environment exists
if exist env\ (
    echo [2/6] Virtual environment already exists. Activating...
    call env\Scripts\activate.bat
) else (
    echo [2/6] Creating virtual environment...
    python -m venv env
    echo Activating virtual environment...
    call env\Scripts\activate.bat
)
echo.

REM Install dependencies
echo [3/6] Installing dependencies from requirements.txt...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies!
    pause
    exit /b 1
)
echo.

REM Run migrations
echo [4/6] Running Django migrations...
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Migration failed!
    echo Make sure MongoDB is running on localhost:27017
    pause
    exit /b 1
)
echo.

REM Create superuser (optional)
echo [5/6] Creating admin user...
echo If you want to create an admin account, run:
echo python manage.py createsuperuser
echo.

REM Start development server
echo [6/6] Setup complete! Starting development server...
echo.
echo ===============================================
echo   Server is running at http://127.0.0.1:8000/
echo   Admin panel at http://127.0.0.1:8000/admin/
echo.
echo   Press CTRL+C to stop the server
echo ===============================================
echo.

python manage.py runserver

pause
