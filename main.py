import os
import pathlib

LINE = "Living with AI: it writes my emails, plans my diet, and judges me in perfect grammar every time I order fries at midnight."


def main() -> None:
    output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
