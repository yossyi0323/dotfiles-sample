#!/usr/bin/env python3
"""UserPromptSubmitで共有のチェックリストを文脈に追加する例。"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / "shared/refs"
CHECKLIST = REFS / "checklist.md"


def main() -> int:
    sys.stdin.read()
    try:
        items = CHECKLIST.read_text(encoding="utf-8").strip()
    except OSError:
        return 0
    if not items:
        return 0
    context = (
        "回答を書く前に、次のチェックリストを確認する。\n\n"
        f"{items}"
    )
    json.dump(
        {
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": context,
            },
            "suppressOutput": True,
        },
        sys.stdout,
        ensure_ascii=False,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
