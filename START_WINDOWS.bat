@echo off
setlocal
cd /d "%~dp0"
title Product Feedback Intelligence
where py >nul 2>nul
if not errorlevel 1 (
  py -3.11 -c "import sys; assert sys.version_info >= (3,10)" >nul 2>nul
  if not errorlevel 1 (
    py -3.11 app.py
    goto :done
  )
  py -3 -c "import sys; assert sys.version_info >= (3,10)" >nul 2>nul
  if not errorlevel 1 (
    py -3 app.py
    goto :done
  )
)
where python >nul 2>nul
if not errorlevel 1 (
  python -c "import sys; assert sys.version_info >= (3,10)" >nul 2>nul
  if not errorlevel 1 (
    python app.py
    goto :done
  )
)
echo No working Python 3.10+ installation was found.
echo Run py -0p to check Python versions or install Python from python.org.
:done
pause
