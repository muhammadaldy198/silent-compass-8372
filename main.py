"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself Leo's breakfast is the hard part, then at 7:56 he asks "
    "why the moon is still out and I answer with toast in my mouth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
