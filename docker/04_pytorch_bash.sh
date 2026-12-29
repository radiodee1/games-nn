#!/bin/bash

X=$(docker container list | grep "dliebman/games-nn:1.0.0")

echo "$X"

FIVE="${X:0:5}"

echo "$FIVE"

docker exec -it "$FIVE" bash
