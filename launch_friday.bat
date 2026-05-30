@echo off
title Launching F.R.I.D.A.Y. Protocol...
echo ===================================================
echo           INITIALIZING F.R.I.D.A.Y. SYSTEM
echo ===================================================

:: 1. Start the MCP Server in a minimized background window
echo [1/3] Launching MCP Server...
start /min cmd /c "cd /d C:\path\to\your\mcp-server && npm run dev"

:: Wait 2 seconds for the MCP server to spin up safely
timeout /t 2 /nobreak > nul

:: 2. Activate Python Virtual Environment and run the LiveKit Agent
echo [2/3] Activating environment and waking up Agent...
start cmd /k "cd /d C:\path\to\your\friday-project && call .venv\Scripts\activate && python agent.py"

:: 3. Optional: Open the LiveKit Sandbox or local UI in your browser
echo [3/3] Opening LiveKit Interface...
start "" "https://sandbox.livekit.io/"

echo ===================================================
echo     System deployed. Check the terminal windows.
echo ===================================================
exit