#!/bin/bash
set -eu
MODE=$1
N=$2
mkdir -p "$N" settings
FILAMENTS="profiles/black.json;profiles/white.json"
COL='#000000;#FFFFFF'
if [ "$MODE" = 'Fit' ]; then FILAMENTS="profiles/black.json"; COL='#000000'; fi
ulimit -c 0
./squashfs-root/AppRun --datadir "$PWD/settings" --debug 3 --load-assemble-list "$MODE.json" --load-settings 'profiles/machine.json;profiles/process.json' --load-filaments "$FILAMENTS" --curr-bed-type 'Textured PEI Plate' --filament-colour "$COL" --allow-multicolor-oneplate --orient 0 --arrange 0 --outputdir "$PWD/$N" --slice 0 --export-3mf "$MODE.3mf" >"$N/log" 2>&1
