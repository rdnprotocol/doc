import argparse
import csv
import time
from pathlib import Path

import requests

API_URL = "https://api.xmon.mn/api/v1/ai/cyrillic-to-script"
HEADERS = {
    "Content-Type": "application/json",
    "Origin": "https://xmon.mn",
    "Referer": "https://xmon.mn/",
}
BATCH_SIZE = 10
DELAY_BETWEEN_REQUESTS = 0.3  # seconds between individual API calls
SAVE_EVERY = 100  # save progress every N words


def convert_one(word: str) -> str:
    payload = {
        "value": word,
        "use_traditional_numbers": True,
        "model_name": "cyrillic_to_script_v3",
    }
    resp = requests.post(API_URL, json=payload, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    return resp.json().get("value", "").strip()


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
    parser = argparse.ArgumentParser(description="Convert wordlist Cyrillic to Mongolian script via xmon.mn")
    parser.add_argument("--input", default="output/wordlist.csv", help="Input CSV (default: output/wordlist.csv)")
    parser.add_argument("--output", default="output/wordlist.csv", help="Output CSV (default: overwrite input)")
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

    already_done = sum(1 for r in rows if r.get("mongolian_script"))
    remaining = total - already_done
    print(f"Total: {total} | Already done: {already_done} | Remaining: {remaining}")

    if remaining == 0:
        print("Nothing to convert.")
        return

    converted_count = 0
    for i, row in enumerate(rows):
        if row.get("mongolian_script"):
            continue

        word = row["word"]
        progress = already_done + converted_count + 1
        print(f"[{progress}/{total}] {word}", end=" → ", flush=True)

        try:
            script = convert_one(word)
            row["mongolian_script"] = script
            print(script)
            converted_count += 1
        except requests.RequestException as e:
            print(f"ERROR: {e}")
            print("Saving progress and stopping.")
            break

        if converted_count % SAVE_EVERY == 0:
            save_csv(rows, output_path)
            print(f"  --- Progress saved ({progress}/{total}) ---")

        time.sleep(DELAY_BETWEEN_REQUESTS)

    save_csv(rows, output_path)
    print(f"\nDone. Converted: {already_done + converted_count}/{total}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
