"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself the chair is not a wardrobe, then at 7:44 I pick "
    "today's shirt from its left arm and call that getting dressed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
