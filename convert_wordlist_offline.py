import argparse
import csv
from pathlib import Path

from converter.cyrillic_to_mongol import cyrillic_to_mongol


def load_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save_csv(rows: list[dict], path: Path) -> None:
    fieldnames = ["word", "mongolian_script", "count"]
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Offline convert wordlist Cyrillic → Mongolian script")
    parser.add_argument("--input", default="output/wordlist.csv")
    parser.add_argument("--output", default="output/wordlist.csv")
    parser.add_argument("--reset", action="store_true", help="Clear existing conversions and start fresh")
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    output_path = Path(args.output).resolve()

    rows = load_csv(input_path)
    total = len(rows)

    if args.reset:
        for r in rows:
            r["mongolian_script"] = ""
        print("Cleared all previous conversions.")

    converted = 0
    skipped = 0
    for row in rows:
        if row.get("mongolian_script") and not args.reset:
            skipped += 1
            continue
        row["mongolian_script"] = cyrillic_to_mongol(row["word"])
        converted += 1

    save_csv(rows, output_path)
    print(f"Total: {total} | Converted: {converted} | Skipped (already done): {skipped}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
