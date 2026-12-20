"""The Funniest One-Line Out-of-Office Auto-Reply.

The brief asks for one auto-reply line, at most 200 characters,
judged head-to-head on instant laugh and punchiness. Generic
"I have limited access to email" lines are crowded, so this entry
escalates in three beats: on leave, checking email never, then a
triage rule that separates a real emergency from office work --
fire department for the building, let the spreadsheet burn. The
absurdly calm arson advice for a spreadsheet is the punchline,
and every office worker has met that spreadsheet.

Writes entry.txt into MAKEFUN_OUTPUT_DIR (default "out").
Standard library only.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I'm on leave until Monday and checking email never. "
    "If the building's on fire, call the fire department. "
    "If it's a spreadsheet, let it burn."
)
LIMIT = 200
BEATS = ("checking email never", "fire department",
         "spreadsheet, let it burn")


def validate(text):
    if not text or text != text.strip():
        raise ValueError("one clean line, no padding")
    if any(ch in text for ch in ("\n", "\r", "\t")):
        raise ValueError("exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"over the {LIMIT}-character gate")
    if "  " in text:
        raise ValueError("double space")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"missing beat: {beat}")
    return text


def main():
    text = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"out of office, spreadsheet unsupervised ({len(text)} chars): "
          f"{target}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
