"""Drowned in Hospitality: write the one-line entry to /output/entry.txt."""
# Drowned in Hospitality — audited pick, see README.
import os

LINE = "Your neighbour couldn't work the key, so he watered me through the letterbox and called it room service; I drowned in hospitality."
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
