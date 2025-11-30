@echo off
echo ========================================
echo Starting Backend Server
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv venv
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
echo.
echo Checking dependencies...
python -c "import fastapi" 2>nul
if errorlevel 1 (
    echo ERROR: Dependencies not installed!
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies!
        pause
        exit /b 1
    )
)

REM Start server
echo.
echo ========================================
echo Starting server on http://localhost:8000
echo ========================================
echo.
echo Press Ctrl+C to stop the server
echo.

python main.py

pause

