"""RAG core: chunking, embeddings via Ollama, ChromaDB persistence, retrieval.

Fully offline: embeddings come from the local Ollama server (nomic-embed-text),
so ChromaDB never tries to download its default ONNX model.
"""

from __future__ import annotations

import hashlib
import os
from typing import Iterable

import chromadb
import httpx

import config


# ---------------------------------------------------------------------------
# Chunking
# ---------------------------------------------------------------------------
def chunk_text(text: str, size: int = config.CHUNK_SIZE,
               overlap: int = config.CHUNK_OVERLAP) -> list[str]:
    """Paragraph-aware sliding-window chunking."""
    text = " ".join(text.split())  # normalise whitespace
    if not text:
        return []
    chunks, start = [], 0
    while start < len(text):
        end = min(start + size, len(text))
        # try to break on a sentence boundary near the end
        if end < len(text):
            dot = text.rfind(". ", start + size // 2, end)
            if dot != -1:
                end = dot + 1
        chunks.append(text[start:end].strip())
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return [c for c in chunks if len(c) > 40]


# ---------------------------------------------------------------------------
# Embeddings (Ollama)
# ---------------------------------------------------------------------------
def embed_batch(texts: list[str]) -> list[list[float]]:
    out = []
    with httpx.Client(timeout=120) as client:
        for t in texts:
            r = client.post(f"{config.OLLAMA_URL}/api/embeddings",
                            json={"model": config.EMBED_MODEL, "prompt": t})
            r.raise_for_status()
            out.append(r.json()["embedding"])
    return out


def embed_one(text: str) -> list[float]:
    return embed_batch([text])[0]


# ---------------------------------------------------------------------------
# Vector store
# ---------------------------------------------------------------------------
_client: chromadb.PersistentClient | None = None


def collection():
    global _client
    if _client is None:
        os.makedirs(config.CHROMA_DIR, exist_ok=True)
        _client = chromadb.PersistentClient(path=config.CHROMA_DIR)
    return _client.get_or_create_collection(
        "sem3", metadata={"hnsw:space": "cosine"})


def _chunk_id(subject: str, source: str, idx: int, text: str) -> str:
    h = hashlib.sha1(text.encode()).hexdigest()[:10]
    return f"{subject}:{os.path.basename(source)}:{idx}:{h}"


def index_document(subject: str, source: str, text: str) -> int:
    """Chunk + embed + upsert one document. Returns chunk count."""
    chunks = chunk_text(text)
    if not chunks:
        return 0
    col = collection()
    B = 16
    for i in range(0, len(chunks), B):
        batch = chunks[i:i + B]
        col.upsert(
            ids=[_chunk_id(subject, source, i + j, c) for j, c in enumerate(batch)],
            embeddings=embed_batch(batch),
            documents=batch,
            metadatas=[{"subject": subject,
                        "source": os.path.basename(source)} for _ in batch],
        )
    return len(chunks)


def retrieve(subject: str, question: str, k: int = config.TOP_K):
    col = collection()
    res = col.query(
        query_embeddings=[embed_one(question)],
        n_results=k,
        where={"subject": subject},
        include=["documents", "metadatas", "distances"],
    )
    hits = []
    for doc, meta, dist in zip(res["documents"][0],
                               res["metadatas"][0],
                               res["distances"][0]):
        hits.append({"text": doc, "source": meta["source"],
                     "score": round(1 - dist, 3)})
    return hits


def subject_stats() -> dict[str, dict]:
    col = collection()
    stats = {}
    for code in config.SUBJECTS:
        got = col.get(where={"subject": code}, include=["metadatas"])
        sources = sorted({m["source"] for m in got["metadatas"]})
        stats[code] = {"chunks": len(got["ids"]), "sources": sources}
    return stats


# ---------------------------------------------------------------------------
# Prompting
# ---------------------------------------------------------------------------
SYSTEM_TMPL = """You are an offline study tutor for a B.Tech CSE student at NIT Trichy.
Current subject: {code} - {name}.
Answer like a patient senior: correct, exam-oriented, step by step for numericals,
with small examples or truth tables/diagrams in text where useful.
If reference excerpts are provided, ground your answer in them and mention the
source file name when you rely on it. If the excerpts do not cover the question,
say so briefly and answer from your own knowledge of the subject.
Use plain text math (e.g. P(A|B), O(n log n)); keep answers focused."""


def build_messages(subject: str, question: str,
                   history: list[dict], hits: list[dict]) -> list[dict]:
    meta = config.SUBJECTS[subject]
    sys = SYSTEM_TMPL.format(code=subject, name=meta["name"])
    ctx = ""
    if hits:
        blocks = [f"[{h['source']}] {h['text']}" for h in hits]
        ctx = "\n\nReference excerpts:\n" + "\n---\n".join(blocks)
    msgs = [{"role": "system", "content": sys + ctx}]
    msgs += history[-6:]  # short rolling memory
    msgs.append({"role": "user", "content": question})
    return msgs
