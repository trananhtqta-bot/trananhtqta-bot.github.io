#!/bin/bash
# dung.sh <thu_muc> : dung hinh (2 luong) -> <thu_muc>/a.mp4, b.mp4. Khoang 5 phut, nen chay nen.
export ST=$1; N=$(python3 -c "import json;print(round((json.load(open('$1/t.json'))[-1]['b']+1.5)*30))"); M=$((N/2))
python3 shot.py run 0 $M $1/a.mp4 & python3 shot.py run $M $N $1/b.mp4 & wait; ls -la $1/a.mp4 $1/b.mp4 && echo "XONG $1 $N khung"
