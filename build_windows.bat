@echo off
setlocal
cd /d "%~dp0"

py -3.12 -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

pyinstaller --noconfirm --clean --windowed --onefile --name AuraMedia ^
  --collect-all PySide6 ^
  --collect-all shiboken6 ^
  --hidden-import PySide6.QtMultimedia ^
  --hidden-import PySide6.QtMultimediaWidgets ^
  app.py

echo.
echo Compilacion terminada. Busca dist\AuraMedia.exe
pause
