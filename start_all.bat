@echo off
title TunisiaEcoWatch — Demarrage Complet
color 0E
echo.
echo  ==========================================
echo   TunisiaEcoWatch — Demarrage Complet
echo  ==========================================
echo.
echo  Demarrage Backend (port 8000)...
start "Backend Django" cmd /k "cd /d %~dp0backend && venv\Scripts\python manage.py runserver 8000"

timeout /t 3 /nobreak > nul

echo  Demarrage Frontend (port 3000)...
start "Frontend Next.js" cmd /k "cd /d %~dp0frontend && npm run dev"

timeout /t 5 /nobreak > nul

echo.
echo  Ouverture du navigateur...
start http://localhost:3000

echo.
echo  Application disponible sur http://localhost:3000
echo  API disponible sur http://localhost:8000/api/dashboard/
echo.
pause
