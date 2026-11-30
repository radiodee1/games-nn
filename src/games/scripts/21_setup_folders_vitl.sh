#!/usr/bin/bash

mkdir -p ~/workspace/VJEPA2_FILES/demo/json
mkdir -p ~/workspace/VJEPA2_FILES/demo/pic/train

cd ~/workspace/VJEPA2_FILES/demo

wget https://dl.fbaipublicfiles.com/vjepa2/vitl.pt ## <--
wget https://dl.fbaipublicfiles.com/vjepa2/evals/ssv2-vitl-16x2x3.pt

hf download DLiebman/pong-8frame-train --repo-type dataset --local-dir ~/workspace/VJEPA2_FILES/demo/pic/train

rm ~/workspace/VJEPA2_FILES/demo/pic/train/.cache -fr

mkdir -p ~/workspace/VJEPA2_FILES/demo/pic/test

#cd ~/workspace/VJEPA2_FILES/demo/pic/test

hf download DLiebman/pong-8frame-test --repo-type dataset --local-dir ~/workspace/VJEPA2_FILES/demo/pic/test

rm ~/workspace/VJEPA2_FILES/demo/pic/test/.cache -fr
