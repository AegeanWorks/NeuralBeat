@echo off
rem One-click NeuralBeat launcher (Windows): double-click this file.
rem First run creates an isolated .venv, installs the dependencies and
rem starts the app with the console-free pythonw interpreter.
setlocal
set "HERE=%~dp0"
cd /d "%HERE%"
set "VENV_PY=%HERE%.venv\Scripts\python.exe"
set "VENV_PYW=%HERE%.venv\Scripts\pythonw.exe"

goto :bootstrap

:notfound
echo.
echo Why: no Python 3.10+ was found to create the environment for NeuralBeat.
echo Fix: install Python 3.10 or newer from https://www.python.org/downloads/
echo      (tick "Add python.exe to PATH" during setup), then double-click
echo      this file again.
pause
exit /b 1

:oldpython
echo.
echo Why: NeuralBeat needs Python 3.10 or newer; this .venv is older.
echo Fix: install Python 3.10+, delete the .venv folder, then double-click
echo      this file again.
pause
exit /b 1

:notk
echo.
echo Why: Python is installed but its Tk support (tkinter) is missing.
echo Fix: reinstall Python and tick "tcl/tk and IDLE" in the installer,
echo      delete the .venv folder, then double-click this file again.
pause
exit /b 1

:bootstrap
if exist "%VENV_PY%" goto :deps

echo [NeuralBeat] First run: creating an isolated environment (.venv)...
py -3 -m venv ".venv" 2>nul
if exist "%VENV_PY%" goto :deps
python -m venv ".venv" 2>nul
if exist "%VENV_PY%" goto :deps
goto :notfound

:deps
"%VENV_PY%" -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 1>nul 2>&1
if errorlevel 1 goto :oldpython

"%VENV_PY%" -c "import tkinter" 1>nul 2>&1
if errorlevel 1 goto :notk

"%VENV_PY%" -c "import numpy, scipy, sounddevice, ttkbootstrap, matplotlib" 1>nul 2>&1
if not errorlevel 1 goto :run

echo [NeuralBeat] Installing dependencies (first run only, needs internet)...
"%VENV_PY%" -m pip install --quiet --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
  echo.
  echo Why: installing the dependencies failed - offline or a build error.
  echo Fix: check your connection and the messages above, then double-click
  echo      this file again. Persistent failures:
  echo      https://github.com/AegeanWorks/NeuralBeat/issues
  pause
  exit /b 1
)

:run
rem `start` returns before the app runs and a windowed launch exposes no
rem errorlevel, so a failed start cannot be detected here.
start "NeuralBeat" /d "%HERE%" "%VENV_PYW%" SourceCode.py
exit /b 0
