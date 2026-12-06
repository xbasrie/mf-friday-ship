"""The Friday Ship Lie-Off entry.

Writes one line to entry.txt: the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os
from pathlib import Path

LINE = (
    "It's Friday 4:58 pm, so I'll merge this now \u2014 my rollback "
    "plan is just me, awake, all weekend."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # The file itself (not the directory) gets mode 0644. Never
    # chmod the output directory itself: that raises EPERM in the
    # grader sandbox and fails the run.
    os.chmod(target, 0o644)
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
