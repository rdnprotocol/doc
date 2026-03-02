import argparse
import json
from pathlib import Path
from typing import Dict, List

from extractor.detector import select_best_document
from extractor.parser import extract_document_fields
from extractor.utils import ensure_directory, get_pdf_files, iter_subfolders


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="OFFICIAL-DOC-EXTRACTOR",
        description="Detect and extract official Mongolian-style documents from folder trees.",
    )
    parser.add_argument(
        "--root",
        required=True,
        help="Root directory that contains subfolders with PDF files.",
    )
    parser.add_argument(
        "--output",
        default="output/output.json",
        help="Output JSON path (default: output/output.json)",
    )
    return parser.parse_args()


def build_entry(root: Path, folder: Path, pdf_path: Path) -> Dict[str, object]:
    fields = extract_document_fields(pdf_path)
    return {
        "folder": str(folder.relative_to(root)),
        "file": pdf_path.name,
        "organization": fields.get("organization_name", ""),
        "document_number": fields.get("document_number", ""),
        "date": fields.get("date", ""),
        "header": fields.get("header", []),
        "preview": fields.get("short_text_preview", ""),
    }


def run(root: Path, output_path: Path) -> List[Dict[str, object]]:
    results: List[Dict[str, object]] = []

    for folder in iter_subfolders(root):
        if not get_pdf_files(folder):
            continue

        print(f"Scanning folder: {folder}")
        print("Checking PDFs...")

        best = select_best_document(folder)
        if best is None:
            continue

        print(f"Official document found: {best.file_path.name}")
        results.append(build_entry(root, folder, best.file_path))

    ensure_directory(output_path.parent)
    output_path.write_text(
        json.dumps(results, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return results


def main() -> None:
    args = parse_args()
    root = Path(args.root).expanduser().resolve()
    output_path = Path(args.output).expanduser().resolve()

    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Root directory does not exist or is not a directory: {root}")

    run(root, output_path)
    print(f"Done. Output saved to: {output_path}")


if __name__ == "__main__":
    main()
