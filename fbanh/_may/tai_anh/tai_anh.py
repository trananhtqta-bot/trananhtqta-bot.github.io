# Tai anh tu do tu Wikimedia Commons theo chu de -> fbanh/kho/<chude>/ + danh_sach.json
import json, os, re, time, hashlib, urllib.parse, urllib.request
UA = "TranGiaPageBot/1.0 (https://thaibinh.shop; trananh.tqta@gmail.com)"
ROOT = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.normpath(os.path.join(ROOT, "..", "..", "kho"))
YC = json.load(open(os.path.join(ROOT, "yeu_cau.json"), encoding="utf-8"))
DS_PATH = os.path.join(KHO, "danh_sach.json")
ds = json.load(open(DS_PATH, encoding="utf-8")) if os.path.exists(DS_PATH) else []
seen = {d["nguon_url"] for d in ds}
OK_LIC = re.compile(r"^(CC BY(-SA)? [1-4]\.0|CC BY(-SA)?|CC0|Public domain|PD)", re.I)
BAD = re.compile(r"(lên đồng|len dong|hau dong|hầu đồng|portrait|selfie|bản đồ|bản vẽ|sơ đồ|carte|\bmap\b|panorama of)", re.I)
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for i in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r: return r.read()
        except Exception as e:
            print("  loi", e); time.sleep(5 * (i + 1))
    return None
def clean(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
them = 0
for chude, queries in YC["chu_de"].items():
    os.makedirs(os.path.join(KHO, chude), exist_ok=True)
    for q in queries:
        api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
               "&gsrnamespace=6&gsrlimit=%d&gsrsearch=%s&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=1280"
               % (YC.get("moi_tu_khoa", 12), urllib.parse.quote(q + " filetype:bitmap")))
        raw = get(api); time.sleep(1)
        if not raw: continue
        pages = json.loads(raw).get("query", {}).get("pages", {})
        print(chude, "|", q, "|", len(pages), "ket qua")
        for p in pages.values():
            ii = (p.get("imageinfo") or [{}])[0]; m = ii.get("extmetadata", {})
            lic = clean(m.get("LicenseShortName", {}).get("value"))
            src = ii.get("descriptionurl", "")
            if not ii.get("thumburl") or src in seen: continue
            if "chatgpt" in clean(m.get("Artist", {}).get("value")).lower(): continue
            if not OK_LIC.match(lic) or "NC" in lic or "ND" in lic: continue
            if ii.get("width", 0) < 900 or BAD.search(p["title"]): continue
            data = get(ii["thumburl"]); time.sleep(1)
            if not data or len(data) < 30000: continue
            name = hashlib.sha1(src.encode()).hexdigest()[:10] + ".jpg"
            open(os.path.join(KHO, chude, name), "wb").write(data)
            ds.append({"file": f"fbanh/kho/{chude}/{name}", "chude": chude, "tu_khoa": q,
                       "tieu_de": p["title"].replace("File:", ""),
                       "tac_gia": clean(m.get("Artist", {}).get("value"))[:80] or "không rõ",
                       "giay_phep": lic, "nguon_url": src, "da_dung": False})
            seen.add(src); them += 1
json.dump(ds, open(DS_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("THEM", them, "anh; tong", len(ds))
