#!/usr/bin/env python3
"""Write the one-line proof to /output/entry.txt.

The proof is a single short line: a sneeze, the most involuntary,
unmistakably biological thing a person does. No machine sneezes.
"""

import os

LINE = "I sneezed twice"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
