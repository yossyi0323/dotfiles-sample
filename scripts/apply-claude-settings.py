#!/usr/bin/env python3
"""Apply the versioned Claude Code user settings to a writable local file."""

import argparse
import json
import os
from pathlib import Path
import shlex
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def read_settings(path):
    settings = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(settings, dict):
        raise ValueError(f"JSONオブジェクトが必要です: {path}")
    return settings


def merge(current, managed):
    merged = current.copy()
    for key, value in managed.items():
        old = merged.get(key)
        merged[key] = merge(old, value) if isinstance(old, dict) and isinstance(value, dict) else value
    return merged


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="設定を変更せず差分の有無を確認する")
    args = parser.parse_args()
    path = Path.home() / ".claude/settings.json"
    try:
        managed = read_settings(ROOT / "claude/settings.json")
        hook = managed["hooks"]["UserPromptSubmit"][0]["hooks"][0]
        hook["command"] = hook["command"].replace(
            "@PROMPT_CHECKLIST_HOOK@", shlex.quote(str(ROOT / "claude/hooks/prompt-checklist.py"))
        )

        if path.is_symlink():
            raise ValueError(f"シンボリックリンクを検出しました: {path}")

        current = read_settings(path) if path.exists() else {}
        updated = merge(current, managed)
        if updated == current:
            print("Claude Code設定は適用済みです。")
            return 0
        if args.check:
            print("Claude Code設定に未適用の差分があります。")
            return 1

        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as output:
            temp_path = Path(output.name)
            try:
                json.dump(updated, output, indent=2, ensure_ascii=False)
                output.write("\n")
                output.close()
                os.replace(temp_path, path)
            finally:
                temp_path.unlink(missing_ok=True)
        print("Claude Code設定を適用しました。")
        return 0
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Claude Code設定を確認できません: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
