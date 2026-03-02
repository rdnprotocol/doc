import re
from pathlib import Path
from typing import Iterable, List, Optional

import pdfplumber

DATE_REGEX = re.compile(r"\b\d{4}[.-]\d{2}[.-]\d{2}\b")
DOC_NUMBER_REGEX = re.compile(r"№\s*([A-Za-zА-Яа-яӨөҮүЁё0-9\-\/]+)")

ORGANIZATION_KEYWORDS = [
    "яам",
    "агентлаг",
    "газар",
    "хэлтэс",
    "төв",
    "сургууль",
    "компани",
    "хороо",
]


def normalize_whitespace(text: str) -> str:
    return re.sub(r"[ \t]+", " ", text).strip()


def safe_extract_text(pdf_path: Path, max_pages: Optional[int] = None) -> str:
    parts: List[str] = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            pages = pdf.pages if max_pages is None else pdf.pages[:max_pages]
            for page in pages:
                try:
                    txt = page.extract_text() or ""
                except Exception:
                    txt = ""
                if txt:
                    parts.append(txt)
    except Exception:
        return ""
    return "\n".join(parts).strip()


def get_pdf_files(folder: Path) -> List[Path]:
    return sorted(
        [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".pdf"],
        key=lambda p: p.name.lower(),
    )


def iter_subfolders(root: Path) -> Iterable[Path]:
    for path in sorted(root.rglob("*")):
        if path.is_dir() and path != root:
            yield path


def ensure_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def first_non_empty_lines(text: str, limit: int) -> List[str]:
    lines = [normalize_whitespace(line) for line in text.splitlines()]
    lines = [line for line in lines if line]
    return lines[:limit]
