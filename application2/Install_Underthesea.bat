@echo off
setlocal

set "ROOT=%~dp0"
set "APP_ROOT=%ROOT%VietOCRApp"
set "PYTHON=%ROOT%Python\python.exe"
set "PATH=%ROOT%Python;%ROOT%Python\DLLs;%ROOT%Python\Lib\site-packages\torch\lib;%ROOT%Python\Lib\site-packages\paddle\libs;%PATH%"

if not exist "%PYTHON%" (
    echo Could not find the bundled Python runtime at:
    echo %PYTHON%
    pause
    exit /b 1
)

"%PYTHON%" -m pip install -r "%APP_ROOT%\requirements.txt"
if errorlevel 1 (
    echo Dependency installation failed.
    pause
    exit /b 1
)

echo Underthesea dependency installation completed.
pause
