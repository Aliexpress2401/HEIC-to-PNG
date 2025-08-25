@echo off
echo Setting up HEIC to PNG converter for Windows...
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo Setup complete! Use run.bat to convert files.
pause