#!/usr/bin/env bash
# Start the Sem-3 offline tutor (Linux/macOS)
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
  echo "Starting ollama..."; (ollama serve > /dev/null 2>&1 &); sleep 3
fi
uvicorn app:app --port 8000
