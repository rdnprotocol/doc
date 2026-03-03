import requests

HEADERS = {
    "Content-Type": "application/json",
    "Origin": "https://xmon.mn",
    "Referer": "https://xmon.mn/",
}

word = "засаг"

for model in ["cyrillic_to_script_v3", "cyrillic_to_script_v2", "cyrillic_to_script"]:
    resp = requests.post(
        "https://api.xmon.mn/api/v1/ai/cyrillic-to-script",
        json={"value": word, "use_traditional_numbers": True, "model_name": model},
        headers=HEADERS,
        timeout=10,
    )
    data = resp.json()
    val = data.get("value", "")
    has_mongol = any(0x1820 <= ord(c) <= 0x18AF for c in val)
    print(f"model={model}  status={resp.status_code}  mongol_chars={has_mongol}")
    print(f"  raw chars: {[hex(ord(c)) for c in val]}")
    print()

# Also try without model_name
resp = requests.post(
    "https://api.xmon.mn/api/v1/ai/cyrillic-to-script",
    json={"value": word, "use_traditional_numbers": True},
    headers=HEADERS,
    timeout=10,
)
data = resp.json()
val = data.get("value", "")
has_mongol = any(0x1820 <= ord(c) <= 0x18AF for c in val)
print(f"model=NONE  status={resp.status_code}  mongol_chars={has_mongol}")
print(f"  raw chars: {[hex(ord(c)) for c in val]}")
print()

# Try the full response
print("Full response:", data)
