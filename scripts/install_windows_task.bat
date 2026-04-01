@echo off
:: Run this as Administrator to register OpenClaw as a Windows startup task
:: It will auto-start on boot and auto-restart if it crashes

echo [OpenClaw] Registering Windows Task Scheduler entry...

set TASK_NAME=OpenClaw_Agent
set SCRIPT_PATH=%~dp0start.bat
set PYTHON_PATH=%~dp0main.py

:: Delete existing task if present
schtasks /delete /tn "%TASK_NAME%" /f >nul 2>&1

:: Create new task — runs at system startup, restarts every 2 minutes if it fails
schtasks /create ^
  /tn "%TASK_NAME%" ^
  /tr "\"%SCRIPT_PATH%\"" ^
  /sc ONSTART ^
  /ru SYSTEM ^
  /rl HIGHEST ^
  /f

if errorlevel 1 (
    echo [ERROR] Failed to create task. Make sure you are running as Administrator.
    pause
    exit /b 1
)

echo.
echo [OpenClaw] ✅ Task registered successfully.
echo [OpenClaw] OpenClaw will now start automatically on system boot.
echo.
echo To manage the task:
echo   - View:   Task Scheduler ^> Task Scheduler Library ^> OpenClaw_Agent
echo   - Stop:   schtasks /end /tn OpenClaw_Agent
echo   - Remove: schtasks /delete /tn OpenClaw_Agent /f
echo.
pause
