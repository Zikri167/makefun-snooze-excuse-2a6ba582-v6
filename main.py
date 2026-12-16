#!/usr/bin/env python3
"""Write a one-line excuse for hitting snooze."""

import os

EXCUSE = (
    "My dream ended on 'the killer is—' so snooze wasn't sleep, "
    "it was the next-episode button."
)


def main() -> None:
    text = EXCUSE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
