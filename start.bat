@echo off
title OpenClaw — AI Agent Platform
echo.
echo  ╔═══════════════════════════════════╗
echo  ║       🦾  O P E N C L A W         ║
echo  ║   Self-hosted AI Agent Platform   ║
echo  ╚═══════════════════════════════════╝
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Download from https://python.org
    pause
    exit /b 1
)

REM Check .env exists
if not exist ".env" (
    echo [SETUP] .env not found. Creating from template...
    copy .env.example .env
    echo [SETUP] Please edit .env with your API keys and tokens.
    notepad .env
    pause
)

REM Install dependencies
echo [OpenClaw] Installing dependencies...
pip install -r requirements.txt --quiet

REM Create workspace directory if needed
if not exist "%USERPROFILE%\.openclaw\workspace" (
    mkdir "%USERPROFILE%\.openclaw\workspace"
    copy workspace\*.md "%USERPROFILE%\.openclaw\workspace\" >nul
    echo [OpenClaw] Workspace created at %USERPROFILE%\.openclaw\workspace
)

echo.
echo [OpenClaw] Starting...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo [ERROR] OpenClaw crashed. Check the output above.
    pause
)
