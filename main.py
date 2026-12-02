"""Last Words at One Percent — writes the battery's last line to /output/entry.txt.

Stdlib only, deterministic: the same line every run.
"""

import os

LINE = "I stretched 1% into forty minutes of scrolling. The charger was in your bag the whole time."


def main() -> None:
    # Self-check the gate: 1-200 chars, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
