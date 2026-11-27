@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title Shipping AI Agent - Docker Local Setup

echo ======================================================
echo   Shipping AI Agent - ONE-CLICK LOCAL SETUP
 echo   Existing n8n workflows will NOT be deleted.
echo ======================================================
echo.
echo [1/6] Checking Docker Desktop ...
where docker >nul 2>&1
if errorlevel 1 goto docker_problem
docker info >nul 2>&1
if errorlevel 1 goto docker_problem

echo [2/6] Checking your existing n8n container ...
docker inspect n8n >nul 2>&1
if errorlevel 1 goto n8n_missing
for /f "delims=" %%S in ('docker inspect -f "{{.State.Running}}" n8n') do set "N8N_RUNNING=%%S"
if /I not "%N8N_RUNNING%"=="true" (
  echo Starting the existing n8n container ...
  docker start n8n
  if errorlevel 1 goto failure
)

echo [3/6] Creating a PRIVATE Docker network for the project ...
docker network inspect shipping_local >nul 2>&1
if errorlevel 1 (
  docker network create shipping_local
  if errorlevel 1 goto failure
)
rem Connecting an already-connected container returns an error; that is safe.
docker network connect shipping_local n8n >nul 2>&1

echo [4/6] Installing or starting Ollama in its OWN container ...
docker inspect shipping-ollama >nul 2>&1
if errorlevel 1 (
  docker run -d --name shipping-ollama --network shipping_local -v shipping_ollama_data:/root/.ollama ollama/ollama
  if errorlevel 1 goto failure
) else (
  docker start shipping-ollama >nul 2>&1
  docker network connect shipping_local shipping-ollama >nul 2>&1
)

echo [5/6] Downloading the free Qwen2.5 3B model (about 2 GB once) ...
docker exec shipping-ollama ollama pull qwen2.5:3b
if errorlevel 1 goto failure

echo Testing connection from inside n8n to Ollama ...
docker exec n8n node -e "fetch('http://shipping-ollama:11434/api/tags').then(r=>{if(!r.ok)throw Error('HTTP '+r.status);return r.json()}).then(d=>{if(!(d.models||[]).some(m=>m.name.startsWith('qwen2.5:3b')))throw Error('Model not ready');console.log('SUCCESS: n8n can reach Ollama and Qwen2.5 3B is installed.')}).catch(e=>{console.error(e);process.exit(1)})"
if errorlevel 1 goto failure

echo [6/6] Importing the two demo workflows into your existing n8n ...
if not exist "01_n8n_Shipping_AI_Agent.json" goto missing_files
if not exist "02_n8n_Complaint_Classifier_DOCKER.json" goto missing_files
if exist "SETUP_IMPORTED_AGENT.flag" goto skip_agent_import
docker cp "01_n8n_Shipping_AI_Agent.json" n8n:/tmp/shipping_ai_agent.json
if errorlevel 1 goto failure
docker exec n8n n8n import:workflow --input=/tmp/shipping_ai_agent.json
if errorlevel 1 goto import_problem
> "SETUP_IMPORTED_AGENT.flag" echo Agent workflow imported from this folder.
:skip_agent_import
if exist "SETUP_IMPORTED_CLASSIFIER.flag" goto ready
docker cp "02_n8n_Complaint_Classifier_DOCKER.json" n8n:/tmp/shipping_classifier.json
if errorlevel 1 goto failure
docker exec n8n n8n import:workflow --input=/tmp/shipping_classifier.json
if errorlevel 1 goto import_problem
> "SETUP_IMPORTED_CLASSIFIER.flag" echo Classifier workflow imported from this folder.
goto ready

:ready
echo.
echo ======================================================
echo   SETUP COMPLETED: Ollama + n8n network ready!
echo ======================================================
echo   In n8n, open the imported Shipping AI Agent workflow.
echo   Configure the Ollama Chat Model credential:
echo      Base URL: http://shipping-ollama:11434
echo      API key: LEAVE EMPTY
 echo   Model: qwen2.5:3b
 echo   Then test Open Chat with 'Hello'.
echo.
echo   The demo classifier workflow needs NO credential.
echo   The Power BI file is a separate Excel input, not a PBIX.
echo.
echo Discovering n8n browser URL ...
set "N8N_PORT="
for /f "tokens=2 delims=:" %%P in ('docker port n8n 5678/tcp ^| findstr /c:"0.0.0.0"') do set "N8N_PORT=%%P"
if defined N8N_PORT (
  echo Open n8n: http://localhost:%N8N_PORT%
  start "" "http://localhost:%N8N_PORT%"
) else (
  echo Run 'docker port n8n' to discover its browser address.
)
echo.
pause
exit /b 0

:docker_problem
echo ERROR: Docker Desktop is missing or not running.
echo Open Docker Desktop and try RUN_SETUP.cmd again.
goto stop

:n8n_missing
echo ERROR: The existing n8n container named 'n8n' was not found.
echo Nothing has been deleted. Run 'docker ps -a' and check its exact name.
goto stop

:missing_files
echo ERROR: Missing project JSON files. Extract ALL ZIP contents into one folder.
goto stop

:import_problem
echo WARNING: Ollama and Docker were set up, but workflow import failed.
echo You can import the two JSON files manually in n8n: Editor - ... - Import from File.
goto stop

:failure
echo ERROR: A Docker setup or connection step failed.
echo Nothing in your existing n8n was deleted.
echo Take a screenshot of this window for troubleshooting.
:stop
echo.
pause
exit /b 1
