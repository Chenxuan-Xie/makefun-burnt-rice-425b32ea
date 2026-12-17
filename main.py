"""Save the burnt rice: exactly three steps (<=280 chars) to /output/entry.txt."""
import os

ENTRY = """1. Off the heat: lid on, pot on a cold wet towel 2 minutes to stop the scorch spreading.
2. Spoon only the pale top rice into a warm bowl; never scrape near the dark bottom.
3. Fluff gently, cover 3 minutes, lemon slice on top to lift smoke without wetting grains."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.splitlines()) == 3
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


# Entry point: write the three steps exactly as judged.
if __name__ == "__main__":
    main()
