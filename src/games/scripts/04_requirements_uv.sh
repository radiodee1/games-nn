#!/usr/bin/env bash
set -euo pipefail

# Ensure default install location is checked even if not yet in PATH
export PATH="$HOME/.local/bin:$PATH"

if ! command -v uv &>/dev/null; then
  echo "Installing uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  # Load uv into the current shell session
  [ -f "$HOME/.local/bin/env" ] && source "$HOME/.local/bin/env"
fi

# Programmatic verification (exits non-zero if failed)
uv --version

cd ../../..

uv python install 3.10

uv sync
