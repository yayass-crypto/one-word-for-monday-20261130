#!/usr/bin/env python3
"""One Word for Monday — entry program.

Writes exactly one word — the new name for Monday — to
/output/entry.txt, and nothing else.
"""

import os

WORD = "Daybreak"
# Why this word, against the judge brief in order:
# 1. One word, no spaces — a name, not a description.
# 2. Reads as a name: a day-name like Monday itself, needing no explanation.
# 3. Easy to say and remember after hearing it once.
# 4. Brisk, not gloomy: light breaking after the weekend, the week dawning.
# 5. Slides into Monday's sentences: "See you on Daybreak",
#    "Daybreak morning", "next Daybreak".


def main() -> None:
    text = WORD
    # Gate (RULES.txt): UTF-8 text of 1 to 20 characters, not only whitespace.
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 20, "entry must be 1-20 characters"
    assert " " not in text.strip(), "entry must be exactly one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"entry: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
