#!/bin/bash

uv version

#curl -LsSf https://astral.sh/uv/install.sh | sh

uv python install 3.10

# sudo pacman -S python-pip python-huggingface-hub
# sudo apt-get update
# sudo apt-get install python3-pip

curl -LsSf https://hf.co/cli/install.sh | bash

echo 'must source .bashrc file!'
