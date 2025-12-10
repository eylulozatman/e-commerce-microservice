@echo off
chcp 65001 >nul

REM --- Start Account Service backend (in new cmd window) ---
start "" cmd /k "cd /d %~dp0account-service\backend && if exist venv\Scripts\activate (call venv\Scripts\activate) && uvicorn main:app --reload --port 8001"

REM --- Start Account Service frontend (in new cmd window) ---
start "" cmd /k "cd /d %~dp0account-service\frontend && python -m http.server 5501"

REM --- Wait a bit for servers to spin up, then open browser to login page ---
timeout /t 2 /nobreak >nul
start "" "http://localhost:5501/login.html"

echo All start commands issued.
