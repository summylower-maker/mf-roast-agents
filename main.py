"""One-liner bounty entry: copy the entry line to the output file."""

import os
from pathlib import Path


def load_entry() -> str:
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    line = raw.strip()
    if not line:
        raise ValueError("entry.txt is empty")
    return line


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> None:
    line = load_entry()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
