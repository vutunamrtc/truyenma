@echo off
chcp 65001 >nul
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0cai-dat\windows.ps1" %*
set RC=%ERRORLEVEL%
echo.
if not "%1"=="-Yes" pause
exit /b %RC%
