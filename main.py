import os
from pathlib import Path

LINE = (
    "At 9:58 it printed 120 karaoke pages for my wife, then read my "
    "paternity results and refused to break the news to either of us."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
