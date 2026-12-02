@echo off
setlocal
cd /d "%~dp0"
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py -m PyInstaller --noconfirm --clean --onefile --windowed --name finder --add-data "data;data" main.py
if errorlevel 1 (
  echo.
  echo Build failed. Check the error messages above.
  pause
  exit /b 1
)
if not exist "dist\data" mkdir "dist\data"
if exist "data\text.txt" copy /Y "data\text.txt" "dist\data\text.txt" >nul
echo.
echo Build complete: dist\finder.exe
echo Keep the data folder beside finder.exe and put your text.txt inside it.
pause
