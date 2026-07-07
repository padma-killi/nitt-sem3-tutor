"""Download openly licensed study materials and index them for offline use.

Run ONCE with internet, then everything is local:
    python fetch_open_materials.py            # all subjects
    python fetch_open_materials.py CSPC32     # one subject

Only openly licensed books are fetched (CC BY / CC BY-SA / GNU FDL /
CC BY-NC-SA). Prescribed textbooks are copyrighted - add your own legally
obtained PDFs to materials/<CODE>/ and run `python ingest.py`.

Inside Docker:
    docker compose exec tutor python fetch_open_materials.py
"""

import os
import sys

import httpx

import config
import ingest
import rag

# subject -> list of (filename, url, license note)
OPEN_MATERIALS = {
    "CSPC32": [
        ("open_data_structures_cpp.pdf",
         "https://opendatastructures.org/ods-cpp.pdf",
         "Pat Morin, Open Data Structures (C++ ed.), CC BY 2.5"),
    ],
    "CSLR31": [
        ("open_data_structures_cpp.pdf",
         "https://opendatastructures.org/ods-cpp.pdf",
         "Pat Morin, Open Data Structures (C++ ed.), CC BY 2.5 - code chapters"),
    ],
    "CSPE01": [
        ("levin_discrete_math_open_intro.pdf",
         "https://discrete.openmathbooks.org/pdfs/dmoi3-tablet.pdf",
         "Oscar Levin, Discrete Mathematics: An Open Introduction 3e, CC BY-SA 4.0 "
         "(counting, generating functions, graph theory chapters)"),
    ],
    "MAIR31": [
        ("grinstead_snell_probability.pdf",
         "https://math.dartmouth.edu/~prob/prob/prob.pdf",
         "Grinstead & Snell, Introduction to Probability, GNU FDL"),
        ("jon_lee_linear_optimization.pdf",
         "https://raw.githubusercontent.com/jon77lee/JLee_LinearOptimizationBook/"
         "master/JLee.3.01.pdf",
         "Jon Lee, A First Course in Linear Optimization, CC BY-SA (LP/simplex/duality)"),
    ],
    "CSPC31": [
        ("plai_krishnamurthi.pdf",
         "https://www.plai.org/3/5/plai-v325.pdf",
         "Shriram Krishnamurthi, Programming Languages: Application and "
         "Interpretation, CC BY-NC-SA"),
    ],
    # CSPC33 / CSPC34 / CSLR32: no well-known openly *downloadable* textbook.
    # Best free sources (manual): NPTEL "Digital Circuits" and "Computer
    # Organization" course transcripts/notes (nptel.ac.in - free login),
    # plus your class notes. Drop them into materials/<CODE>/ and run ingest.
}


def fetch(url: str, dest: str) -> bool:
    try:
        with httpx.stream("GET", url, follow_redirects=True, timeout=180) as r:
            r.raise_for_status()
            with open(dest, "wb") as f:
                for chunk in r.iter_bytes():
                    f.write(chunk)
        return os.path.getsize(dest) > 10_000
    except Exception as e:  # noqa: BLE001
        print(f"    download failed: {e}")
        if os.path.exists(dest):
            os.remove(dest)
        return False


def main() -> None:
    targets = sys.argv[1:] or list(OPEN_MATERIALS)
    for code in targets:
        items = OPEN_MATERIALS.get(code)
        if not items:
            print(f"[{code}] no open downloads configured - see script header.")
            continue
        print(f"[{code}] {config.SUBJECTS[code]['name']}")
        folder = os.path.join(config.MATERIALS_DIR, code)
        os.makedirs(folder, exist_ok=True)
        for fname, url, note in items:
            dest = os.path.join(folder, fname)
            if os.path.exists(dest):
                print(f"  {fname}: already present")
            else:
                print(f"  {fname}: downloading ({note})")
                if not fetch(url, dest):
                    continue
            try:
                n = rag.index_document(code, dest, ingest.read_file(dest))
                print(f"    indexed -> {n} chunks")
            except Exception as e:  # noqa: BLE001
                print(f"    indexing failed ({e}) - is Ollama running with "
                      f"{config.EMBED_MODEL}?")
    print("Done. Licenses noted above; books remain under their own terms.")


if __name__ == "__main__":
    main()
