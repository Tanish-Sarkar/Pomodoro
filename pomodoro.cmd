@echo off
if exist "%~dp0.venv\Scripts\pythonw.exe" (start "" "%~dp0.venv\Scripts\pythonw.exe" "%~dp0app.py" focus) else (start "" pythonw "%~dp0app.py" focus)
