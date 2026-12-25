#!/bin/bash
# ./doc.sh N : doc het loi tap N, moi luot 7 cau roi thoat de khoi tran bo nho
cd /home/claude/phim; mkdir -p w; n=$(python3 -c "import json;print(len(json.load(open('loi$1.json'))))")
for i in $(seq 12); do HF_HUB_DISABLE_XET=1 python3 docb.py $1 2>>w/loi_doc.txt; [ $(ls w/e$1/*.wav 2>/dev/null | wc -l) -ge $n ] && break; done
echo "TAP $1: $(ls w/e$1/*.wav | wc -l)/$n cau"
