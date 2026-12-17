#!/bin/bash

#source ~/workspace/miniconda3/etc/profile.d/conda.sh

#conda activate vjepa2-310

cd ..

uv run python -m notebooks.vjepa2_demo_cpu --key 21vitg --foldername train --vjepa_root ~/workspace/vjepa2 --batch -1
