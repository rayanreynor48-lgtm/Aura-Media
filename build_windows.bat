@echo off
setlocal EnableExtensions
cd /d "%~dp0" || goto :error_path

echo ==================================================
echo          AURA MEDIA - COMPILACION WINDOWS x64
echo ==================================================
echo.

set "PYTHON_CMD="

REM Preferir Python 3.13 (ya instalado en este equipo).
where py >nul 2>&1
if not errorlevel 1 (
    py -3.13 -c "import struct,sys; assert sys.version_info[:2] == (3,13) and struct.calcsize('P')*8 == 64" >nul 2>&1
    if not errorlevel 1 set "PYTHON_CMD=py -3.13"
)

REM Alternativa: Python 3.11 de 64 bits.
if not defined PYTHON_CMD (
    where py >nul 2>&1
    if not errorlevel 1 (
        py -3.11 -c "import struct,sys; assert sys.version_info[:2] == (3,11) and struct.calcsize('P')*8 == 64" >nul 2>&1
        if not errorlevel 1 set "PYTHON_CMD=py -3.11"
    )
)

if not defined PYTHON_CMD (
    echo ERROR: No se encontro Python 3.13 o 3.11 de 64 bits mediante el lanzador py.
    echo En CMD ejecuta: py --list
    echo Tambien puedes comprobar: py -3.13 --version
    echo Descargas: https://www.python.org/downloads/windows/
    goto :error
)

echo Python seleccionado: %PYTHON_CMD%
%PYTHON_CMD% -c "import struct,sys; print('Version:',sys.version.split()[0]); print('Arquitectura:',struct.calcsize('P')*8,'bits')"
if errorlevel 1 goto :error

if not exist "app.py" (
    echo ERROR: No se encuentra app.py.
    echo Ejecuta este archivo desde la carpeta raiz del proyecto Aura Media.
    goto :error
)
if not exist "requirements.txt" (
    echo ERROR: No se encuentra requirements.txt.
    goto :error
)

echo.
echo [1/4] Creando o actualizando entorno virtual...
%PYTHON_CMD% -m venv .venv
if errorlevel 1 goto :error
if not exist ".venv\Scripts\python.exe" (
    echo ERROR: No se creo .venv\Scripts\python.exe.
    goto :error
)

echo.
echo [2/4] Actualizando pip...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :error

echo.
echo [3/4] Instalando dependencias...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo.
echo [4/4] Generando AuraMedia.exe...
".venv\Scripts\python.exe" -m PyInstaller --noconfirm --clean --windowed --onefile --name AuraMedia --collect-all PySide6 --collect-all shiboken6 --hidden-import PySide6.QtMultimedia --hidden-import PySide6.QtMultimediaWidgets app.py
if errorlevel 1 goto :error

echo.
echo ==================================================
echo COMPILACION TERMINADA
echo Ejecutable: %CD%\dist\AuraMedia.exe
echo ==================================================
pause
exit /b 0

:error_path
echo ERROR: No se pudo abrir la carpeta del proyecto.
goto :error

:error
echo.
echo La compilacion se detuvo por el error indicado arriba.
echo Copia el mensaje completo si necesitas que lo revise.
pause
exit /b 1
