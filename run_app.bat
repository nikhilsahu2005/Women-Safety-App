@echo off
title Women Safety SOS Alert System - Setup & Runner
echo ===================================================
echo     WOMEN SAFETY SOS ALERT SYSTEM - SETUP & RUN
echo ===================================================
echo.

cd /d "%~dp0"

echo [1/3] Checking environment files...
if not exist "backend\.env" (
    echo Copying backend\.env.example to backend\.env ...
    copy backend\.env.example backend\.env
)

if not exist "frontend\.env" (
    echo Copying frontend\.env.example to frontend\.env ...
    copy frontend\.env.example frontend\.env
)

echo.
echo [2/3] Checking Node modules...
if not exist "backend\node_modules\" (
    echo Installing backend dependencies...
    cd backend && npm install && cd ..
)

if not exist "frontend\node_modules\" (
    echo Installing frontend dependencies...
    cd frontend && npm install && cd ..
)

echo.
echo [3/3] Starting Backend and Frontend Servers...
echo.
echo Starting Backend (Port 4005)...
start "Women Safety SOS - Backend API" cmd /k "cd backend && npm run dev"

timeout /t 3 /nobreak >nul

echo Starting Frontend (Port 5173)...
start "Women Safety SOS - Frontend Web App" cmd /k "cd frontend && npm run dev"

echo.
echo ===================================================
echo All systems launching!
echo Backend:  http://localhost:4005
echo Frontend: http://localhost:5173
echo.
echo (Make sure MongoDB is running on your machine)
echo ===================================================
pause
