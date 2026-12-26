"""Write the entry line to /output/entry.txt.

One fixed line, under the 160-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = 'My resolution was to save money, so I bought a premium budgeting app, a planner, and celebratory snacks to launch my frugal era.'


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line is {len(LINE)} characters, over the cap")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

# Entry: an ironic broken resolution — spending on a budgeting app, a planner, and snacks to launch a frugal season.
