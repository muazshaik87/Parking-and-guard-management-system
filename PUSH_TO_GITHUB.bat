@echo off
echo ========================================
echo GitHub Push Script
echo ========================================
echo.

echo Step 1: Checking git status...
git status
if %errorlevel% neq 0 (
    echo Git not initialized. Initializing...
    git init
)

echo.
echo Step 2: Adding all files...
git add .

echo.
echo Step 3: Creating commit...
git commit -m "Initial commit: Parking and Guard Management System"

echo.
echo Step 4: Setting branch to main...
git branch -M main

echo.
echo Step 5: Adding remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/muazshaik87/Parking-and-guard-management-system.git

echo.
echo Step 6: Pushing to GitHub...
echo (You may be asked for GitHub credentials)
git push -u origin main

echo.
echo ========================================
echo Done! Check your repository:
echo https://github.com/muazshaik87/Parking-and-guard-management-system
echo ========================================
pause

