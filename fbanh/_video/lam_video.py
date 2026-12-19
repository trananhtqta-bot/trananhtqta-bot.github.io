# -*- coding: utf-8 -*-
"""Máy làm video dọc Bè Gỗ Trên Sông (1080x1920, 30fps, ~30 giây) — Du (Claude), 19/12/2026.
Dùng: python lam_video.py kich_ban.json <kiểu 0-9> out.mp4
kich_ban.json: {"mo": "câu mở", "chuyen": ["...", "..."], "bai_hoc": "...", "thuc_hanh": "...",
                "anh": [{"file": "fbanh/kho/bego/xx.jpg", "tac_gia": "...", "giay_phep": "CC BY 4.0"}, ...] (3 ảnh),
                "cta": 0..3 (mẫu lời kết), "seed": số}
Chạy từ thư mục gốc repo. Ảnh nền là ảnh thật (Wikimedia) trong fbanh/kho/bego, có ghi tác giả."""
import json, os, sys, math, random, subprocess, tempfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

THU = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(THU, "fonts")
W, H, FPS = 1080, 1920, 30
XANH, BE, NAU, MUC = (33, 77, 67), (243, 237, 225), (138, 90, 50), (41, 44, 41)
LOGO = os.path.join(THU, "..", "_may", "logo_bego.jpg")
sys.path.insert(0, THU)
from nhac import tao_nhac, ghi_wav  # noqa: E402

LOI_KET = [
    ("Cùng Bè Gỗ soi tâm mỗi ngày",
     "Bộ Thẻ Soi Tâm: 48 câu hỏi, hành trình 60 ngày. Mua thẻ là có góc riêng để cùng Bè Gỗ và mọi người tu tập soi tâm ở Góc Nhỏ."),
    ("Đừng soi tâm một mình",
     "Có Thẻ Soi Tâm, mỗi ngày một câu hỏi nhỏ. Vào Góc Nhỏ cùng Bè Gỗ và những người bạn đang cùng sửa mình."),
    ("Mỗi ngày một câu hỏi, mỗi ngày nhẹ lòng hơn",
     "48 lá Thẻ Soi Tâm đồng hành 60 ngày. Cùng Bè Gỗ và mọi người tu tập soi tâm ở Góc Nhỏ."),
    ("Bè nhỏ, nhiều người cùng chèo",
     "Mời bạn nhận bộ Thẻ Soi Tâm để cùng Bè Gỗ và mọi người soi tâm, sửa mình mỗi ngày ở Góc Nhỏ."),
]
NUT = "Nhắn tin page để nhận bộ thẻ"


# ------------------------------------------------------------------ chữ
def font(ten, co, var=None):
    f = ImageFont.truetype(os.path.join(FONT, ten), co)
    if var:
        try:
            f.set_variation_by_name(var)
        except Exception:
            pass
    return f


def lora(co, var="Medium"):
    return font("Lora-Variable.ttf", co, var)


def lora_nghieng(co, var="Italic"):
    return font("Lora-Italic-Variable.ttf", co, var)


def bvp(co, w="Regular"):
    return font(f"BeVietnamPro-{w}.ttf", co)


def ngat_dong(chu, f, rong):
    dong, cur = [], ""
    for tu in chu.split():
        thu = (cur + " " + tu).strip()
        if f.getlength(thu) <= rong or not cur:
            cur = thu
        else:
            dong.append(cur); cur = tu
    if cur:
        dong.append(cur)
    return dong


def lop_chu(chu, f, rong, mau, canh="giua", gian=1.35, bong=None):
    """Trả về ảnh RGBA chứa đoạn chữ đã ngắt dòng."""
    dong = ngat_dong(chu, f, rong)
    asc, desc = f.getmetrics()
    cao_dong = int((asc + desc) * gian)
    h = cao_dong * len(dong) + 20
    im = Image.new("RGBA", (rong + 40, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, s in enumerate(dong):
        w = f.getlength(s)
        x = 20 + ((rong - w) / 2 if canh == "giua" else 0)
        y = 10 + i * cao_dong
        if bong:
            d.text((x + 2, y + 3), s, font=f, fill=bong)
        d.text((x, y), s, font=f, fill=mau)
    if bong:
        # bóng mềm cho chữ trên ảnh
        a = np.array(im)
        return a
    return np.array(im)


def bong_mem(rgba, ban_kinh=10, dam=160):
    """Thêm quầng tối mềm phía sau chữ (đọc rõ trên ảnh)."""
    a = rgba[..., 3].astype(np.float32)
    k = ban_kinh * 2 + 1
    b = cv2.GaussianBlur(a, (k, k), ban_kinh) * (dam / 255.0)
    out = np.zeros_like(rgba)
    out[..., 3] = np.clip(b, 0, 255).astype(np.uint8)
    # gộp: quầng đen dưới, chữ trên
    al = rgba[..., 3:4].astype(np.float32) / 255
    rgb = rgba[..., :3].astype(np.float32) * al
    a2 = al + (out[..., 3:4].astype(np.float32) / 255) * (1 - al)
    res = np.zeros_like(rgba)
    res[..., :3] = np.clip(rgb / np.maximum(a2, 1e-4), 0, 255).astype(np.uint8)
    res[..., 3] = np.clip(a2[..., 0] * 255, 0, 255).astype(np.uint8)
    return res


# ------------------------------------------------------------------ nền giấy, ảnh
_GIAY = {}


def giay(mau=BE, hat=7, seed=3):
    k = (mau, hat, seed)
    if k in _GIAY:
        return _GIAY[k].copy()
    rng = np.random.default_rng(seed)
    nho = rng.normal(0, 1, (24, 14)).astype(np.float32)
    lon = cv2.resize(nho, (W, H), interpolation=cv2.INTER_CUBIC) * 2.2
    min_ = rng.normal(0, hat, (H, W)).astype(np.float32)
    min_ = cv2.GaussianBlur(min_, (3, 3), 0)
    base = np.array(mau[::-1], np.float32)[None, None, :]       # BGR
    img = np.clip(base + (lon + min_)[..., None], 0, 255).astype(np.uint8)
    _GIAY[k] = img
    return img.copy()


def doc_anh(p):
    im = cv2.imread(p, cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit("Không đọc được ảnh " + p)
    # màu trầm ấm nhẹ (bớt chói, hợp phong cách Mộc - Tĩnh)
    im = cv2.convertScaleAbs(im, alpha=0.92, beta=4)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    hsv[..., 1] = (hsv[..., 1].astype(np.float32) * 0.82).astype(np.uint8)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)


class KenBurns:
    """Ảnh trôi chậm (phóng to/lướt nhẹ) trong khung w x h."""

    def __init__(self, anh, w, h, seed):
        rng = random.Random(seed)
        self.w, self.h = w, h
        ih, iw = anh.shape[:2]
        s = max(w / iw, h / ih) * 1.14
        self.src = cv2.resize(anh, (int(iw * s) + 2, int(ih * s) + 2), interpolation=cv2.INTER_AREA)
        self.z0, self.z1 = (1.0, 1.08) if rng.random() < 0.6 else (1.08, 1.0)
        self.dx = rng.uniform(-0.5, 0.5)
        self.dy = rng.uniform(-0.4, 0.4)

    def khung(self, p):
        p = 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, p)))
        z = self.z0 + (self.z1 - self.z0) * p
        sh, sw = self.src.shape[:2]
        cx = sw / 2 + self.dx * (sw - self.w / z) * 0.35 * (p - 0.5)
        cy = sh / 2 + self.dy * (sh - self.h / z) * 0.35 * (p - 0.5)
        M = np.float32([[z, 0, self.w / 2 - z * cx], [0, z, self.h / 2 - z * cy]])
        return cv2.warpAffine(self.src, M, (self.w, self.h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def dan(nen, rgba, x, y, he_so=1.0):
    """Dán RGBA lên nền BGR tại (x, y) với độ hiện he_so (0..1)."""
    if he_so <= 0.003:
        return
    h, w = rgba.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(nen.shape[1], x + w), min(nen.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = sub[..., 3:4].astype(np.uint16) * int(he_so * 256) >> 8
    vung = nen[y0:y1, x0:x1].astype(np.uint16)
    rgb = sub[..., 2::-1].astype(np.uint16)
    nen[y0:y1, x0:x1] = ((rgb * a + vung * (255 - a)) // 255).astype(np.uint8)


def mat_na(w, h, kieu):
    m = np.zeros((h, w), np.uint8)
    if kieu == "tron":
        cv2.circle(m, (w // 2, h // 2), min(w, h) // 2 - 2, 255, -1, cv2.LINE_AA)
    elif kieu == "vom":                    # ô cửa sổ vòm
        r = w // 2
        cv2.rectangle(m, (0, r), (w, h), 255, -1)
        cv2.circle(m, (r, r), r - 1, 255, -1, cv2.LINE_AA)
    elif kieu == "bo":
        r = 36
        cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
        for cx, cy in ((r, r), (w - r, r), (r, h - r), (w - r, h - r)):
            cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    else:
        m[:] = 255
    return m


def logo_tron(d):
    im = cv2.imread(LOGO)
    if im is None:
        return None
    im = cv2.resize(im, (d, d), interpolation=cv2.INTER_AREA)
    m = mat_na(d, d, "tron")
    rgba = np.dstack([im[..., ::-1], m])
    return rgba


# ------------------------------------------------------------------ 10 kiểu giao diện
# vung: ô ảnh (x, y, w, h, mặt nạ) ; chu: vùng chữ (x, y, rộng) ; nen: 'giay'|'xanh'|'mo'|'toi' ; mau_chu
KIEU = [
    dict(ten="Giấy kraft", nen="giay", mau_nen=(234, 222, 200), vung=(0, 0, 1080, 1060, "vuong"),
         chu=(110, 1150, 860), mau_chu=MUC, cuoi_anh="xe_giay", hien="len"),
    dict(ten="Toàn ảnh trầm", nen="toi", vung=(0, 0, 1080, 1920, "vuong"), toi=0.46,
         chu=(100, 820, 880), mau_chu=(250, 246, 236), bong=True, hien="mo"),
    dict(ten="Khung tròn", nen="giay", mau_nen=BE, vung=(165, 230, 750, 750, "tron"), vien=(XANH, 6),
         chu=(110, 1090, 860), mau_chu=XANH, hien="len"),
    dict(ten="Thước phim", nen="toi", vung=(0, 0, 1080, 1920, "vuong"), toi=0.12, ke_phim=True, gradient=True,
         chu=(90, 1420, 900), mau_chu=(255, 250, 238), bong=True, hien="go", co_chu=50),
    dict(ten="Polaroid", nen="giay", mau_nen=(238, 230, 214), vung=(170, 200, 740, 760, "vuong"), polaroid=True,
         chu=(120, 1180, 840), mau_chu=MUC, hien="go", nghieng=True),
    dict(ten="Rừng xanh", nen="xanh", vung=(70, 300, 940, 620, "bo"),
         chu=(110, 1030, 860), mau_chu=BE, hien="len"),
    dict(ten="Màn sương", nen="mo", vung=(140, 250, 800, 800, "bo"),
         chu=(110, 1140, 860), mau_chu=(252, 248, 240), bong=True, hien="mo"),
    dict(ten="Ô cửa sổ", nen="giay", mau_nen=(226, 214, 192), vung=(190, 170, 700, 900, "vom"), vien=(NAU, 10),
         chu=(110, 1160, 860), mau_chu=MUC, hien="len"),
    dict(ten="Trang sổ", nen="so", mau_nen=(246, 241, 230), vung=(110, 140, 860, 560, "bo"),
         chu=(130, 820, 820), mau_chu=MUC, hien="go", nghieng=True),
    dict(ten="Bình minh", nen="toi", vung=(0, 0, 1080, 1920, "vuong"), toi=0.30, gradient=True,
         chu=(100, 1180, 880), mau_chu=(255, 251, 240), bong=True, hien="len"),
]


def nen_tinh(k, anh_mo=None):
    if k["nen"] in ("giay", "so"):
        img = giay(k.get("mau_nen", BE), 6, 5)
        if k["nen"] == "so":
            for y in range(820, 1840, 78):
                cv2.line(img, (90, y + 62), (990, y + 62), (200, 190, 175), 2, cv2.LINE_AA)
            cv2.line(img, (100, 0), (100, H), (150, 150, 205), 2, cv2.LINE_AA)
        return img
    if k["nen"] == "xanh":
        return giay(XANH, 5, 7)
    if k["nen"] == "mo" and anh_mo is not None:
        b = cv2.resize(anh_mo, (W // 6, H // 6), interpolation=cv2.INTER_AREA)
        b = cv2.GaussianBlur(b, (0, 0), 6)
        b = cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)
        return cv2.convertScaleAbs(b, alpha=0.62, beta=0)
    return np.zeros((H, W, 3), np.uint8)


# ------------------------------------------------------------------ cảnh
class Canh:
    def __init__(self, k, kb, nen, khoi, dai, credit, la_ket=False, phu=None):
        self.k, self.kb, self.nen, self.khoi, self.dai, self.credit = k, kb, nen, khoi, dai, credit
        self.la_ket = la_ket
        self.phu = phu

    def ve(self, t):
        k = self.k
        p = t / self.dai
        img = self.nen.copy()
        if self.kb is not None:
            x, y, w, h, mn = k["vung"]
            ph = self.kb.khung(p)
            if k["nen"] == "toi":
                ph = cv2.convertScaleAbs(ph, alpha=1 - k.get("toi", 0.3), beta=0)
                if k.get("gradient"):
                    ph = (ph.astype(np.float32) * _GRAD).astype(np.uint8)
            if mn == "vuong" and not k.get("polaroid"):
                img[y:y + h, x:x + w] = ph
            else:
                m = _MASK[mn, w, h]
                vung = img[y:y + h, x:x + w]
                a = m[..., None].astype(np.uint16)
                img[y:y + h, x:x + w] = ((ph.astype(np.uint16) * a + vung.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)
            if k.get("ke_phim"):
                img[:150] = 8; img[-150:] = 8
            if self.phu is not None:
                dan(img, self.phu[0], 0, self.phu[1], 1.0)
        # chữ: mỗi khối hiện dần theo thứ tự
        for (rgba, x, y, t0, kieu_hien) in self.khoi:
            if t < t0:
                continue
            q = min(1, (t - t0) / 0.9)
            q = 1 - (1 - q) ** 3
            if kieu_hien == "len":
                dan(img, rgba, x, y + int((1 - q) * 28), q)
            elif kieu_hien == "go":
                # hiện như đang viết: lộ dần từ trái sang phải theo từng dòng (dùng mặt nạ ngang)
                qq = min(1, (t - t0) / 1.6)
                cut = int(rgba.shape[1] * qq) if qq < 1 else rgba.shape[1]
                part = rgba.copy()
                if qq < 1:
                    hang = rgba.shape[0]
                    # lộ theo dòng: chiều cao một dòng ước lượng
                    part[..., 3] = (part[..., 3].astype(np.float32) * _quet(rgba.shape[1], hang, qq)).astype(np.uint8)
                dan(img, part, x, y, 1.0)
            else:
                dan(img, rgba, x, y, q)
        if self.credit is not None:
            dan(img, self.credit, (W - self.credit.shape[1]) // 2, H - self.credit.shape[0] - (165 if k.get("ke_phim") else 22), 0.85)
        return img


def _quet(w, h, q):
    x = np.linspace(0, 1, w)[None, :]
    return np.clip((q * 1.25 - x) / 0.25, 0, 1).repeat(h, 0)


_MASK = {}
_GRAD = None


def lam_video(kb_json, kieu, out_mp4):
    global _GRAD
    kb = json.load(open(kb_json, encoding="utf-8"))
    k = KIEU[kieu % len(KIEU)]
    seed = int(kb.get("seed", 7))
    rng = random.Random(seed)
    x, y, w, h, mn = k["vung"]
    _MASK[mn, w, h] = mat_na(w, h, mn)
    if k.get("gradient"):
        g = np.ones((h, w), np.float32)
        yy = np.linspace(0, 1, h)[:, None]
        g = (1.0 - 0.55 * np.clip((yy - 0.45) / 0.55, 0, 1)) * (0.92 + 0.08 * np.clip(1 - yy / 0.25, 0, 1))
        _GRAD = np.repeat(g, w, 1)[..., None]
    anh = [doc_anh(a["file"]) for a in kb["anh"]]
    mau = k["mau_chu"]
    cx, cy, cr = k["chu"]
    co = k.get("co_chu", 58)
    bong = k.get("bong")

    def khoi_chu(chu, f, y0, t0, canh="giua"):
        a = lop_chu(chu, f, cr, mau + (255,), canh)
        if bong:
            a = bong_mem(a, 14, 170)
        return [a, cx - 20, y0, t0, k["hien"]]

    def credit(a):
        if not a.get("giay_phep"):
            return None
        s = f"Ảnh: {a.get('tac_gia', '')} · {a.get('giay_phep', '')} · Wikimedia Commons"
        f = bvp(22, "Light")
        mc = (235, 230, 220, 255) if k["nen"] in ("toi", "xanh", "mo") else (110, 100, 90, 255)
        return lop_chu(s[:110], f, 1000, mc)

    canh = []
    # nền ảnh cho từng cảnh
    def nen_va_kb(i, dai):
        a = anh[i % len(anh)]
        nen = nen_tinh(k, a)
        if k.get("vien"):
            mau_v, day = k["vien"]
            if mn == "tron":
                cv2.circle(nen, (x + w // 2, y + h // 2), w // 2 + day, mau_v[::-1], day, cv2.LINE_AA)
            elif mn == "vom":
                r = w // 2
                cv2.ellipse(nen, (x + r, y + r), (r + day // 2, r + day // 2), 0, 180, 360, mau_v[::-1], day, cv2.LINE_AA)
                cv2.line(nen, (x - day // 2, y + r), (x - day // 2, y + h + day // 2), mau_v[::-1], day, cv2.LINE_AA)
                cv2.line(nen, (x + w + day // 2, y + r), (x + w + day // 2, y + h + day // 2), mau_v[::-1], day, cv2.LINE_AA)
                cv2.line(nen, (x - day, y + h + day // 2), (x + w + day, y + h + day // 2), mau_v[::-1], day, cv2.LINE_AA)
        if k.get("polaroid"):
            cv2.rectangle(nen, (x - 34, y - 34), (x + w + 34, y + h + 120), (250, 250, 247), -1, cv2.LINE_AA)
            cv2.rectangle(nen, (x - 34, y - 34), (x + w + 34, y + h + 120), (205, 200, 190), 2, cv2.LINE_AA)
            # băng dính
            cv2.rectangle(nen, (x + w // 2 - 90, y - 60), (x + w // 2 + 90, y - 10), (205, 220, 225), -1)
        phu = None
        if k.get("cuoi_anh") == "xe_giay":
            # mép giấy xé phủ lên đáy ảnh
            pts = [(0, H)]
            for xx in range(0, W + 30, 30):
                pts.append((xx, y + h - 34 + rng.randint(-16, 16)))
            pts += [(W, H)]
            m = np.zeros((H, W), np.uint8)
            cv2.fillPoly(m, [np.array(pts, np.int32)], 255, cv2.LINE_AA)
            y0 = y + h - 80
            phu = (np.dstack([nen[y0:, :, ::-1], m[y0:]]), y0)
        kbn = KenBurns(a, w, h, seed * 10 + i)
        return nen, kbn, phu

    t_chuyen = 0.7
    tl = lora(76 if co >= 56 else 64, "SemiBold")
    tb = (lora_nghieng(co, "Italic") if k.get("nghieng") else bvp(co, "Medium"))
    nhan = bvp(30, "SemiBold")

    def nhan_khoi(chu, y0):
        a = lop_chu(chu.upper(), nhan, cr, (NAU if k["nen"] in ("giay", "so") else (230, 205, 160)) + (255,))
        if bong:
            a = bong_mem(a, 10, 150)
        return [a, cx - 20, y0, 0.2, "mo"]

    # 1. câu mở
    dai = 4.6
    nen, kbn, phu = nen_va_kb(0, dai)
    kh = [nhan_khoi("Bè Gỗ Trên Sông", cy - 70), khoi_chu(kb["mo"], tl, cy, 0.35)]
    canh.append(Canh(k, kbn, nen, kh, dai, credit(kb["anh"][0]), phu=phu))
    # 2. chuyện
    for i, s in enumerate(kb["chuyen"][:3]):
        dai = 4.2 + min(2.2, len(s) / 55)
        nen, kbn, phu = nen_va_kb(0 if i == 0 else 1, dai)
        canh.append(Canh(k, kbn, nen, [khoi_chu(s, tb, cy, 0.3)], dai, credit(kb["anh"][0 if i == 0 else 1]), phu=phu))
    # 3. bài học
    dai = 5.2
    nen, kbn, phu = nen_va_kb(1, dai)
    canh.append(Canh(k, kbn, nen, [nhan_khoi("Soi tâm", cy - 70), khoi_chu(kb["bai_hoc"], tb, cy, 0.3)], dai,
                     credit(kb["anh"][1]), phu=phu))
    # 4. thực hành
    dai = 5.4
    nen, kbn, phu = nen_va_kb(2, dai)
    canh.append(Canh(k, kbn, nen, [nhan_khoi("Thực hành hôm nay", cy - 70), khoi_chu(kb["thuc_hanh"], tb, cy, 0.3)], dai,
                     credit(kb["anh"][2]), phu=phu))
    # 5. lời kết mời mua thẻ (nền giấy be, logo, đúng nhận diện)
    canh.append(canh_ket(kb, k, rng))

    # nhạc
    tong = sum(c.dai for c in canh) - t_chuyen * (len(canh) - 1)
    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, "nhac.wav")
    ghi_wav(wav, tao_nhac(tong + 0.2, seed))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out_mp4]
    xem = os.environ.get("XEM_THU")          # "3,8,17" -> chỉ lưu ảnh tĩnh để xem nhanh
    pr = None if xem else subprocess.Popen(cmd, stdin=subprocess.PIPE)
    so_khung = int(round(tong * FPS))
    can = None
    if xem:
        can = {int(float(v) * FPS) for v in xem.split(",")}
    # mốc bắt đầu từng cảnh
    moc, t = [], 0.0
    for c in canh:
        moc.append(t); t += c.dai - t_chuyen
    for f in range(so_khung):
        if can is not None and f not in can:
            continue
        tt = f / FPS
        i = max(j for j in range(len(canh)) if moc[j] <= tt + 1e-9)
        fr = canh[i].ve(tt - moc[i])
        if i + 1 < len(canh) and tt >= moc[i + 1] - 1e-9:
            pass
        # đang chuyển cảnh: cảnh trước còn hiện
        if i > 0 and tt - moc[i] < t_chuyen:
            truoc = canh[i - 1].ve(tt - moc[i - 1])
            q = (tt - moc[i]) / t_chuyen
            q = q * q * (3 - 2 * q)
            fr = cv2.addWeighted(fr, q, truoc, 1 - q, 0)
        if can is not None:
            cv2.imwrite(f"{out_mp4}_{f // FPS:02d}.jpg", cv2.resize(fr, (360, 640), interpolation=cv2.INTER_AREA))
            continue
        pr.stdin.write(fr.tobytes())
    if can is not None:
        return tong
    pr.stdin.close()
    pr.wait()
    if pr.returncode != 0:
        raise SystemExit("ffmpeg lỗi")
    return tong


def canh_ket(kb, k, rng):
    tieu, than = LOI_KET[int(kb.get("cta", rng.randrange(len(LOI_KET)))) % len(LOI_KET)]
    nen = giay(BE, 6, 11)
    # viền mảnh xanh rừng
    cv2.rectangle(nen, (48, 48), (W - 48, H - 48), XANH[::-1], 3, cv2.LINE_AA)
    lg = logo_tron(380)
    khoi = []
    if lg is not None:
        khoi.append([lg, (W - 380) // 2, 400, 0.1, "mo"])
    a = lop_chu(tieu, lora(62, "SemiBold"), 880, XANH + (255,))
    khoi.append([a, 90, 870, 0.5, "len"])
    y2 = 870 + a.shape[0] + 30
    b = lop_chu(than, bvp(44, "Regular"), 840, MUC + (255,), gian=1.45)
    khoi.append([b, 100, y2, 1.1, "len"])
    y3 = y2 + b.shape[0] + 60
    # nút "Nhắn tin page"
    fn = bvp(44, "SemiBold")
    tw = int(fn.getlength(NUT))
    nut = Image.new("RGBA", (tw + 120, 110), (0, 0, 0, 0))
    d = ImageDraw.Draw(nut)
    d.rounded_rectangle((0, 0, tw + 119, 109), 55, fill=XANH + (255,))
    d.text((60, 22), NUT, font=fn, fill=BE + (255,))
    khoi.append([np.array(nut), (W - tw - 120) // 2, y3, 1.8, "len"])
    s = lop_chu("SOI TÂM · SỬA MÌNH", bvp(34, "SemiBold"), 860, NAU + (255,))
    khoi.append([s, 90, H - 250, 2.2, "mo"])
    c = Canh(dict(k, nen="giay", vung=(0, 0, W, H, "vuong"), ke_phim=False), None, nen, khoi, 6.8, None, la_ket=True)
    return c


if __name__ == "__main__":
    kbj, kieu, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    g = lam_video(kbj, kieu, out)
    print(f"Xong {out} ({g:.1f}s, kiểu {kieu}: {KIEU[kieu % len(KIEU)]['ten']})")
