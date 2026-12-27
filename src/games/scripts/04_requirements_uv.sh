#!/usr/bin/env bash

mkdir -p ../../../../VJEPA2_FILES/demo/json

cp -f classes_pong.json ../../../../VJEPA2_FILES/demo/json/.

set -euo pipefail

# Ensure default install location is checked even if not yet in PATH
export PATH="$HOME/.local/bin:$PATH"

if ! command -v uv &>/dev/null; then
  echo "Installing uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  # Load uv into the current shell session
  [ -f "$HOME/.local/bin/env" ] && source "$HOME/.local/bin/env"
fi

uv --version

#cd ../../..

#uv python install 3.10

#uv venv --system-site-packages

#uv sync

echo "run ./26_requirements_hf.sh next"

#if ! command -v hf &>/dev/null; then
#  echo "Installing hf..."
#  curl -LsSf https://hf.co/cli/install.sh | bash
#  echo "source bash"
#fi

#hf --version
