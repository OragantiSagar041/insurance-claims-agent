@echo off
echo ==========================================================
echo  Insurance Claims AI Agent Runner
echo ==========================================================
echo.

REM 1. Create Virtual Environment if not exists
if not exist "venv" (
    echo [INFO] Creating Python virtual environment...
    python -m venv venv
)

REM 2. Install Dependencies explicitly using venv pip
echo [INFO] Installing required libraries...
venv\Scripts\python -m pip install --upgrade pip >nul 2>&1
venv\Scripts\pip install -r requirements.txt

REM 3. Handle .env file
if not exist ".env" (
    echo [WARNING] No .env file found. Copying .env.example...
    copy .env.example .env >nul
    echo [Action Required] Please open .env and insert your GROQ_API_KEY.
)

REM 4. Generate Dummy PDF
echo [INFO] Generating dummy claim PDF...
venv\Scripts\python src/utils.py data/input/sample_claim.pdf

REM 5. Run Main Agent
echo [INFO] Running agent...
venv\Scripts\python main.py --input "data/input/sample_claim.pdf"

echo.
echo [DONE] Processing complete. Check data/output for results.
pause
