#!/bin/bash
# Full delivery render + site update. Run detached:
#   nohup ./tools/render.sh > renders/render.log 2>&1 &
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p renders
./tools/hf.sh render -o renders/final.mp4 --quiet

ffprobe -v error -show_entries format=duration,size -of default=nw=1 renders/final.mp4
ffprobe -v error -show_entries stream=codec_type,codec_name -of csv=p=0 renders/final.mp4

# publish the file next to the player
mkdir -p site/renders
cp renders/final.mp4 site/renders/coding-agent.mp4

echo "render complete"
