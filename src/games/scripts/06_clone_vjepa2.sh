#!/bin/bash

cd ~/workspace

if [ ! -d "vjepa2" ]; then
  git clone https://github.com/facebookresearch/vjepa2.git
fi

cp ~/workspace/games-nn/pyproject.toml ~/workspace/vjepa2/.

cp ~/workspace/games-nn/uv.lock ~/workspace/vjepa2/.

cd ~/workspace/vjepa2

uv python install 3.10

uv venv --system-site-packages

uv sync

uv add pyyaml

echo "clone vjepa2"
