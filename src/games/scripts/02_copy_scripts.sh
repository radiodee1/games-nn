#!/bin/bash

shopt -s extglob

mkdir -p ~/workspace/VJEPA2_FILES/demo/pic ~/workspace/VJEPA2_FILES/demo/json

cp classes_pong.json ../../../../VJEPA2_FILES/demo/json/.

cp -r ../http ../../../../vjepa2/.

mkdir -p ~/workspace/VJEPA2_FILES/demo/pic/train ~/workspace/VJEPA2_FILES/demo/pic/train2 ~/workspace/VJEPA2_FILES/demo/pic/train3 ~/workspace/VJEPA2_FILES/demo/pic/train4

cd ~/workspace/vjepa2/pic

mkdir -p train train2 train3 train4

#cd ~/workspace/VJEPA2_FILES/demo/pic

#mkdir -p train train2 train3 train4
