#!/usr/bin/env python3
"""Xếp tập phim vào hàng đợi YouTube. Chạy ở gốc repo, SAU khi mp4 đã commit và push.
python3 fbanh/_phim/xep.py bai.json
bai.json: {"ten":"Tên phim","ma":"ten-phim","mo_ta_phim":"...","the":["..."],"tap":[{"n":1,"file":"fbanh/2026-12/PHIM-ten-phim-01.mp4","tieu_de":"...","mo_ta":"...","gio":"2026-12-27T08:00:00+07:00"}]}
tieu_de chỉ là tên tập; máy tự ghép thành "Tên phim - Tập N: tên tập" (web và danh sách phát khớp theo mẫu này, đừng đổi)."""
import json, subprocess, sys, os
b = json.load(open(sys.argv[1])); F = "fbanh/_youtube/hang_doi.json"; q = json.load(open(F)); co = {x["ma"] for x in q}
c = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
for t in b["tap"]:
    ma = f"phim-{b['ma']}-{t['n']:02d}"; td = f"{b['ten']} - Tập {t['n']}: {t['tieu_de']}"
    assert len(td) <= 100, ("tiêu đề quá 100 ký tự", td); assert ma not in co, ("đã có trong hàng đợi", ma)
    subprocess.check_call(["git", "cat-file", "-e", f"{c}:{t['file']}"])
    q.append(dict(ma=ma, kenh="phim", file=f"https://raw.githubusercontent.com/trananhtqta-bot/trananhtqta-bot.github.io/{c}/{t['file']}", tieu_de=td, mo_ta=t["mo_ta"], tom=t["mo_ta"].split("\n")[0], the=b["the"], gio=t["gio"], che_do="public", muc="24", danh_sach={"ten": b["ten"], "mo_ta": b.get("mo_ta_phim", "")})); print(ma, t["gio"], td)
json.dump(q, open(F, "w"), ensure_ascii=False, indent=1)
