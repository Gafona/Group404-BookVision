@echo off
setlocal

set "ROOT=%~dp0"
set "APP_ROOT=%ROOT%VietOCRApp"
set "PYTHON=%ROOT%Python\python.exe"
set "PADDLE_PDX_CACHE_HOME=%ROOT%models\.paddlex"
set "PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True"
set "TEMP=%ROOT%models\temp"
set "TMP=%ROOT%models\temp"
set "PYTHONUTF8=1"
set "PATH=%ROOT%Python;%ROOT%Python\DLLs;%ROOT%Python\Lib\site-packages\torch\lib;%ROOT%Python\Lib\site-packages\paddle\libs;%PATH%"

if not exist "%PYTHON%" (
    echo Could not find the bundled Python runtime at:
    echo %PYTHON%
    pause
    exit /b 1
)

if not exist "%TEMP%" mkdir "%TEMP%"
"%PYTHON%" -c "import underthesea" >nul 2>nul
if errorlevel 1 (
    echo Underthesea is not installed yet. Run Install_Underthesea.bat first.
    pause
    exit /b 1
)

pushd "%APP_ROOT%"
"%PYTHON%" -m streamlit run streamlit_app.py --server.address=127.0.0.1 --server.headless=false --browser.gatherUsageStats=false
set "APP_EXIT=%ERRORLEVEL%"
popd

exit /b %APP_EXIT%
