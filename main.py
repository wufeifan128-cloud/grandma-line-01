"""Grandma one-liner entry.

Her voice in one text: food advice, a guilt trip about
calling, and pride at having learned emojis for this.
"""

import os

LINE = (
    "Hello dear, your soup needs salt and you need to call "
    "your grandmother. I learned emojis just for this. 🍲"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
