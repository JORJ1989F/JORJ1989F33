#!/bin/bash
# run.sh [ids]: bake and pack
cd /root/w/gen; K=/root/w/JORJ1989F33/games/lodgepole-beta/mdl/kin; mkdir -p $K; IDS=${@:-$(seq 1 100)}; [ $# = 0 ] && python3 -c "import cast;cast.js()"
echo $IDS | tr ' ' '\n' | awk '{a[NR%4]=a[NR%4]" "$1}END{for(i in a)print a[i]}' | xargs -P4 -I{} sh -c 'python3 cast.py {} && node lod.mjs '$K' $(for i in {}; do printf "raw/%03d.raw " $i; done)' 
