# Sem-3 Offline Tutor (NIT Trichy CSE)

A fully offline AI study assistant for the 3rd-semester CSE subjects:
MAIR31, CSPC31, CSPC32, CSPC33, CSPC34, CSPE01, CSLR31, CSLR32.

Architecture: **Ollama (local LLM + embeddings) + ChromaDB (vector store) +
FastAPI + vanilla-JS UI**. No cloud calls, no API keys, no telemetry. After the
one-time model download, everything runs on the laptop with WiFi off.

## Architecture

![System architecture](docs/architecture.svg)

### Components

| Component | Where | Role |
|---|---|---|
| Frontend | `static/index.html`, served by the tutor | Single-file vanilla-JS UI: subject tabs, streaming chat with citation chips, RAG toggle, PDF upload. Zero CDN dependencies, system fonts only - renders with WiFi off. |
| `tutor` (FastAPI) | Docker service, port 8000 (the only published port) | Serves the UI and API; the only component that talks to Ollama and ChromaDB. |
| `ollama` | Docker service, internal network only | Runs both models: `gemma3:4b` (generation) and `nomic-embed-text` (embeddings). Reachable by the tutor at `http://ollama:11434` via Docker DNS; never exposed to the host. |
| `ollama-init` | One-shot Docker service | Waits for `ollama` to pass its healthcheck, pulls the two models into the `ollama_models` volume, exits. `restart: on-failure` retries transient registry stalls. |
| ChromaDB | Embedded in the tutor process | Persistent vector store at `storage/chroma`; cosine HNSW index over all chunks, metadata-filtered by subject code. |

### API surface

| Endpoint | Purpose |
|---|---|
| `GET /` | The UI |
| `GET /api/subjects` | Subjects from `config.py` + per-subject chunk counts and indexed sources |
| `GET /api/health` | Ollama reachability and which models are present (drives the header badge) |
| `POST /api/ask` | Streaming answer (NDJSON, see below) |
| `POST /api/upload` | Save a PDF/txt/md into `materials/<CODE>/` and index it immediately |

### Query flow (per question)

![Query flow](docs/query_flow.svg)

1. Browser POSTs `{subject, question, history, use_rag}`.
2. Tutor embeds the question with `nomic-embed-text` (same model used at
   ingestion - query and corpus must share one embedding space).
3. ChromaDB returns the top 6 chunks with `where={subject: <code>}` -
   the filter is why a Data Structures question never retrieves OR notes.
4. Prompt assembly (`rag.py`): exam-tutor system prompt + retrieved excerpts
   tagged with source filenames + the last 6 turns of history + the question.
5. `gemma3:4b` generates with streaming (temperature 0.3, 8k context); the
   tutor proxies tokens back as they arrive.

**NDJSON stream protocol** (one JSON object per line):

```
{"type": "sources", "sources": [{"source": "weiss_ch4.pdf", "score": 0.81}]}
{"type": "token", "text": "An AVL tree"}
{"type": "token", "text": " is a self-balancing..."}
{"type": "done"}
```

The `sources` frame comes first, so the UI renders citation chips before the
first token. A `{"type": "error"}` frame carries human-readable failures
(e.g. Ollama unreachable). If retrieval fails or the subject has no chunks,
`sources` is empty and the model answers from its own knowledge - graceful
degradation, never a hard error.

### Ingestion pipeline

![Ingestion pipeline](docs/ingestion.svg)

All four entry points (shipped seed notes, UI upload, `python ingest.py`,
`fetch_open_materials.py`) share one path: extract text (pypdf for PDFs),
chunk to ~1100 characters with 180 overlap breaking on sentence boundaries,
embed in batches of 16 via Ollama, upsert to ChromaDB.

Chunk ids are deterministic - `subject:filename:index:content-hash` - so
every re-ingestion (including the one the container runs on every start)
updates in place instead of duplicating. Ingestion is idempotent by
construction.

### Persistence

| Store | Type | Contents | Survives |
|---|---|---|---|
| `ollama_models` | Named volume | ~3.3 GB model weights | Rebuilds, `compose down` |
| `./materials` | Bind mount | Your PDFs, per subject folder | Everything (it's on the host) |
| `./storage/chroma` | Bind mount | Vector index | Everything |

The tutor image is stateless and rebuildable at will; everything that
accumulates value lives in mounts that outlast any container.

### The offline guarantee

Two design decisions carry it:

1. Embeddings are computed app-side through Ollama and passed to ChromaDB
   explicitly - Chroma never attempts to download its default ONNX embedding
   model.
2. The frontend has no external resources: no CDN scripts, no web fonts.

After the one-time model pull, the network cable is optional. Swapping the
generation model is one env var (`TUTOR_CHAT_MODEL=gemma3:12b`) because the
LLM is deliberately stateless and interchangeable.

## 1. Quick start with Docker (recommended)

Everything — Ollama, model pulls, indexing, the app — in one command:

```bash
docker compose up -d --build
```

First run: `ollama-init` pulls the models (~3 GB, one time, stored in the
`ollama_models` volume); the tutor container waits for the embed model, indexes
the seed notes, then serves on **http://localhost:8000**. After that first run,
the whole stack works with internet off.

- Different model: `TUTOR_CHAT_MODEL=gemma3:12b docker compose up -d --build`
- NVIDIA GPU: uncomment the `deploy` block in `docker-compose.yml`
  (needs nvidia-container-toolkit).
- `./materials` and `./storage` are bind-mounted, so PDFs dropped on the host
  are visible inside; re-index with
  `docker compose exec tutor python ingest.py`.
- Logs: `docker compose logs -f tutor`

## 2. Manual setup without Docker

**a. Install Ollama** — https://ollama.com/download (Windows/macOS/Linux).

**b. Pull the models** (~3 GB total):
```bash
ollama pull gemma3:4b          # tutor model
ollama pull nomic-embed-text   # embedding model (274 MB)
```

**c. Install Python deps** (Python 3.10+):
```bash
pip install -r requirements.txt
```

**d. Build the index** (seed notes for all 8 subjects ship with the project):
```bash
python ingest.py
```

### Run (manual setup)

```bash
ollama serve                      # if not already running as a service
uvicorn app:app --port 8000
```
Open **http://localhost:8000**. Pick a subject tab, ask doubts.

Or use `start.sh` / `start.bat`.

## 3. Open study materials (one-time download, then offline)

The prescribed textbooks are copyrighted and are NOT bundled - add your own
legally obtained copies to `materials/<CODE>/`. For openly licensed
equivalents, run once with internet:

```bash
python fetch_open_materials.py
# or inside Docker:
docker compose exec tutor python fetch_open_materials.py
```

Downloads and auto-indexes (verified links, licenses noted in the script):

| Subject | Open book | License |
|---|---|---|
| CSPC32, CSLR31 | Pat Morin, *Open Data Structures* (C++) | CC BY 2.5 |
| CSPE01 | Oscar Levin, *Discrete Mathematics: An Open Introduction* 3e | CC BY-SA 4.0 |
| MAIR31 | Grinstead & Snell, *Introduction to Probability* | GNU FDL |
| MAIR31 | Jon Lee, *A First Course in Linear Optimization* | CC BY-SA |
| CSPC31 | Krishnamurthi, *PLAI* 3e | CC BY-NC-SA |

CSPC33 / CSPC34 / CSLR32 have no well-known openly downloadable textbook;
the shipped seed notes cover the syllabus, and NPTEL course transcripts
("Digital Circuits", "Computer Organization and Architecture" - free at
nptel.ac.in) are the best manual additions: download, drop into
`materials/<CODE>/`, run `python ingest.py <CODE>`.

## 4. Adding textbook PDFs / class notes

Two ways:
- Click **“+ add PDF/notes”** in the UI (indexes immediately), or
- Drop files into `materials/<CODE>/` (e.g. `materials/CSPC32/weiss_ch4.pdf`)
  and run `python ingest.py CSPC32`.

Supported: `.pdf`, `.txt`, `.md` (text-based PDFs; scanned PDFs need OCR first).
Answers cite the source file names they used. The **use notes (RAG)** toggle
switches between grounded answers and pure-model answers.

## 5. Model options

Set via environment variable `TUTOR_CHAT_MODEL` or edit `config.py`:

| Model        | RAM/VRAM      | Notes                                   |
|--------------|---------------|-----------------------------------------|
| `gemma3:4b`  | 8 GB RAM      | Default; good balance for CS/math       |
| `qwen2.5:3b` | 6 GB RAM      | Lighter; strong at math notation        |
| `llama3.2:3b`| 6 GB RAM      | Lightest reasonable option              |
| `gemma3:12b` | 16 GB / GPU   | Noticeably better derivations           |

## 6. Layout

```
config.py          subjects (timetable), books, model settings
rag.py             chunking, Ollama embeddings, ChromaDB, prompts
ingest.py          CLI indexer (seed notes + materials/)
app.py             FastAPI: /api/subjects /api/ask (streaming) /api/upload /api/health
static/index.html  self-contained UI (no CDN - works with WiFi off)
seed_notes/        per-subject topic notes indexed on day one
materials/<CODE>/  your PDFs and notes
storage/chroma/    persistent vector index
docs/              architecture diagrams (SVG)
```

## 7. Troubleshooting

- **“ollama offline” badge** → run `ollama serve`, refresh.
- **“pull: …” badge** → the listed model isn't downloaded yet.
- **Empty/weak answers with RAG on** → that subject has few indexed chunks;
  add the reference book PDFs.
- **Slow first token** → model is loading into memory; subsequent questions
  are much faster. Keep Ollama running.
- **`ollama-init` exits with `no such host`** -> it started before the
  `ollama` service was ready. The compose file guards this with a healthcheck
  and `restart: on-failure`; to recover manually:
  `docker compose exec ollama ollama pull nomic-embed-text && docker compose exec ollama ollama pull gemma3:4b`.
  The tutor polls every 5s and unsticks itself once the embed model lands.
- **Model pull stalls at the same %** -> pulls are resumable; retry first.
  If a VPN/proxy is on, disconnect (Docker bridge MTU issues kill large
  transfers). As a bypass, pull with host networking into the same volume:
  `docker run --rm --network host -v <project>_ollama_models:/root/.ollama ollama/ollama pull gemma3:4b`.
- **Native Ollama already on the machine** -> skip the Docker ollama service
  entirely: set `OLLAMA_URL=http://host.docker.internal:11434` on the tutor
  (add `extra_hosts: ["host.docker.internal:host-gateway"]` on Linux, and set
  `OLLAMA_HOST=0.0.0.0` on the native service so the container can reach it).
