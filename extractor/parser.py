from pathlib import Path
from typing import Dict

from extractor.utils import (
    DATE_REGEX,
    DOC_NUMBER_REGEX,
    ORGANIZATION_KEYWORDS,
    first_non_empty_lines,
    safe_extract_text,
)


def _extract_organization(text: str) -> str:
    for line in first_non_empty_lines(text, limit=40):
        lowered = line.lower()
        if any(keyword in lowered for keyword in ORGANIZATION_KEYWORDS):
            return line
    return ""


def _extract_doc_number(text: str) -> str:
    match = DOC_NUMBER_REGEX.search(text)
    if not match:
        return ""
    return f"№ {match.group(1)}"


def _extract_date(text: str) -> str:
    match = DATE_REGEX.search(text)
    return match.group(0) if match else ""


def extract_document_fields(pdf_path: Path) -> Dict[str, object]:
    text = safe_extract_text(pdf_path)
    if not text:
        return {
            "organization_name": "",
            "document_number": "",
            "date": "",
            "header": [],
            "short_text_preview": "",
        }

    header = first_non_empty_lines(text, limit=8)
    preview = text[:1500]

    return {
        "organization_name": _extract_organization(text),
        "document_number": _extract_doc_number(text),
        "date": _extract_date(text),
        "header": header,
        "short_text_preview": preview,
    }
