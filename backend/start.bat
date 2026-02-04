@echo off
REM Startup script for Todo Management System

echo Starting Todo Management System...
echo.

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Start the application
echo Starting the Todo Management API...
uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause