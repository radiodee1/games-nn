#!/bin/bash

cd ..

uv run python -m notebooks.vjepa2_demo_cpu --image_span 5000 --key 21vitg --foldername train2 --lora 0 --frames 8 --vjepa_root ~/workspace/vjepa2 --batch 2
