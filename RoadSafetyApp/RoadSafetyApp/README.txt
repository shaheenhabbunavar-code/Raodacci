ROAD SAFETY APPLICATION
Extract ZIP, open RoadSafetyApp folder in VS Code. Use Python 3.11 or 3.12.
Windows PowerShell:
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
Open http://localhost:8501.
If Windows blocks PyArrow, use WSL2 with a separate Linux virtual environment; do not disable security.
MySQL: existing roadsafedb.safedata must contain the merged dataset. If absent, create database roadsafedb and import data/combined_road_safety.csv as safedata using MySQL Workbench Table Data Import Wizard. Enter your own credentials on SQL Analysis page. No password stored in code.
Test: Home should show 10000 records without filters; test city filter, data processing, EDA tabs, prediction, reports downloads and each SQL query. SQL results are independent of sidebar filters. Uploaded files are held in session memory; download merged data to persist it.
Data is synthetic. The original merge and regression were tested; live MySQL and browser execution require local verification.
