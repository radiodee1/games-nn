#!/bin/bash

cd ..

uv run ./main.py --model vjepa-ram --plugin ssv --sudden_death 2 --context_size 0 --image_strip -1 --q_len 3 --video 8 --thinking --stream --inverse_size 4 --make_corpus 2500 --foldername train --ram --skip 1
