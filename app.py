"""FastAPI backend for the Sem-3 offline tutor.

Run:  uvicorn app:app --port 8000
Then open http://localhost:8000
"""

from __future__ import annotations

import json
import os

import httpx
from fastapi import FastAPI, File, Form, UploadFile
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from pydantic import BaseModel

import config
import rag
from ingest import read_file

app = FastAPI(title="Sem-3 Offline Tutor")

STATIC = os.path.join(os.path.dirname(__file__), "static")


# ---------------------------------------------------------------------------
# UI + metadata
# ---------------------------------------------------------------------------
@app.get("/")
def index():
    return FileResponse(os.path.join(STATIC, "index.html"))


@app.get("/api/subjects")
def subjects():
    stats = {}
    try:
        stats = rag.subject_stats()
    except Exception:  # store not built yet
        pass
    out = []
    for code, meta in config.SUBJECTS.items():
        s = stats.get(code, {"chunks": 0, "sources": []})
        out.append({"code": code, **meta, **s})
    return out


@app.get("/api/health")
def health():
    """Check Ollama and report which models are available."""
    try:
        r = httpx.get(f"{config.OLLAMA_URL}/api/tags", timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return {"ollama": True, "models": models,
                "chat_model": config.CHAT_MODEL,
                "embed_model": config.EMBED_MODEL}
    except Exception:
        return {"ollama": False, "models": [],
                "chat_model": config.CHAT_MODEL,
                "embed_model": config.EMBED_MODEL}


# ---------------------------------------------------------------------------
# Ask (streaming)
# ---------------------------------------------------------------------------
class AskBody(BaseModel):
    subject: str
    question: str
    history: list[dict] = []
    use_rag: bool = True


@app.post("/api/ask")
def ask(body: AskBody):
    if body.subject not in config.SUBJECTS:
        return JSONResponse({"error": "unknown subject"}, status_code=400)

    hits: list[dict] = []
    if body.use_rag:
        try:
            hits = rag.retrieve(body.subject, body.question)
        except Exception:
            hits = []  # empty store or embed model missing -> pure LLM mode

    messages = rag.build_messages(body.subject, body.question,
                                  body.history, hits)

    def stream():
        # first frame: the sources used, so UI can render citations
        yield json.dumps({"type": "sources",
                          "sources": [{"source": h["source"],
                                       "score": h["score"]} for h in hits]}) + "\n"
        try:
            with httpx.stream(
                "POST", f"{config.OLLAMA_URL}/api/chat",
                json={"model": config.CHAT_MODEL,
                      "messages": messages,
                      "stream": True,
                      "options": {"temperature": 0.3, "num_ctx": 8192}},
                timeout=None,
            ) as r:
                for line in r.iter_lines():
                    if not line:
                        continue
                    data = json.loads(line)
                    token = data.get("message", {}).get("content", "")
                    if token:
                        yield json.dumps({"type": "token",
                                          "text": token}) + "\n"
                    if data.get("done"):
                        break
        except httpx.ConnectError:
            yield json.dumps({"type": "error",
                              "text": "Cannot reach Ollama at "
                                      f"{config.OLLAMA_URL}. Start it with "
                                      "`ollama serve`."}) + "\n"
        yield json.dumps({"type": "done"}) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson")


# ---------------------------------------------------------------------------
# Upload + ingest from the UI
# ---------------------------------------------------------------------------
@app.post("/api/upload")
async def upload(subject: str = Form(...), file: UploadFile = File(...)):
    if subject not in config.SUBJECTS:
        return JSONResponse({"error": "unknown subject"}, status_code=400)
    if not file.filename.lower().endswith((".pdf", ".txt", ".md")):
        return JSONResponse({"error": "only .pdf .txt .md supported"},
                            status_code=400)
    folder = os.path.join(config.MATERIALS_DIR, subject)
    os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, os.path.basename(file.filename))
    with open(dest, "wb") as f:
        f.write(await file.read())
    try:
        n = rag.index_document(subject, dest, read_file(dest))
    except Exception as e:  # noqa: BLE001
        return JSONResponse({"error": f"indexing failed: {e}"},
                            status_code=500)
    return {"ok": True, "file": file.filename, "chunks": n}
