#!/bin/bash
set -euo pipefail

dotfiles_dir="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp "$dotfiles_dir/.Brewfile.XXXXXX")"
trap 'rm -f "$tmp"' EXIT

{
  printf '%s\n' '# DO NOT EDIT — Homebrewのインストール状態から scripts/dump-brewfile.sh で生成。'
  HOMEBREW_NO_AUTO_UPDATE=1 brew bundle dump --file=-
} > "$tmp"
chmod 644 "$tmp"
mv -f "$tmp" "$dotfiles_dir/Brewfile"
