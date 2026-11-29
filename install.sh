#!/bin/bash
set -e

DOTFILES_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "==> Configuring window shortcuts..."
bash "$DOTFILES_DIR/macos/window-shortcuts.sh"

echo "==> Installing Homebrew packages..."
brew update
brew bundle --file="$DOTFILES_DIR/Brewfile"

echo "==> Creating symlinks via mise dotfiles..."
mkdir -p ~/.config
ln -sfn "$DOTFILES_DIR/.config/mise" ~/.config/mise
mise -C "$HOME" dotfiles apply --force --yes

echo "==> Applying Claude Code settings..."
python3 "$DOTFILES_DIR/scripts/apply-claude-settings.py"

echo "Done! Restart your shell to apply changes."
