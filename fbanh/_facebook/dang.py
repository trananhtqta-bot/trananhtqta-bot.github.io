#!/usr/bin/env python3
"""Máy hẹn bài lên page Facebook, cổng chính thức Graph API. [Lumy 26/12/2026]
Đọc hang_doi.json, bài nào chưa có trong da_hen.json thì hẹn. Facebook giữ lịch và tự đăng đúng giờ.
Khoá: biến FB_PAGES (GitHub Secret), là nguyên kết quả của me/accounts. Không in khoá ra, không ghi khoá vào file.

Một mục: {"ma":"phim-x-05","page":"1592493080604476","video":"fbanh/2026-12/a.mp4","tieu_de":"...","mo_ta":"...","gio":"2026-12-27T08:00:00+07:00"}
  video hoặc anh: đường dẫn trong repo, hoặc link https. Không có cả hai thì là bài chữ.
  gio BẮT BUỘC, cách hiện tại từ 11 phút tới 29 ngày. Thiếu hoặc sai giờ thì KHÔNG đăng, báo lỗi.
  "huy": true thì gỡ bài đó khỏi lịch, chỉ khi chính máy này đã hẹn và bài chưa lên.
Kết quả: da_hen.json, trang_thai.json (loi phải rỗng), lich.json (bài đang hẹn từng page)."""
import os, sys, json, re, time, datetime as dt, urllib.request, urllib.parse, urllib.error
D = os.path.dirname(os.path.abspath(__file__)) + "/"; API = os.environ.get("FB_API", "https://graph.facebook.com/v25.0"); KHO = os.environ.get("KHO", "https://thaibinh.shop/")
CHI = {x for x in os.environ.get("FB_CHI", "").split(",") if x}
KHOA = {}
# Không bao giờ đụng: page của Dũng, 2 page Chuyên hoa của vợ anh
CAM = {"451392141396323", "417206038152710", "1694849154137203"}

def doc(f, mac): return json.load(open(D + f)) if os.path.exists(D + f) else mac
def ghi(f, o): json.dump(o, open(D + f, "w"), ensure_ascii=False, indent=1)
def che(s):
    for k in KHOA.values(): s = s.replace(k["t"], "***")
    return re.sub(r"EA[A-Za-z0-9]{20,}", "***", s)

def nap():
    s = os.environ.get("FB_PAGES", "").strip()
    if not s: return "chưa có khoá FB_PAGES trong GitHub Secrets"
    try: ds = json.loads(s); ds = ds.get("data", ds) if isinstance(ds, dict) else ds
    except ValueError:  # dán thiếu ngoặc: nhặt từng cụm
        ds = [dict(re.findall(r'"(access_token|name|id)"\s*:\s*"((?:[^"\\]|\\.)*)"', c)) for c in re.split(r"\}\s*,\s*\{(?=\s*\")", s)]
    for p in ds:
        if isinstance(p, dict) and p.get("id") and str(p["id"]) not in CAM and str(p.get("access_token", "")).startswith("EA"):
            KHOA[str(p["id"])] = {"t": p["access_token"], "ten": p.get("name", "")}
            if os.environ.get("GITHUB_ACTIONS"): print("::add-mask::" + p["access_token"])
    return None if KHOA else "FB_PAGES dán chưa đúng: không thấy page nào có access_token"

class Loi(Exception):
    def __init__(s, m, ma=0): super().__init__(che(m)); s.ma = ma
def goi(duong, d=None, khoa="", cach=None):
    d = {k: v for k, v in (d or {}).items() if v is not None}
    if cach == "POST": r = urllib.request.Request(f"{API}/{duong}", urllib.parse.urlencode(d).encode(), {"Authorization": "Bearer " + khoa})
    else: r = urllib.request.Request(f"{API}/{duong}?" + urllib.parse.urlencode(d), headers={"Authorization": "Bearer " + khoa}, method=cach or "GET")
    try: return json.loads(urllib.request.urlopen(r, timeout=300).read() or b"{}")
    except urllib.error.HTTPError as e:
        b = e.read().decode("utf-8", "replace")
        try: x = json.loads(b)["error"]
        except Exception: raise Loi(f"HTTP {e.code} {b[:200]}", e.code)
        raise Loi(f"Facebook báo lỗi {x.get('code')}/{x.get('error_subcode', '')}: {x.get('error_user_msg') or x.get('message')}", x.get("code", 0))

link = lambda f: f if f.startswith("http") else KHO + urllib.parse.quote(f)
luc = lambda v: dt.datetime.fromisoformat(v["gio"])

def lich(p):
    x = goi(f"{p}/scheduled_posts", {"fields": "id,message,scheduled_publish_time", "limit": 100}, KHOA[p]["t"])
    return [{"id": i["id"], "gio": int(i["scheduled_publish_time"]), "bai": (i.get("message") or "")[:70]} for i in x.get("data", [])]

def hen(v, dang_hen):
    if not v.get("gio"): raise Loi("thiếu giờ đăng, không đăng")
    t = luc(v)
    if t.tzinfo is None: raise Loi("giờ phải có múi giờ, vd +07:00")
    con = t.timestamp() - time.time()
    if con < 660: raise Loi("đã sát hoặc quá giờ đăng (cần trước ít nhất 11 phút), không đăng")
    if con > 29 * 86400: raise Loi("xa quá 29 ngày")
    p, g = v["page"], int(t.timestamp())
    if any(abs(x["gio"] - g) < 60 for x in dang_hen) and not v.get("cho_trung_gio"): raise Loi("khung giờ này trên page đã có bài hẹn, không hẹn trùng")
    c = {"published": "false", "scheduled_publish_time": g, "unpublished_content_type": "SCHEDULED"}
    f = v.get("video") or v.get("anh")
    if f:
        try: urllib.request.urlopen(urllib.request.Request(link(f), method="HEAD", headers={"User-Agent": "facebookexternalhit/1.1"}), timeout=60)
        except Exception as e: raise Loi(f"chưa tải được file {f}: {e}")
    if v.get("video"): r = goi(f"{p}/videos", {**c, "file_url": link(f), "title": v.get("tieu_de"), "description": v["mo_ta"]}, KHOA[p]["t"], "POST")
    elif v.get("anh"): r = goi(f"{p}/photos", {**c, "url": link(f), "caption": v["mo_ta"]}, KHOA[p]["t"], "POST")
    else: r = goi(f"{p}/feed", {**c, "message": v["mo_ta"], "link": v.get("link")}, KHOA[p]["t"], "POST")
    dang_hen.append({"id": r.get("post_id") or r["id"], "gio": g, "bai": v["mo_ta"][:70]})
    return {"id": r["id"], "post_id": r.get("post_id", ""), "page": p, "gio": v["gio"], "hen_luc": dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).isoformat(timespec="seconds")}

def main():
    tt = {"chay_luc": dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).isoformat(timespec="seconds"), "loi": {}, "page": {}}
    ds, xong = doc("hang_doi.json", []), doc("da_hen.json", {}); L = {}
    chua_khoa = nap()
    if chua_khoa: tt["loi"]["khoa"] = chua_khoa
    for p, k in KHOA.items():
        if CHI and p not in CHI: continue
        try:
            x = goi(p, {"fields": "name,followers_count"}, k["t"]); L[p] = lich(p)
            tt["page"][p] = {"ten": x.get("name"), "theo_doi": x.get("followers_count"), "dang_hen": len(L[p]), "khoa": "tốt"}
        except Exception as e:
            tt["page"][p] = {"ten": k["ten"], "khoa": "hỏng"}; tt["loi"]["page_" + p] = f"{k['ten']}: {e}" + (" (khoá hết hiệu lực, cần lấy lại FB_PAGES)" if getattr(e, "ma", 0) == 190 else "")
    ma = [v["ma"] for v in ds]
    for m in {m for m in ma if ma.count(m) > 1}: tt["loi"][m] = "mã bị trùng trong hàng đợi"
    if not chua_khoa:
        for v in sorted(ds, key=lambda v: v.get("gio") or ""):
            m = v["ma"]; p = str(v["page"]); v["page"] = p
            if m in tt["loi"]: continue
            if v.get("huy"):
                if m in xong and not xong[m].get("da_huy") and luc(v).timestamp() > time.time():
                    try: goi(xong[m]["id"], {}, KHOA[p]["t"], "DELETE"); xong[m]["da_huy"] = True; ghi("da_hen.json", xong)
                    except Exception as e: tt["loi"][m] = "chưa gỡ được: " + str(e)
                continue
            if m in xong: continue
            if p not in KHOA: tt["loi"][m] = f"khoá không có page {p}"; continue
            if p not in L: tt["loi"][m] = "page này đang lỗi khoá"; continue
            try: xong[m] = hen(v, L[p]); ghi("da_hen.json", xong); print("đã hẹn", m, v["gio"])
            except Exception as e: tt["loi"][m] = che(str(e)); print("LỖI", m, che(str(e)))
    ghi("da_hen.json", xong); ghi("trang_thai.json", tt)
    ghi("lich.json", {p: sorted(({**x, "gio": dt.datetime.fromtimestamp(x["gio"], dt.timezone(dt.timedelta(hours=7))).isoformat()} for x in l), key=lambda x: x["gio"]) for p, l in L.items()})
    print(json.dumps(tt, ensure_ascii=False)); sys.exit(1 if any(k != "khoa" for k in tt["loi"]) else 0)
if __name__ == "__main__": main()
