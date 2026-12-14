import os
import pathlib

LINE = "My AI assistant knows my calendar, my emails and my secrets, and still pretends my 2pm meeting is a surprise."


def main() -> None:
    output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
