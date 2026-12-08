#!/bin/bash

REPO_NAME="vjepa2.1-pca"
IMG_SIZE=384

DIR="$HOME/workspace"

echo "$DIR/$REPO_NAME"

rm -f "$DIR/frame_0*.png"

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

if [[ -f ~/workspace/VJEPA2_FILES/demo/pic/train/output_00000.mp4 ]]; then
  echo "found"
  #uv run cli.py --vjepa-root ~/workspace/vjepa2 --input ~/workspace/VJEPA2_FILES/demo/pic/train/output_00000.mp4 --checkpoint ~/workspace/VJEPA2_FILES/demo/vjepa2_1_vitg_384.pt --model vit_giant --device auto --frames 1 --output-dir "$DIR" --img-size "$IMG_SIZE"

  uv run cli.py --vjepa-root ~/workspace/vjepa2 --input ~/workspace/VJEPA2_FILES/demo/pic/train/output_00000.mp4 --checkpoint ~/workspace/VJEPA2_FILES/demo/vjepa2_1_vitl_dist_vitG_384.pt --model vit_large --device auto --frames 1 --output-dir "$DIR" --img-size "$IMG_SIZE"
  cp "$DIR/frame_0"*.png "$DIR/games-nn/src/games/pic/figure_0.png"
  cp "$DIR/frame_0"*.png "$DIR/VJEPA2_FILES/demo/pic/figure_0.png"
fi
