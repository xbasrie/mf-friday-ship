"""Write one original line to /output/entry.txt for the make.fun bounty."""

import os
from pathlib import Path

LINE = "We only ship on Friday when the tests are green \u2014 so we repainted the dashboard and shipped anyway."


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line is empty")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
