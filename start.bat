@echo off
REM Start the Sem-3 offline tutor (Windows)
curl -s http://localhost:11434/api/tags >nul 2>&1 || start /b ollama serve
timeout /t 3 >nul
uvicorn app:app --port 8000
