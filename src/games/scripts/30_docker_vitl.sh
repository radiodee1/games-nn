#!/usr/bin/bash

apt-get update && apt-get install -y python3-pip wget curl git python3-venv libgl1 libglib2.0-0 ffmpeg jq && apt-get clean && rm -rf /var/lib/apt/lists/*

./06_clone_vjepa2.sh

cd ~/workspace/games-nn/src/games/scripts

cd ../../..

uv python install 3.10

uv venv --system-site-packages

uv sync

cd ~/workspace/games-nn/src/games/scripts

cp classes_pong.json ../../../../VJEPA2_FILES/demo/json/.

mkdir -p ~/workspace/VJEPA2_FILES/demo/json
mkdir -p ~/workspace/VJEPA2_FILES/demo/pic/train

cd ~/workspace/VJEPA2_FILES/demo

wget https://dl.fbaipublicfiles.com/vjepa2/vitl.pt ## <--
wget https://dl.fbaipublicfiles.com/vjepa2/evals/ssv2-vitl-16x2x3.pt

hf download DLiebman/pong-8frame-square2 --repo-type dataset --local-dir ~/workspace/VJEPA2_FILES/demo/pic/train

rm ~/workspace/VJEPA2_FILES/demo/pic/train/.cache -fr

mkdir -p ~/workspace/VJEPA2_FILES/demo/pic/test

#hf download DLiebman/pong-8frame-test --repo-type dataset --local-dir ~/workspace/VJEPA2_FILES/demo/pic/test

#rm ~/workspace/VJEPA2_FILES/demo/pic/test/.cache -fr
