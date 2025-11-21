@echo off
REM PuTTY-Manager - Import Tool for Windows
REM =====================================
REM 
REM This batch file provides an easy way to import PuTTY configurations
REM using the PuTTY-Manager tool on Windows systems.

title PuTTY-Manager - Configuration Import Tool

echo.
echo ================================================================
echo                       PuTTY-Manager - Import Tool
echo ================================================================
echo.
echo This tool will import PuTTY configurations from exported files:
echo - Restore saved sessions
echo - Import SSH tunnels and port forwarding
echo - Restore host keys  
echo - Import terminal settings
echo - Restore connection configurations
echo.
echo ⚠️  IMPORTANT: This will modify your PuTTY registry settings!
echo    A backup will be created automatically before import.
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

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else if exist ".venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call .venv\Scripts\activate.bat
)

REM Install requirements if needed
echo Installing/updating dependencies...
pip install -r requirements.txt >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: Some dependencies may not have installed correctly.
)

echo.
echo ================================================================
echo                    Select Import File
echo ================================================================
echo.

REM Get list of configuration files
echo Available configuration files in current directory:
echo.
set file_count=0
for %%f in (*.json *.txt) do (
    set /a file_count+=1
    echo [!file_count!] %%f
    set "file!file_count!=%%f"
)

if %file_count%==0 (
    echo No configuration files found in current directory.
    echo Please ensure you have:
    echo - JSON export files (.json)
    echo - Text export files (.txt)
    echo.
    set /p custom_file="Enter path to configuration file: "
    if not exist "%custom_file%" (
        echo File not found: %custom_file%
        pause
        exit /b 1
    )
    set selected_file=%custom_file%
    goto import_options
)

echo [C] Custom file path
echo [E] Exit
echo.

set /p file_choice="Select configuration file (1-%file_count%/C/E): "

if /i "%file_choice%"=="E" goto exit
if /i "%file_choice%"=="C" (
    set /p custom_file="Enter path to configuration file: "
    if not exist "%custom_file%" (
        echo File not found: %custom_file%
        pause
        exit /b 1
    )
    set selected_file=%custom_file%
    goto import_options
)

REM Validate numeric choice
if "%file_choice%" gtr "%file_count%" (
    echo Invalid choice. Exiting.
    pause
    exit /b 1
)

if "%file_choice%" lss "1" (
    echo Invalid choice. Exiting.
    pause
    exit /b 1
)

call set selected_file=%%file%file_choice%%%

:import_options
echo.
echo ================================================================
echo                     Import Options
echo ================================================================
echo.
echo Selected file: %selected_file%
echo.

REM Preview the import first
echo Analyzing configuration file...
python putty_config_importer.py "%selected_file%" --preview
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Failed to analyze configuration file.
    echo Please check if the file is valid and try again.
    pause
    exit /b 1
)

echo.
echo ================================================================
echo                     Import Configuration
echo ================================================================
echo.
echo Choose an import option:
echo.
echo [1] Quick Import (import everything, create backup)
echo [2] Import without backup (faster, no safety net)
echo [3] Import without overwriting existing sessions
echo [4] Import specific sessions only
echo [5] Custom options
echo [6] Exit
echo.

set /p import_choice="Enter your choice (1-6): "

if "%import_choice%"=="1" goto quick_import
if "%import_choice%"=="2" goto no_backup_import
if "%import_choice%"=="3" goto no_overwrite_import
if "%import_choice%"=="4" goto selective_import
if "%import_choice%"=="5" goto custom_import
if "%import_choice%"=="6" goto exit
if "%import_choice%"=="" goto quick_import

echo Invalid choice. Using quick import...
goto quick_import

:quick_import
echo.
echo Running quick import with backup...
echo ⚠️  This will overwrite existing sessions with the same names!
echo.
set /p confirm="Continue? (y/n): "
if /i not "%confirm%"=="y" goto import_options
python putty_config_importer.py "%selected_file%" --verbose
goto show_results

:no_backup_import
echo.
echo Running import without backup...
echo ⚠️  NO BACKUP will be created! This cannot be undone!
echo.
set /p confirm="Are you sure? (y/n): "
if /i not "%confirm%"=="y" goto import_options
python putty_config_importer.py "%selected_file%" --no-backup --verbose
goto show_results

:no_overwrite_import
echo.
echo Running import without overwriting existing sessions...
python putty_config_importer.py "%selected_file%" --no-overwrite --verbose
goto show_results

:selective_import
echo.
set /p sessions="Enter session names to import (comma-separated): "
if "%sessions%"=="" goto import_options
echo Running selective import for: %sessions%
python putty_config_importer.py "%selected_file%" --sessions "%sessions%" --verbose
goto show_results

:custom_import
echo.
echo Custom import options:
echo Available flags:
echo   --no-backup        : Skip creating backup
echo   --no-overwrite     : Don't overwrite existing sessions
echo   --no-host-keys     : Skip importing SSH host keys
echo   --no-jump-list     : Skip importing jump list
echo   --sessions "S1,S2" : Import only specific sessions
echo   --verbose          : Show detailed logging
echo.
set /p custom_options="Enter custom options: "
echo Running custom import: %custom_options%
python putty_config_importer.py "%selected_file%" %custom_options%
goto show_results

:show_results
echo.
if %errorlevel%==0 (
    echo ================================================================
    echo                    Import Completed Successfully!
    echo ================================================================
    echo.
    echo Your PuTTY configuration has been imported.
    echo.
    echo Next steps:
    echo 1. Open PuTTY to verify your sessions are available
    echo 2. Test connections to ensure everything works correctly
    echo 3. Check the log file for any warnings: putty_import.log
    echo.
    if exist "putty_backup_*.json" (
        echo 📁 Backup files created (in case you need to restore):
        for %%f in (putty_backup_*.json) do echo    %%f
        echo.
    )
    echo Would you like to:
    echo [1] Open PuTTY to test
    echo [2] View the import log
    echo [3] Import another configuration
    echo [4] Exit
    echo.
    set /p action="Enter your choice (1-4): "
    
    if "%action%"=="1" (
        start putty.exe >nul 2>&1
        if %errorlevel% neq 0 (
            echo PuTTY not found in PATH. Please open PuTTY manually.
        )
    )
    if "%action%"=="2" if exist "putty_import.log" notepad putty_import.log
    if "%action%"=="3" goto import_options
    
) else (
    echo ================================================================
    echo                      Import Failed!
    echo ================================================================
    echo.
    echo There was an error during the import process.
    echo.
    if exist "putty_import.log" (
        echo Check the log file for details: putty_import.log
        echo.
        set /p viewlog="View log file now? (y/n): "
        if /i "%viewlog%"=="y" notepad putty_import.log
    )
    echo.
    echo Common issues:
    echo - Invalid configuration file format
    echo - Registry access permissions
    echo - Corrupted export data
    echo - Python dependency issues
    echo.
    echo Troubleshooting:
    echo 1. Verify the export file is valid
    echo 2. Try running as administrator
    echo 3. Check if the export file is from a compatible PuTTY version
    echo.
)

:exit
echo.
echo Thank you for using PuTTY Configuration Importer!
echo.
pause