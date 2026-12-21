sudo pacman -S python-pip python-huggingface-hub

uv python install 3.10

uv venv --system-site-packages

uv pip install -r pyproject.toml
