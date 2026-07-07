#!/bin/sh
# Wait for Ollama, ensure models exist, build index, serve.
set -e
OLLAMA_URL="${OLLAMA_URL:-http://ollama:11434}"

echo "Waiting for Ollama at $OLLAMA_URL ..."
until python - << PY
import httpx, sys
try:
    httpx.get("$OLLAMA_URL/api/tags", timeout=3); sys.exit(0)
except Exception:
    sys.exit(1)
PY
do sleep 2; done
echo "Ollama is up."

echo "Waiting for embedding model (ollama-init pulls it on first run) ..."
until python - << PY
import httpx, sys, os
r = httpx.get("$OLLAMA_URL/api/tags", timeout=5).json()
names = [m["name"] for m in r.get("models", [])]
need = os.environ.get("TUTOR_EMBED_MODEL", "nomic-embed-text").split(":")[0]
sys.exit(0 if any(n.startswith(need) for n in names) else 1)
PY
do sleep 5; done

echo "Indexing seed notes + materials/ (idempotent) ..."
python ingest.py || echo "Ingest failed; continuing (pure-LLM mode still works)."

exec uvicorn app:app --host 0.0.0.0 --port 8000
