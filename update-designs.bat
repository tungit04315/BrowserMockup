@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul && (py build-list.py & goto done)
where python >nul 2>nul && (python build-list.py & goto done)
echo [LOI] Chua cai Python. Tai tai https://www.python.org/downloads/ (tick "Add Python to PATH").
:done
echo.
pause
