"""Lấy lời đăng các page từ máy đăng Facebook riêng, thay Windsor, viết bai.json cho gom.py. [Lumy 28/12/2026]
Chạy ở gốc repo, SAU khi đã làm mới lịch bằng hen.py --xem:  python3 fbanh/_youtube/lay_bai.py TU_NGAY DEN_NGAY bai.json
Đọc fbanh/_facebook/lich.json (đang hẹn) và da_len.json (đã lên 7 ngày). Bài đã lên hay lệch vài giây tới hơn một phút nên làm tròn về mốc 5 phút.
bai.json có sẵn thì giữ lại bảng tieu_de."""
import json, os, sys, datetime as dt
P = {"TVV": "1422997534235423", "NDV": "899162226820907", "TTT": "558854310879803", "ULV": "279454648582413"}
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_facebook/")
def main():
    a, b, f = sys.argv[1:4]; L, D = (json.load(open(F + x)) for x in ("lich.json", "da_len.json")); ra = {}
    for k, p in P.items():
        if p not in L: print("CẢNH BÁO: máy riêng không đọc được lịch page", k, p)
        o = {}
        for x in D.get(p, []) + L.get(p, []):
            t = dt.datetime.fromisoformat(x["gio"]); t = dt.datetime.fromtimestamp(round(t.timestamp() / 300) * 300, t.tzinfo)
            if a <= t.strftime("%Y-%m-%d") <= b and (x.get("bai") or "").strip():
                o[t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")] = x["bai"]
        ra[k] = [{"luc": u, "bai": o[u]} for u in sorted(o)]; print(k, len(ra[k]), "bài")
    if os.path.exists(f): ra["tieu_de"] = json.load(open(f)).get("tieu_de", {})
    json.dump(ra, open(f, "w"), ensure_ascii=False, indent=1)
main()
