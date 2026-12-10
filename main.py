import os
from pathlib import Path

LINE = (
    "It printed 200 pages of Dave's fantasy draft at 9:58, then saw my "
    "one-page resignation and suddenly remembered whose side it's on."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
