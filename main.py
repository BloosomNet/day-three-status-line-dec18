from pathlib import Path

LINE = "Day three update: the five-minute task is now load-bearing, so I am afraid to touch it."

def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
