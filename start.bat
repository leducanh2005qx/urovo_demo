@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Dang khoi dong may chu UROVO Vietnam tai http://localhost:8080 ...
start "" "http://localhost:8080/index.html"
python -m http.server 8080
pause
