@echo off
REM Activate the virtual environment
call "D:\new pro - Copy (2)\venv\Scripts\activate.bat"

REM Install required packages
pip install pandas scikit-learn joblib matplotlib seaborn

REM Run the test import script to verify installation
python test_import.py