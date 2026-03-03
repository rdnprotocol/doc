"""
Offline rule-based Cyrillic Mongolian → Traditional Mongolian Script (Unicode) converter.

Based on standard character mappings. This is a simplified rule-based approach;
AI-based converters (like xmon.mn) handle contextual nuances better, but this
works fully offline with no external dependencies.
"""

# Mongolian Unicode block: U+1800–U+18AF
# Free Variation Selectors: U+180B, U+180C, U+180D
# Mongolian Vowel Separator: U+180E

_MVS = "\u180E"  # Mongolian Vowel Separator

CYRILLIC_TO_MONGOL: dict[str, str] = {
    "а": "\u1820",        # ᠠ MONGOLIAN LETTER A
    "б": "\u182A",        # ᠪ MONGOLIAN LETTER BA
    "в": "\u1838",        # ᠸ MONGOLIAN LETTER WA
    "г": "\u182D",        # ᠭ MONGOLIAN LETTER GA
    "д": "\u1833",        # ᠳ MONGOLIAN LETTER DA
    "е": "\u1836\u1821",  # ᠶᠡ YA + E
    "ё": "\u1836\u1823",  # ᠶᠣ YA + O
    "ж": "\u1835",        # ᠵ MONGOLIAN LETTER JA
    "з": "\u1835",        # ᠵ MONGOLIAN LETTER JA
    "и": "\u1822",        # ᠢ MONGOLIAN LETTER I
    "й": "\u1822",        # ᠢ MONGOLIAN LETTER I
    "к": "\u183A",        # ᠺ MONGOLIAN LETTER KA
    "л": "\u182F",        # ᠯ MONGOLIAN LETTER LA
    "м": "\u182E",        # ᠮ MONGOLIAN LETTER MA
    "н": "\u1828",        # ᠨ MONGOLIAN LETTER NA
    "о": "\u1823",        # ᠣ MONGOLIAN LETTER O
    "ө": "\u1825",        # ᠥ MONGOLIAN LETTER OE
    "п": "\u182B",        # ᠫ MONGOLIAN LETTER PA
    "р": "\u1837",        # ᠷ MONGOLIAN LETTER RA
    "с": "\u1830",        # ᠰ MONGOLIAN LETTER SA
    "т": "\u1832",        # ᠲ MONGOLIAN LETTER TA
    "у": "\u1824",        # ᠤ MONGOLIAN LETTER U
    "ү": "\u1826",        # ᠦ MONGOLIAN LETTER UE
    "ф": "\u1839",        # ᠹ MONGOLIAN LETTER FA
    "х": "\u182C",        # ᠬ MONGOLIAN LETTER QA
    "ц": "\u1834",        # ᠴ MONGOLIAN LETTER CA
    "ч": "\u1834",        # ᠴ MONGOLIAN LETTER CA
    "ш": "\u1831",        # ᠱ MONGOLIAN LETTER SHA
    "щ": "\u1831",        # ᠱ MONGOLIAN LETTER SHA
    "ъ": "",              # hard sign — omitted
    "ы": "\u1822",        # ᠢ MONGOLIAN LETTER I
    "ь": "\u1822",        # ᠢ MONGOLIAN LETTER I
    "э": "\u1821",        # ᠡ MONGOLIAN LETTER E
    "ю": "\u1836\u1826",  # ᠶᠦ YA + UE
    "я": "\u1836\u1820",  # ᠶᠠ YA + A
}

# Uppercase uses the same mapping
for _k, _v in list(CYRILLIC_TO_MONGOL.items()):
    CYRILLIC_TO_MONGOL[_k.upper()] = _v


def cyrillic_to_mongol(text: str) -> str:
    """Convert Cyrillic Mongolian text to Traditional Mongolian Unicode characters."""
    result: list[str] = []
    for ch in text:
        mapped = CYRILLIC_TO_MONGOL.get(ch)
        if mapped is not None:
            result.append(mapped)
        elif ch == " ":
            result.append("\u202F")  # NNBSP as word separator in Mongolian
        elif ch == "-":
            result.append("\u2011")  # non-breaking hyphen
        else:
            result.append(ch)
    return "".join(result)
