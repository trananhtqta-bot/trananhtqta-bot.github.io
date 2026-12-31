"""Gom video các page khác vào hàng đợi YouTube. [Lumy 25/12/2026]
Dùng: python3 fbanh/_youtube/gom.py TU_NGAY DEN_NGAY bai.json [--ghi]
bai.json: {"NDV":[{"luc":"2026-12-26T01:00:00Z","bai":"..."}], "TVV":[...], "TTT":[...], "ULV":[...]} tạo bằng lay_bai.py (đọc máy đăng Facebook riêng).
VTV và PTV tự đọc lich.json, lich_tiktok.json. Video đã gỡ khỏi repo vẫn lấy được qua lịch sử git (cần clone đủ lịch sử, dùng --filter=blob:none).
Không có --ghi thì chỉ in ra để xem và sửa tiêu đề. Bảng "tieu_de" trong bai.json ({"ma":"tiêu đề"}) thắng tiêu đề tự rút."""
import json, os, re, subprocess, sys, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(os.path.dirname(D)); VN = dt.timezone(dt.timedelta(hours=7))
RAW = "https://raw.githubusercontent.com/trananhtqta-bot/trananhtqta-bot.github.io/"
KENH = {"TVV": "tu_vi", "NDV": "tu_vi", "PTV": "tu_vi", "VTV": "tong_hop", "TTT": "tong_hop", "ULV": "tong_hop"}
THE = {"TVV": ["tử vi", "12 con giáp", "con giáp may mắn", "tử vi trần gia"], "NDV": ["nhà đất", "mua nhà", "kinh nghiệm mua đất", "nhà đất thái bình"], "PTV": ["phong thủy", "phong thủy nhà ở", "phong thủy trần gia"],
       "VTV": ["vô tri", "giải đua vô tri", "giết thời gian", "video giải trí"], "TTT": ["giả tưởng", "nếu bạn là", "chuyện kỳ lạ"], "ULV": ["chuyện lạ", "tâm linh", "phong tục dân tộc", "chuyện kể đêm"]}
WEB = {"tu_vi": "Xem lá số tử vi miễn phí: https://thaibinh.shop/laso/", "tong_hop": "Xem thêm video, chơi game: https://thaibinh.shop/gocnho/"}
def gio(k, s):
    if k == "PTV": return "0900"
    m = re.fullmatch(r"(\d{4})|(\d\d)h|r(\d\d)", s)
    if m: return m[1] or (m[2] or m[3]) + "00"
    return {"s": "0800", "s2": "0800", "t": "2000"}.get(s)
def rut(bai):
    x = re.sub(r"\s+", " ", re.sub(r"[^\w\s.,;:!?…%/()\"“”'’–-]", "", bai.split("#")[0].split("\n")[0])).strip(); c = re.split(r"(?<=[.!?…])\s", x); t = c[0]
    for y in c[1:]:
        if len(t) + len(y) < 70: t += " " + y
    t = t if len(t) <= 95 else t[:92].rsplit(" ", 1)[0] + "…"
    return t[:-1] if t.endswith(".") and not t.endswith("..") else t
def main():
    a, b, f = sys.argv[1:4]; B = json.load(open(f)); T = B.pop("tieu_de", {}); bai = {}
    for k, l in B.items():
        for x in l: bai[k, dt.datetime.fromisoformat(x["luc"].replace("Z", "+00:00")).astimezone(VN).strftime("%Y%m%d%H%M")] = x["bai"]
    for x in json.load(open(G + "/fbanh/_votri/lich.json")): bai["VTV", x["ngay"].replace("-", "") + x["gio"]] = x["bai"]
    for x in json.load(open(G + "/fbanh/_phongthuy/lich_tiktok.json")): bai["PTV", x["dueAt"][:10].replace("-", "") + "0900"] = x["text"]
    q = json.load(open(D + "/hang_doi.json")); co = {x["ma"] for x in q}; moi = []; thieu = []; sha = None; thay = set()
    for d in subprocess.run(["git", "-C", G, "log", "--no-renames", "--diff-filter=AM", "--name-only", "--format=@%H", "--", "fbanh/20*/*.mp4"], capture_output=True, text=True, check=True).stdout.splitlines():
        if d.startswith("@"): sha = d[1:]; continue
        m = re.fullmatch(r"fbanh/\d{4}-\d\d/([A-Z]{3})-(\d{8})-([^-.]+)(?:-[^/]*)?\.mp4", d)
        if not m or m[1] not in KENH: continue
        k, n = m[1], m[2]; h = gio(k, m[3])
        if not h or not a.replace("-", "") <= n <= b.replace("-", ""): continue
        ma = f"{k.lower()}-{n}-{h[:2]}" + (h[2:] if h[2:] != "00" else "")
        if ma in co or ma in thay: continue
        thay.add(ma); t = bai.get((k, n + h))
        if not t: thieu.append(ma); continue
        than = t.split("#")[0].strip(); tag = " ".join(re.findall(r"#\w+", t)[:4])
        moi.append({"ma": ma, "kenh": KENH[k], "file": RAW + sha + "/" + d, "tieu_de": T.get(ma) or rut(t), "mo_ta": than + "\n\n" + WEB[KENH[k]] + "\nHình ảnh, giọng đọc có dùng AI hỗ trợ.\n\n" + tag + " #Shorts", "tom": " ".join(than.split("\n\n")[0].split()), "the": THE[k], "gio": f"{n[:4]}-{n[4:6]}-{n[6:]}T{h[:2]}:{h[2:]}:00+07:00", "che_do": "public"})
    moi.sort(key=lambda x: x["gio"])
    for x in moi: print(x["gio"][:16], x["ma"], "|", x["tieu_de"])
    if thieu: print("THIẾU BÀI VIẾT (chưa thấy bài trùng giờ, chưa thêm):", ", ".join(sorted(thieu)))
    if "--ghi" in sys.argv: json.dump(q + moi, open(D + "/hang_doi.json", "w"), ensure_ascii=False, indent=1); print("đã thêm", len(moi))
main()
