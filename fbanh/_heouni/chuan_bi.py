"""Heo Uni: kiểm video Ka2 nộp, ghép phần, xếp giờ, ghi vào hàng đợi YouTube. [Karan, 29/12/2026]
python3 chuan_bi.py <thu_muc_da_tai> <thu_muc_ra> [so_toi_da=10]
Thư mục đã tải chứa <ma>.json và <ma>.mp4.p00, .p01... (đúng tên trên Drive)."""
import sys, os, re, json, glob, hashlib, subprocess, datetime as dt
GOC = os.path.dirname(os.path.abspath(__file__)); YT = os.path.join(GOC, "..", "_youtube")
VN = dt.timezone(dt.timedelta(hours=7))
# ngày trong mã chỉ để xếp thứ tự trước sau; giờ đăng là giờ Mỹ (miền Đông, mùa đông UTC-5)
GIO_MY = {"silly": 9, "choice": 15, "zodiac": 18, "life": 20, "odd": 22}
KHO = "https://raw.githubusercontent.com/trananhtqta-bot/trananhtqta-bot.github.io/heouni-tam/"
MA = re.compile(r"^heouni-(\d{8})-(silly|choice|zodiac|life|odd)(-v\d+)?$")

def gio(ngay, loai): return dt.datetime.strptime(ngay, "%Y%m%d").replace(hour=GIO_MY[loai], tzinfo=dt.timezone(dt.timedelta(hours=-5))).astimezone(VN)
def goc(ma): return re.sub(r"-v\d+$", "", ma)

def kiem(thu, ra, ma, j):
    phan = sorted(glob.glob(os.path.join(thu, ma + ".mp4.p[0-9][0-9]")))
    if len(phan) != int(j["so_phan"]): raise ValueError(f"thiếu phần: có {len(phan)}/{j['so_phan']}")
    b = b"".join(open(p, "rb").read() for p in phan)
    if hashlib.sha256(b).hexdigest() != j["sha256"].lower(): raise ValueError("sai mã sha256")
    if len(b) > 24_000_000: raise ValueError("file quá 24 MB")
    f = os.path.join(ra, ma + ".mp4"); open(f, "wb").write(b)
    try:
        p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f], capture_output=True, text=True, check=True).stdout)
        s = float(p["format"]["duration"]); v = [x for x in p["streams"] if x["codec_type"] == "video"]; a = [x for x in p["streams"] if x["codec_type"] == "audio"]
        if not v or not a: raise ValueError("thiếu hình hoặc tiếng")
        if v[0]["height"] <= v[0]["width"]: raise ValueError("không phải khổ dọc")
        if not 61 <= s <= 120: raise ValueError(f"dài {s:.1f} giây, phải từ 61 đến 120")
        t = j["tieu_de"]
        if not t.strip() or len(t) > 100 or re.search("[<>]", t): raise ValueError("tiêu đề sai")
        if re.search("[ăâđêôơưĂÂĐÊÔƠƯạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", t): raise ValueError("tiêu đề còn chữ Việt")
        if "-odd" in ma and len(j.get("nguon", [])) < 2: raise ValueError("chuyện lạ phải có ít nhất 2 nguồn")
    except Exception: os.remove(f); raise
    return round(s, 1)

def main():
    thu, ra = sys.argv[1:3]; toi_da = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    os.makedirs(ra, exist_ok=True); ph = os.path.join(YT, "hang_doi.json"); q = json.load(open(ph)); xong = json.load(open(os.path.join(YT, "da_dang.json")))
    co = {goc(v["ma"]) for v in q if v["ma"].startswith("heouni-")} | {goc(m) for m in xong if m.startswith("heouni-")}
    dung_gio = {v["gio"] for v in q if v["kenh"] == "possum_moi" and v.get("gio")}
    som = dt.datetime.now(VN) + dt.timedelta(minutes=40); them, loi = [], []
    nay_my = dt.datetime.now(dt.timezone(dt.timedelta(hours=-5))).strftime("%Y%m%d")
    cu = {}
    for f in glob.glob(os.path.join(thu, "heouni-*.json")):
        ma = os.path.basename(f)[:-5]
        if not MA.match(ma): loi.append((ma, "mã sai")); continue
        if goc(ma) not in cu or ma > cu[goc(ma)]: cu[goc(ma)] = ma  # lấy bản -v mới nhất
    thu_tu = sorted(cu.values(), key=lambda m: gio(*MA.match(m).groups()[:2]))
    for ma in thu_tu:
        if goc(ma) in co: continue
        if len(them) >= toi_da: break
        try:
            j = json.load(open(os.path.join(thu, ma + ".json"))); s = kiem(thu, ra, ma, j); ngay, loai = MA.match(ma).groups()[:2]; g = gio(nay_my, loai)  # xếp nối tiếp vào ô trống sớm nhất, không chờ ngày trong mã
            while g < som or g.isoformat() in dung_gio: g += dt.timedelta(days=1)  # giờ này đã qua hoặc đã có video thì sang ngày kế
            dung_gio.add(g.isoformat())
            q.append({"ma": goc(ma), "kenh": "possum_moi", "file": KHO + ma + ".mp4", "tieu_de": j["tieu_de"], "mo_ta": j["mo_ta"], "the": j.get("the", [])[:15], "muc": str(j.get("muc", "24")), "tieng": "en-US", "gio": g.isoformat(), "che_do": "public", "bia_giay": j.get("bia_giay", 1)})
            them.append((goc(ma), g.isoformat(), s, j["tieu_de"]))
        except Exception as e: loi.append((ma, str(e)))
    json.dump(q, open(ph, "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"them": them, "loi": loi, "con_cho_lan_sau": sum(goc(m) not in co and goc(m) not in {t[0] for t in them} for m in cu.values())}, ensure_ascii=False, indent=1))
if __name__ == "__main__": main()
