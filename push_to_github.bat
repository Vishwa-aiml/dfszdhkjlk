@echo off
echo ========================================
echo GitHub Push Script for UTP
echo ========================================
echo.

REM Check if git is initialized
if not exist .git (
    echo Initializing git repository...
    git init
    git add .
    git commit -m "Initial commit: Universal Triage Protocol"
)

echo.
echo Please enter your GitHub repository URL:
echo Example: https://github.com/username/universal-triage-protocol.git
echo.
set /p REPO_URL="Repository URL: "

echo.
echo Adding remote repository...
git remote remove origin 2>nul
git remote add origin %REPO_URL%

echo.
echo Renaming branch to main...
git branch -M main

echo.
echo Pushing to GitHub...
git push -u origin main

echo.
echo ========================================
echo Done! Check your GitHub repository.
echo ========================================
pause
