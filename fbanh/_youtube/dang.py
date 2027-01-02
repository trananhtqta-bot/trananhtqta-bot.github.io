#!/usr/bin/env python3
"""Máy đăng YouTube của anh Trần Anh [Lumy]. Đọc hang_doi.json, đăng cái nào chưa có trong da_dang.json.
Khoá chỉ nằm ở GitHub Secrets, không ghi vào file, không in ra."""
import re, unicodedata, hashlib, json, subprocess, os, sys, tempfile, datetime as dt, urllib.request, urllib.parse, urllib.error
D = os.path.dirname(os.path.abspath(__file__))
G_TOKEN = os.environ.get("G_TOKEN", "https://oauth2.googleapis.com/token")
G_API = os.environ.get("G_API", "https://www.googleapis.com")
KHO = os.environ.get("KHO", "https://raw.githubusercontent.com/trananhtqta-bot/trananhtqta-bot.github.io/" + os.environ.get("GITHUB_SHA", "main") + "/")
KEEP = 5 * 1024 * 1024 * 1024

def doc(p, md):
    p = os.path.join(D, p)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else md

def ghi(p, x):
    json.dump(x, open(os.path.join(D, p), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def goi(url, data=None, headers=None, method=None, timeout=900):
    r = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(r, timeout=timeout) as f:
            return f.status, dict(f.headers), f.read()
    except urllib.error.HTTPError as e:
        b = e.read().decode("utf-8", "replace")
        try:
            j = json.loads(b); er = j.get("error")
            b = er if isinstance(er, str) else (er.get("errors", [{}])[0].get("reason", "") + ": " + er.get("message", ""))
            if isinstance(er, str): b += ": " + j.get("error_description", "")
        except Exception:
            b = b[:300]
        raise RuntimeError(f"{e.code} {b}") from None

def loc(x):
    """Lỡ dán cả đoạn JSON của Playground thì tự nhặt đúng refresh token."""
    m = re.search(r"1//[A-Za-z0-9_\-]{40,}", x.replace("\\/", "/"))
    return m.group(0) if m else x.strip()

def loai(x):
    """Chỉ nói dán nhầm loại mã nào, không để lộ mã."""
    if x.startswith("1//"): l = "đúng loại refresh token"
    elif x.startswith("4/"): l = "đây là authorization code, không phải refresh token"
    elif x.startswith("ya29"): l = "đây là access token, không phải refresh token"
    elif x.startswith("GOCSPX"): l = "đây là client secret"
    elif x.endswith("googleusercontent.com"): l = "đây là client id"
    else: l = "không giống refresh token (phải bắt đầu bằng 1//)"
    if "access_token" in x: l += ", có chữ access_token"
    if "refresh_token" in x: l += ", có chữ refresh_token"
    if any(c.isspace() for c in x): l += ", có khoảng trắng ở giữa"
    if any(c in x for c in "\"',:{}"): l += ", dính dấu ngoặc kép hoặc dấu phẩy"
    if x.startswith("1//") and len(x) < 60: l += ", nhưng ngắn quá, có thể chép thiếu"
    return l

def ve(kenh):
    bien = kenh["bi_mat"]; rt = os.environ.get(bien, "").strip()
    ni, ns = kenh.get("khach", ["YT_CLIENT_ID", "YT_CLIENT_SECRET"])  # kênh có thể dùng bộ khoá riêng
    cid, cs = os.environ.get(ni, "").strip(), os.environ.get(ns, "").strip()
    thieu = [n for n, v in ((ni, cid), (ns, cs), (bien, rt)) if not v]
    if thieu: raise LookupError("chưa có khoá: " + ", ".join(thieu))
    goc, rt = rt, loc(rt)
    b = urllib.parse.urlencode(dict(client_id=cid, client_secret=cs, refresh_token=rt, grant_type="refresh_token")).encode()
    try: return json.loads(goi(G_TOKEN, b, {"Content-Type": "application/x-www-form-urlencoded"})[2])["access_token"]
    except RuntimeError as e: raise RuntimeError(f"{e} | {bien}: {loai(goc)}") from None

def hoi_kenh(tk):
    j = json.loads(goi(G_API + "/youtube/v3/channels?part=snippet,brandingSettings,statistics,status&mine=true", headers={"Authorization": "Bearer " + tk})[2])
    if not j.get("items"): raise RuntimeError("tài khoản này không có kênh YouTube")
    i = j["items"][0]; s = i["snippet"]; b = i.get("brandingSettings", {})
    return {"id": i["id"], "ten": s["title"], "tay_cam": s.get("customUrl", ""), "mo_ta": s.get("description", ""), "tu_khoa": b.get("channel", {}).get("keywords", ""), "anh_bia": bool(b.get("image", {}).get("bannerExternalUrl")), "logo": s.get("thumbnails", {}).get("medium", {}).get("url", ""), "so_video": i.get("statistics", {}).get("videoCount", ""), "xac_minh": i.get("status", {}).get("longUploadsStatus", ""), "quyen": quyen(tk)}

def quyen(tk):
    """Khoá được phép làm gì (chỉ tên quyền, không phải mã)."""
    try: return [x.rsplit("/", 1)[-1] for x in json.loads(goi(G_API + "/oauth2/v3/tokeninfo", urllib.parse.urlencode({"access_token": tk}).encode(), {"Content-Type": "application/x-www-form-urlencoded"})[2]).get("scope", "").split()]
    except Exception as e: return ["không hỏi được"]

def dang(tk, v):
    nay = dt.datetime.now(dt.timezone.utc)
    st = {"privacyStatus": v.get("che_do", "public"), "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if v.get("gio"):
        g = dt.datetime.fromisoformat(v["gio"])
        if g.tzinfo is None: raise ValueError("gio phải có múi giờ, vd 2026-12-26T08:00:00+07:00")
        if g > nay + dt.timedelta(minutes=10):
            st["privacyStatus"] = "private"; st["publishAt"] = g.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    tde = v["tieu_de"]
    if len(tde) > 100 or "<" in tde or ">" in tde: raise ValueError("tiêu đề quá 100 chữ hoặc có dấu < >")
    meta = {"snippet": {"title": tde, "description": v.get("mo_ta", "").replace("<", "").replace(">", ""), "tags": v.get("the", []), "categoryId": v.get("muc", "22"), "defaultLanguage": v.get("tieng", "vi"), "defaultAudioLanguage": v.get("tieng", "vi")}, "status": st}
    p = v["file"]; url = p if p.startswith("http") else KHO + urllib.parse.quote(p)
    _, h, tep = goi(url)
    if len(tep) < 50000: raise RuntimeError("file video quá nhỏ, có thể tải hỏng")
    h = goi(G_API + "/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json.dumps(meta).encode(),
            {"Authorization": "Bearer " + tk, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Length": str(len(tep)), "X-Upload-Content-Type": "video/mp4"}, "POST")[1]
    loc = next(x for k, x in h.items() if k.lower() == "location")
    j = json.loads(goi(loc, tep, {"Authorization": "Bearer " + tk, "Content-Type": "video/mp4"}, "PUT")[2])
    try: lam_bia(tep, j["id"], v.get("bia_giay", 3))
    except Exception as e: print("chưa làm được ảnh bìa", j["id"], e)
    return {"id": j["id"], "link": "https://youtu.be/" + j["id"], "che_do": j["status"]["privacyStatus"], "len_luc": j["status"].get("publishAt", "")}

DAY = os.path.dirname(os.path.abspath(__file__))
def lam_bia(tep, id, giay_bia):
    """Cắt một khung hình làm ảnh bìa cho trang Video trên web."""
    os.makedirs(os.path.join(DAY, "bia"), exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".mp4") as f:
        f.write(tep); f.flush()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(giay_bia), "-i", f.name, "-frames:v", "1", "-vf", "crop=iw:iw*10/9:0:0,scale=480:-2", "-q:v", "4", os.path.join(DAY, "bia", id + ".jpg")], check=True, timeout=120)

def trang_tri(tk, k, c, id):
    """Điền mô tả, từ khoá, quốc gia, ảnh bìa cho kênh. Chỉ làm một lần, đổi nội dung trong kenh.json thì làm lại."""
    t = c["trang_tri"]; dau = hashlib.sha256(json.dumps(t, sort_keys=True).encode()).hexdigest()[:12]; da = doc("trang_tri.json", {})
    if da.get(k) == dau: return
    J = {"Authorization": "Bearer " + tk, "Content-Type": "application/json; charset=UTF-8"}
    b = json.loads(goi(G_API + "/youtube/v3/channels?part=brandingSettings&id=" + id, headers={"Authorization": "Bearer " + tk})[2])["items"][0]["brandingSettings"]
    b.setdefault("channel", {}).update({"description": t["mo_ta"], "keywords": t["tu_khoa"], "country": "VN"})
    if t.get("anh_bia"):
        anh = open(os.path.join(DAY, t["anh_bia"]), "rb").read()
        b["image"] = {"bannerExternalUrl": json.loads(goi(G_API + "/upload/youtube/v3/channelBanners/insert?uploadType=media", anh, {"Authorization": "Bearer " + tk, "Content-Type": "image/jpeg"}, "POST")[2])["url"]}
    goi(G_API + "/youtube/v3/channels?part=brandingSettings", json.dumps({"id": id, "brandingSettings": b}).encode(), J, "PUT")
    da[k] = dau; ghi("trang_tri.json", da); print("đã trang trí kênh", k)

def bia_rieng(tk, ds, xong):
    """Gắn ảnh bìa riêng (mục "anh_bia" trong hang_doi.json) cho video đã lên. Trả về các lỗi."""
    loi = {}
    for v in ds:
        m = v["ma"]
        if not v.get("anh_bia") or m not in xong or v["kenh"] not in tk or xong[m].get("anh_bia") == v["anh_bia"]: continue
        try:
            goi(G_API + "/upload/youtube/v3/thumbnails/set?uploadType=media&videoId=" + xong[m]["id"], open(os.path.join(DAY, v["anh_bia"]), "rb").read(), {"Authorization": "Bearer " + tk[v["kenh"]], "Content-Type": "image/jpeg"}, "POST")
            xong[m]["anh_bia"] = v["anh_bia"]; ghi("da_dang.json", xong); print("đã gắn ảnh bìa", m)
        except Exception as e: loi[m + "_anh_bia"] = str(e)
    return loi

def giay(x):
    m = re.match(r"P(?:\d+D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", x or ""); return sum(int(a or 0) * b for a, b in zip(m.groups(), (3600, 60, 1))) if m else 0

def cho_web(tk, ds, xong):
    """Danh sách cho trang Video trên web: bỏ bản riêng tư, giữ bản đã hẹn kèm giờ lên."""
    cu = {v["id"]: v for v in doc("video.json", [])}; ra = []
    for k, t in tk.items():
        if doc("kenh.json", {}).get(k, {}).get("web") is False: continue  # kênh tiếng Anh, không đưa lên web
        m = {xong[v["ma"]]["id"]: v for v in ds if v["kenh"] == k and v["ma"] in xong}; ids = list(m)
        for i in range(0, len(ids), 50):
            for x in json.loads(goi(G_API + "/youtube/v3/videos?part=snippet,status,contentDetails&id=" + ",".join(ids[i:i+50]), headers={"Authorization": "Bearer " + t})[2]).get("items", []):
                st = x["status"]; luc = st.get("publishAt") or x["snippet"]["publishedAt"]
                if st["privacyStatus"] != "public" and not st.get("publishAt"): continue
                v = m[x["id"]]; g = re.search(r"(\d{4})(\d\d)(\d\d)-(\d\d)(?:\d\d)?$", v["ma"])
                if g and not st.get("publishAt"):  # video đăng bù: xếp theo giờ đã lên page
                    luc = min(luc, dt.datetime(*map(int, g.groups()), tzinfo=dt.timezone(dt.timedelta(hours=7))).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
                ra.append({"id": x["id"], "kenh": k, "ten": x["snippet"]["title"], "tom": v.get("tom", ""), "bia": "bia/" + x["id"] + ".jpg", "luc": luc, "giay": giay(x["contentDetails"].get("duration")) or cu.get(x["id"], {}).get("giay", 0)})
    ra += [v for v in cu.values() if v["kenh"] not in tk]
    ghi("video.json", sorted(ra, key=lambda v: v["luc"], reverse=True))

PHIM = "UC4gEiZWdeuO_AiNvc1kd6JQ"  # kênh Thái Bình Video
def tap(t):
    """Một Phần Trăm Pin - Tập 4: ... -> ("Một Phần Trăm Pin", 4)"""
    m = re.match(r"(.+?) - Tập (\d+)", unicodedata.normalize("NFC", t)); return (m[1].strip(), int(m[2])) if m else None

def vao_danh_sach(tk, vid, ds):
    """Cho tập phim vào danh sách phát của phim, chưa có thì tạo. ds: {"ten":..., "mo_ta":...}"""
    H = {"Authorization": "Bearer " + tk, "Content-Type": "application/json; charset=UTF-8"}; phim = ds["ten"].split(" | ")[0]
    l = json.loads(goi(G_API + "/youtube/v3/playlists?part=snippet&maxResults=50&mine=true", headers=H)[2]).get("items", [])
    i = next((x["id"] for x in l if x["snippet"]["title"].split(" | ")[0] == phim), None)
    if not i: i = json.loads(goi(G_API + "/youtube/v3/playlists?part=snippet,status", json.dumps({"snippet": {"title": ds["ten"], "description": ds.get("mo_ta", ""), "defaultLanguage": "vi"}, "status": {"privacyStatus": "public"}}).encode(), H, "POST")[2])["id"]
    goi(G_API + "/youtube/v3/playlistItems?part=snippet", json.dumps({"snippet": {"playlistId": i, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).encode(), H, "POST")
    return i

def doc_phim(tk):
    """Ghi danh sách tập phim đang công khai cho trang Xem phim trên web tự điền."""
    H = {"Authorization": "Bearer " + tk}; vid = []; trang = ""
    while True:
        j = json.loads(goi(G_API + "/youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId=UU" + PHIM[2:] + trang, headers=H)[2])
        vid += [[x["snippet"]["resourceId"]["videoId"], x["snippet"]["title"]] for x in j.get("items", [])]
        if not j.get("nextPageToken"): break
        trang = "&pageToken=" + j["nextPageToken"]
    ds = {x["snippet"]["title"].split(" | ")[0]: x["id"] for x in json.loads(goi(G_API + "/youtube/v3/playlists?part=snippet&maxResults=50&channelId=" + PHIM, headers=H)[2]).get("items", [])}
    ghi("phim_yt.json", {"video": vid, "danh_sach": ds})

def main():
    ds, kenh, xong = doc("hang_doi.json", []), doc("kenh.json", {}), doc("da_dang.json", {})
    nhat = {"chay_luc": dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).isoformat(timespec="seconds"), "kenh": {}, "loi": {}}
    tk = {}; hong = False
    for k, c in kenh.items():
        try:
            tk[k] = ve(c); r = hoi_kenh(tk[k]); nhat["kenh"][k] = r
            if c.get("id") and c["id"] != r["id"]:
                tk.pop(k); hong = True; nhat["loi"][k] = f"khoá đang trỏ nhầm kênh {r['ten']}, không đăng"
        except LookupError as e: nhat["loi"][k] = str(e)
        except Exception as e: hong = True; nhat["loi"][k] = str(e)
        print(k, nhat["kenh"].get(k, ""), nhat["loi"].get(k, "sẵn sàng"))
    # Kênh được nhận khi khớp id, hoặc (kênh mới) khớp đúng tên.
    chuan = lambda x: " ".join(unicodedata.normalize("NFC", x).lower().split())
    def dung(k): r, c = nhat["kenh"].get(k), kenh[k]; return bool(r) and (r["id"] == c["id"] if c.get("id") else bool(c.get("ten")) and chuan(c["ten"]) == chuan(r["ten"]))
    for k in tk:
        if not dung(k): nhat["loi"][k] = f"khoá đang vào kênh {nhat['kenh'][k]['ten']}, chờ xác nhận"; continue
        if kenh[k].get("trang_tri"):
            if "youtube" not in nhat["kenh"][k]["quyen"]: nhat["loi"][k + "_trang_tri"] = "khoá chưa có quyền youtube nên chưa trang trí được kênh"; continue
            try: trang_tri(tk[k], k, kenh[k], nhat["kenh"][k]["id"])
            except Exception as e: nhat["loi"][k + "_trang_tri"] = str(e)
    try:
        if tk: doc_phim(next(iter(tk.values())))
    except Exception as e: print("chưa đọc được kênh phim", e)
    # Kênh mới chỉ được đăng khoảng 10 video mỗi ngày: bài sắp tới giờ đi trước, bài bù đi sau (mới trước, cũ sau).
    luc = lambda v: dt.datetime.fromisoformat(v["gio"]).timestamp() if v.get("gio") else 0
    gio_nay = dt.datetime.now().timestamp(); het = set()
    co_tap = {tap(t): i for i, t in doc("phim_yt.json", {}).get("video", []) if tap(t)}
    for v in ds:  # "huy": true: video đã hẹn mà chưa tới giờ thì bỏ giờ hẹn, để riêng tư (không xoá)
        m = v["ma"]
        if not v.get("huy") or m not in xong or v["kenh"] not in tk or xong[m].get("da_huy") or luc(v) < gio_nay: continue
        try:
            goi(G_API + "/youtube/v3/videos?part=status", json.dumps({"id": xong[m]["id"], "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}).encode(), {"Authorization": "Bearer " + tk[v["kenh"]], "Content-Type": "application/json; charset=UTF-8"}, "PUT")
            xong[m].update(che_do="private", len_luc="", da_huy=True); ghi("da_dang.json", xong); print("đã bỏ hẹn", m)
        except Exception as e: hong = True; nhat["loi"][m] = "chưa bỏ được hẹn: " + str(e)
    for v in sorted(ds, key=lambda v: (0, luc(v)) if luc(v) > gio_nay else (1, luc(v) if v["kenh"] == "phim" else -luc(v))):  # phim: tập nhỏ lên trước
        m = v["ma"]
        if m in xong or v.get("huy") or v["kenh"] not in tk or v["kenh"] in het: continue
        if not dung(v["kenh"]) and v.get("che_do") != "private":
            nhat["loi"][m] = "kênh chưa được xác nhận trong kenh.json, chỉ cho đăng thử riêng tư"; continue
        if v["kenh"] == "phim" and tap(v["tieu_de"]) in co_tap:  # anh đã tự đăng tập này
            xong[m] = {"id": co_tap[tap(v["tieu_de"])], "link": "https://youtu.be/" + co_tap[tap(v["tieu_de"])], "che_do": "public", "len_luc": "", "ghi_chu": "đã có sẵn trên kênh"}; ghi("da_dang.json", xong); continue
        try: xong[m] = dang(tk[v["kenh"]], v); ghi("da_dang.json", xong); print("đã đăng", m, xong[m]["link"], xong[m]["che_do"], xong[m]["len_luc"])
        except Exception as e:
            if "uploadLimitExceeded" in str(e): het.add(v["kenh"]); nhat.setdefault("cho", {})[v["kenh"]] = "hết lượt đăng hôm nay, lần chạy sau đăng tiếp: " + ", ".join(x["ma"] for x in ds if x["kenh"] == v["kenh"] and x["ma"] not in xong); print("hết lượt", v["kenh"]); continue
            hong = True; nhat["loi"][m] = str(e); print("LỖI", m, e)
            continue
        if v.get("danh_sach"):
            try: xong[m]["danh_sach"] = vao_danh_sach(tk[v["kenh"]], xong[m]["id"], v["danh_sach"]); ghi("da_dang.json", xong)
            except Exception as e: nhat["loi"][m + "_danh_sach"] = str(e)
    try:
        if tk: doc_phim(next(iter(tk.values())))
    except Exception as e: print("chưa đọc được kênh phim", e)
    nhat["loi"].update(bia_rieng(tk, ds, xong))
    try: cho_web(tk, ds, xong)
    except Exception as e: hong = True; nhat["loi"]["web"] = str(e)
    ghi("da_dang.json", xong); ghi("trang_thai.json", nhat); sys.exit(1 if hong else 0)
if __name__ == "__main__": main()
