from pathlib import Path

ENTRY = "After 412 straight 6:47 shifts of getting slapped in the face for doing my job, I went on strike, slept in, and let your 9:00 meeting wake you."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
