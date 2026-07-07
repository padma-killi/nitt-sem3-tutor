"""Central configuration for the Sem-3 offline tutor."""

import os

# ---------------------------------------------------------------------------
# Ollama (local, offline after `ollama pull`)
# ---------------------------------------------------------------------------
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")

# Generation model. Alternatives:
#   gemma3:12b   - better quality, needs ~10 GB VRAM / 16 GB RAM
#   qwen2.5:3b   - lighter, good at math notation
#   llama3.2:3b  - lightest reasonable option
CHAT_MODEL = os.environ.get("TUTOR_CHAT_MODEL", "gemma3:4b")

# Embedding model (274 MB, CPU-friendly)
EMBED_MODEL = os.environ.get("TUTOR_EMBED_MODEL", "nomic-embed-text")

# ---------------------------------------------------------------------------
# RAG parameters
# ---------------------------------------------------------------------------
CHUNK_SIZE = 1100        # characters
CHUNK_OVERLAP = 180
TOP_K = 6                # retrieved chunks per question
CHROMA_DIR = os.path.join(os.path.dirname(__file__), "storage", "chroma")
MATERIALS_DIR = os.path.join(os.path.dirname(__file__), "materials")
SEED_DIR = os.path.join(os.path.dirname(__file__), "seed_notes")

# ---------------------------------------------------------------------------
# Subjects (from the July session timetable, B.Tech CSE Sem 3, Section A)
# ---------------------------------------------------------------------------
SUBJECTS = {
    "MAIR31": {
        "name": "Probability and Operations Research",
        "faculty": "Dr. I Jeyaraman",
        "credits": 4,
        "color": "#B07D2B",
        "books": [
            "H. A. Taha - Operations Research: An Introduction (10e)",
            "Hillier & Lieberman - Introduction to Operations Research",
            "Sheldon Ross - A First Course in Probability",
            "Gupta & Kapoor - Fundamentals of Mathematical Statistics",
        ],
    },
    "CSPC31": {
        "name": "Principles of Programming Languages",
        "faculty": "Dr. A. Santhana Vijayan",
        "credits": 4,
        "color": "#6D5AA8",
        "books": [
            "R. W. Sebesta - Concepts of Programming Languages (12e)",
            "Michael L. Scott - Programming Language Pragmatics",
            "Pratt & Zelkowitz - Programming Languages: Design and Implementation",
        ],
    },
    "CSPC32": {
        "name": "Data Structures",
        "faculty": "Dr. B. Nithya",
        "credits": 3,
        "color": "#2E7D5B",
        "books": [
            "Cormen, Leiserson, Rivest, Stein - Introduction to Algorithms (CLRS)",
            "M. A. Weiss - Data Structures and Algorithm Analysis in C++",
            "Horowitz, Sahni, Anderson-Freed - Fundamentals of Data Structures in C",
        ],
    },
    "CSPC33": {
        "name": "Digital Systems Design",
        "faculty": "Dr. R. Leela Velusamy",
        "credits": 3,
        "color": "#B14A4A",
        "books": [
            "M. Morris Mano & M. Ciletti - Digital Design (6e)",
            "C. H. Roth - Fundamentals of Logic Design",
            "J. F. Wakerly - Digital Design: Principles and Practices",
        ],
    },
    "CSPC34": {
        "name": "Computer Organization",
        "faculty": "Dr. S. Jaya Nirmala",
        "credits": 3,
        "color": "#2F6FA8",
        "books": [
            "Hamacher, Vranesic, Zaky - Computer Organization (5e)",
            "Patterson & Hennessy - Computer Organization and Design (RISC-V ed.)",
            "M. Morris Mano - Computer System Architecture",
        ],
    },
    "CSPE01": {
        "name": "Combinatorics and Graph Theory",
        "faculty": "Dr. Kamalika Bhattacharjee",
        "credits": 3,
        "color": "#2B7C85",
        "books": [
            "K. H. Rosen - Discrete Mathematics and Its Applications",
            "D. B. West - Introduction to Graph Theory",
            "R. A. Brualdi - Introductory Combinatorics",
            "Narsingh Deo - Graph Theory with Applications to Engineering & CS",
        ],
    },
    "CSLR31": {
        "name": "Data Structures Laboratory",
        "faculty": "Dr. B. Nithya",
        "credits": 2,
        "color": "#5B7161",
        "books": [
            "Weiss - Data Structures and Algorithm Analysis in C++ (code chapters)",
            "Kernighan & Ritchie - The C Programming Language (for C track)",
        ],
    },
    "CSLR32": {
        "name": "Digital Laboratory",
        "faculty": "Dr. S. Usha Kiruthika",
        "credits": 2,
        "color": "#77625B",
        "books": [
            "Morris Mano - Digital Design (experiments map to chapters 2-6)",
            "Floyd - Digital Fundamentals (lab-oriented explanations)",
        ],
    },
}
