import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path


NOISE = re.compile(
    r"^["
    r"\d\s\.\,\;\:\-\—\–\(\)\[\]\{\}\<\>\"\'\«\»\"\"\'\'\!\?\@\#\$\%\^\&\*\_\+\=\/\\\|"
    r"№"
    r"]+$"
)

SPLIT_RE = re.compile(r"[\s\n\r\t,;:()\[\]{}<>\"'«»\u201c\u201d\u2018\u2019!?@#$%^&*_+=\/\\|]+")


def clean_word(word: str) -> str:
    word = word.strip(".-–—")
    return word


def extract_words_from_entry(entry: dict) -> list[str]:
    parts = []
    parts.append(entry.get("organization", ""))
    parts.append(entry.get("preview", ""))
    for h in entry.get("header", []):
        parts.append(h)
    return SPLIT_RE.split(" ".join(parts))


def build_wordlist(json_dir: Path) -> Counter:
    counter: Counter = Counter()
    json_files = sorted(json_dir.glob("*.json"))
    if not json_files:
        raise SystemExit(f"No JSON files found in {json_dir}")

    for jf in json_files:
        print(f"Reading: {jf.name}")
        data = json.loads(jf.read_text(encoding="utf-8"))
        for entry in data:
            raw_words = extract_words_from_entry(entry)
            for w in raw_words:
                w = clean_word(w).lower()
                if not w or NOISE.match(w):
                    continue
                counter[w] += 1

    return counter


def write_csv(counter: Counter, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    sorted_words = counter.most_common()

    with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["word", "count"])
        for word, count in sorted_words:
            writer.writerow([word, count])

    print(f"Total unique words: {len(sorted_words)}")
    print(f"CSV saved to: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build word list CSV from extracted JSON files.")
    parser.add_argument(
        "--input",
        default="output",
        help="Directory containing JSON files (default: output)",
    )
    parser.add_argument(
        "--output",
        default="output/wordlist.csv",
        help="Output CSV path (default: output/wordlist.csv)",
    )
    args = parser.parse_args()

    json_dir = Path(args.input).resolve()
    output_path = Path(args.output).resolve()
    counter = build_wordlist(json_dir)
    write_csv(counter, output_path)


if __name__ == "__main__":
    main()
