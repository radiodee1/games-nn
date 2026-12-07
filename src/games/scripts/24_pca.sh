#!/bin/bash

REPO_NAME="vjepa2.1-pca"
IMG_SIZE=384

DIR="$HOME/workspace"

echo "$DIR/$REPO_NAME"

if [ ! -d "$DIR/$REPO_NAME" ]; then
  echo "Directory does not exist."
  cd $DIR
  git clone https://github.com/Tsunami-kun/vjepa2.1-pca.git
  cd $REPO_NAME
  uv python install 3.10
  uv add opencv-python timm einops decord
fi

if [ "$#" == "1" ]; then
  IMG_SIZE="$1"
fi

echo $IMG_SIZE

cd "$DIR/$REPO_NAME/src/vjepa2_1_pca"

uv run cli.py --vjepa-root ~/workspace/vjepa2 --input ~/workspace/games-nn/src/games/pic/train/output_00000.mp4 --checkpoint ~/workspace/VJEPA2_FILES/demo/vitl.pt --model vit_large --device auto --frames 1 --output-dir ~/workspace/ --img-size "$IMG_SIZE"
