"""The One-Sentence Dev Horror Story — entry 2.

Writes one horror story for developers (one sentence, 136 characters)
to entry.txt in the make.fun output directory.
"""

import os

STORY = (
    "I pushed our AWS root keys to a public repo late on Friday, and by Monday "
    "morning a stranger's crypto miners had already burned $40,000 of our money."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY + "\n")
    print(f"Wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
