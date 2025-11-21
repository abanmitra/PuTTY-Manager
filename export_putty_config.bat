@echo off
REM PuTTY-Manager - Export Tool for Windows
REM =====================================
REM 
REM This batch file provides an easy way to export PuTTY configurations
REM using the PuTTY-Manager tool on Windows systems.

title PuTTY-Manager - Configuration Export Tool

echo.
echo ================================================================
echo                       PuTTY-Manager - Export Tool
echo ================================================================
echo.
echo This tool will export all your PuTTY configurations including:
echo - Saved sessions
echo - SSH tunnels and port forwarding
echo - Host keys  
echo - Terminal settings
echo - Connection configurations
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher and try again.
    echo Download from: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo Python is available. Checking dependencies...
echo.

REM Install dependencies if needed
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo WARNING: Could not create virtual environment. Continuing with system Python.
    ) else (
        echo Virtual environment created successfully.
    )
)

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
)

REM Install requirements
echo Installing/updating dependencies...
pip install -r requirements.txt >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: Some dependencies may not have installed correctly.
    echo This might still work if you have the required modules already.
)

echo.
echo ================================================================
echo                     Export Options
echo ================================================================
echo.
echo Choose an export option:
echo.
echo [1] Quick Export (default settings)
echo [2] Export with JSON format
echo [3] Custom filename
echo [4] Advanced options
echo [5] Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto quick_export
if "%choice%"=="2" goto json_export  
if "%choice%"=="3" goto custom_export
if "%choice%"=="4" goto advanced_export
if "%choice%"=="5" goto exit
if "%choice%"=="" goto quick_export

echo Invalid choice. Using quick export...
goto quick_export

:quick_export
echo.
echo Running quick export with default settings...
python putty_config_exporter.py
goto show_results

:json_export
echo.
echo Running export with JSON format...
python putty_config_exporter.py --json
goto show_results

:custom_export
echo.
set /p filename="Enter output filename (without extension): "
if "%filename%"=="" set filename=my_putty_config
echo Running export with custom filename: %filename%
python putty_config_exporter.py --output "%filename%" --json
goto show_results

:advanced_export
echo.
echo Advanced options:
set /p options="Enter additional options (e.g., --verbose --output myfile): "
echo Running export with options: %options%
python putty_config_exporter.py %options%
goto show_results

:show_results
echo.
if %errorlevel%==0 (
    echo ================================================================
    echo                    Export Completed Successfully!
    echo ================================================================
    echo.
    echo Your PuTTY configuration has been exported.
    echo Check the current directory for the output files.
    echo.
    echo Would you like to:
    echo [1] Open the output directory
    echo [2] View the log file
    echo [3] Run another export
    echo [4] Exit
    echo.
    set /p action="Enter your choice (1-4): "
    
    if "%action%"=="1" explorer .
    if "%action%"=="2" if exist "putty_export.log" notepad putty_export.log
    if "%action%"=="3" goto quick_export
    
) else (
    echo ================================================================
    echo                      Export Failed!
    echo ================================================================
    echo.
    echo There was an error during the export process.
    echo.
    if exist "putty_export.log" (
        echo Check the log file for details: putty_export.log
        echo.
        set /p viewlog="View log file now? (y/n): "
        if /i "%viewlog%"=="y" notepad putty_export.log
    )
    echo.
    echo Common issues:
    echo - PuTTY is not installed or has no saved configurations
    echo - Registry access permissions
    echo - Python dependency issues
    echo.
)

:exit
echo.
echo Thank you for using PuTTY Configuration Exporter!
echo.
pause