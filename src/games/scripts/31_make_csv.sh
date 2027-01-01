#!/bin/bash

export CPFILE="make_csv.sh"
export OUTFILE="video.csv"

if [ ! -f "video_image_label.json" ]; then

  cp -f ./31_make_csv.sh "$HOME/workspace/VJEPA2_FILES/demo/pic/train/$CPFILE"
  cp -f ./31_make_csv.sh "$HOME/workspace/VJEPA2_FILES/demo/pic/train2/$CPFILE"
  cp -f ./31_make_csv.sh "$HOME/workspace/VJEPA2_FILES/demo/pic/train3/$CPFILE"

else

  echo "train folder"

  touch $OUTFILE
  rm $OUTFILE

  while IFS=$'\t' read -r key value; do
    #echo "$PWD/$key $value"
    echo "$PWD/$key $value" >>$OUTFILE
  done < <(jq -r 'to_entries[] | [.key, .value] | @tsv' video_image_label.json)

  echo "validation file"

  head -n 20 $OUTFILE >validation.csv

fi
