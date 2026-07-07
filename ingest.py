"""Index study materials into the local vector store.

Usage:
    python ingest.py            # index seed notes + everything under materials/
    python ingest.py CSPC32     # index only one subject's folder

Folder layout:
    materials/CSPC32/weiss_ch3.pdf
    materials/MAIR31/taha_lp_notes.md
    ...
Supported: .pdf .txt .md
"""

import sys
import os

from pypdf import PdfReader

import config
import rag


def read_file(path: str) -> str:
    if path.lower().endswith(".pdf"):
        reader = PdfReader(path)
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.read()


def ingest_subject(code: str) -> None:
    # 1) seed notes shipped with the project
    seed = os.path.join(config.SEED_DIR, f"{code}.md")
    if os.path.exists(seed):
        n = rag.index_document(code, f"seed_{code}.md", read_file(seed))
        print(f"  seed notes            -> {n} chunks")

    # 2) user-added materials
    folder = os.path.join(config.MATERIALS_DIR, code)
    if not os.path.isdir(folder):
        return
    for fn in sorted(os.listdir(folder)):
        if not fn.lower().endswith((".pdf", ".txt", ".md")):
            continue
        path = os.path.join(folder, fn)
        try:
            n = rag.index_document(code, path, read_file(path))
            print(f"  {fn:<22} -> {n} chunks")
        except Exception as e:  # noqa: BLE001
            print(f"  {fn}: FAILED ({e})")


def main() -> None:
    targets = sys.argv[1:] or list(config.SUBJECTS)
    for code in targets:
        if code not in config.SUBJECTS:
            print(f"Unknown subject code: {code}")
            continue
        print(f"[{code}] {config.SUBJECTS[code]['name']}")
        os.makedirs(os.path.join(config.MATERIALS_DIR, code), exist_ok=True)
        ingest_subject(code)
    print("Done.")


if __name__ == "__main__":
    main()
