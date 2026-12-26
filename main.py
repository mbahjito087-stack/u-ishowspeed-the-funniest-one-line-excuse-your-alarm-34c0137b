#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, my bells were loaded at 7:00, but you drooled so peacefully "
    "I hit snooze on myself rather than evict a tenant who'd paid a year upfront."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
