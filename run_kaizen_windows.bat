@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 kaizen_server.py
) else (
  python kaizen_server.py
)
if not %errorlevel%==0 (
  echo.
  echo Kaizen OS could not start. Make sure Python 3 is installed.
  pause
)
endlocal
