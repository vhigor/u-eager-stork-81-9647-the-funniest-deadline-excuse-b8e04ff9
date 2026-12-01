from pathlib import Path

TEXT = "I had it done, but my dog chewed the charger and my laptop died at 99% uploaded."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
