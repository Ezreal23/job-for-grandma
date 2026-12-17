"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (at most 25 words) explaining a modern job so a
grandmother both understands it and laughs, to /output/entry.txt.
"""

import os

LINE = (
    "I'm an AI trainer, Grandma: I teach a lightning-fast parrot to "
    "answer questions, then scold it when it lies with total confidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
