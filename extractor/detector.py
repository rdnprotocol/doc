from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional

from extractor.utils import DATE_REGEX, ORGANIZATION_KEYWORDS, get_pdf_files, safe_extract_text

LETTERHEAD_MARKERS = [
    "хан-уул дүүргийн",
    "засаг даргын тамгын газар",
    "чингисийн өргөн чөлөө",
    "улаанбаатар хот, 17042",
    "7777 1965",
    "khanuul.mn",
]


@dataclass
class DetectionResult:
    file_path: Path
    score: int
    match_count: int
    signals: Dict[str, bool]


def _contains_any_org_keyword(text: str) -> bool:
    return any(keyword in text for keyword in ORGANIZATION_KEYWORDS)


def _letterhead_match_count(text: str) -> int:
    return sum(1 for marker in LETTERHEAD_MARKERS if marker in text)


def _evaluate_signals(text: str) -> Dict[str, bool]:
    lowered = text.lower()
    marker_matches = _letterhead_match_count(lowered)
    return {
        "alban_bichig": "албан бичиг" in lowered,
        "alban_toot": "албан тоот" in lowered,
        "tushaal": "тушаал" in lowered,
        "zakhiramj": "захирамж" in lowered,
        "number_sign": "№" in text,
        "date": bool(DATE_REGEX.search(text)),
        "organization_keyword": _contains_any_org_keyword(lowered),
        "letterhead": marker_matches >= 2,
    }


def _score(signals: Dict[str, bool]) -> int:
    score = 0
    if signals["alban_bichig"]:
        score += 2
    if signals["tushaal"]:
        score += 2
    if signals["number_sign"]:
        score += 1
    if signals["date"]:
        score += 1
    if signals["organization_keyword"]:
        score += 1
    return score


MAX_FILE_SIZE = 1 * 1024 * 1024  # 1 MB


def detect_official_document(pdf_path: Path) -> Optional[DetectionResult]:
    if pdf_path.stat().st_size > MAX_FILE_SIZE:
        return None

    text = safe_extract_text(pdf_path, max_pages=2)
    if not text:
        return None

    signals = _evaluate_signals(text)
    if not signals["letterhead"]:
        return None

    match_count = sum(1 for v in signals.values() if v)
    if match_count < 2:
        return None

    return DetectionResult(
        file_path=pdf_path,
        score=_score(signals),
        match_count=match_count,
        signals=signals,
    )


def select_best_document(folder_path: Path) -> Optional[DetectionResult]:
    pdfs = get_pdf_files(folder_path)
    if len(pdfs) < 2:
        return None

    # Skip the first PDF and start scanning from the second.
    for pdf in pdfs[1:]:
        result = detect_official_document(pdf)
        if result is not None:
            # As soon as one valid official document is found in this folder,
            # stop and move to the next folder.
            return result
    return None
