# Sem-3 Offline Tutor (NIT Trichy CSE)

A fully offline AI study assistant for the 3rd-semester CSE subjects:
MAIR31, CSPC31, CSPC32, CSPC33, CSPC34, CSPE01, CSLR31, CSLR32.

Architecture: **Ollama (local LLM + embeddings) + ChromaDB (vector store) +
FastAPI + vanilla-JS UI**. No cloud calls, no API keys, no telemetry. After the
one-time model download, everything runs on the laptop with WiFi off.

```
Question -> embed (nomic-embed-text) -> ChromaDB top-k (subject-filtered)
         -> prompt with retrieved excerpts -> gemma3:4b (streaming) -> UI
```

## 1. One-time setup (internet needed only here)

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

## 2. Run

```bash
ollama serve                      # if not already running as a service
uvicorn app:app --port 8000
```
Open **http://localhost:8000**. Pick a subject tab, ask doubts.

Or use `start.sh` / `start.bat`.


## Docker (recommended)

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

## Open study materials (one-time download, then offline)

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

## 3. Adding textbook PDFs / class notes

Two ways:
- Click **“+ add PDF/notes”** in the UI (indexes immediately), or
- Drop files into `materials/<CODE>/` (e.g. `materials/CSPC32/weiss_ch4.pdf`)
  and run `python ingest.py CSPC32`.

Supported: `.pdf`, `.txt`, `.md` (text-based PDFs; scanned PDFs need OCR first).
Answers cite the source file names they used. The **use notes (RAG)** toggle
switches between grounded answers and pure-model answers.

## 4. Model options

Set via environment variable `TUTOR_CHAT_MODEL` or edit `config.py`:

| Model        | RAM/VRAM      | Notes                                   |
|--------------|---------------|-----------------------------------------|
| `gemma3:4b`  | 8 GB RAM      | Default; good balance for CS/math       |
| `qwen2.5:3b` | 6 GB RAM      | Lighter; strong at math notation        |
| `llama3.2:3b`| 6 GB RAM      | Lightest reasonable option              |
| `gemma3:12b` | 16 GB / GPU   | Noticeably better derivations           |

## 5. Layout

```
config.py          subjects (timetable), books, model settings
rag.py             chunking, Ollama embeddings, ChromaDB, prompts
ingest.py          CLI indexer (seed notes + materials/)
app.py             FastAPI: /api/subjects /api/ask (streaming) /api/upload /api/health
static/index.html  self-contained UI (no CDN — works with WiFi off)
seed_notes/        per-subject topic notes indexed on day one
materials/<CODE>/  your PDFs and notes
storage/chroma/    persistent vector index
```

## 6. Troubleshooting

- **“ollama offline” badge** → run `ollama serve`, refresh.
- **“pull: …” badge** → the listed model isn't downloaded yet.
- **Empty/weak answers with RAG on** → that subject has few indexed chunks;
  add the reference book PDFs.
- **Slow first token** → model is loading into memory; subsequent questions
  are much faster. Keep Ollama running.
