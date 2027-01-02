#!/usr/bin/env python3
"""Lệnh dùng chung cho mọi phiên: hẹn bài lên page qua máy riêng rồi chờ kết quả. [Lumy 27/12/2026]
Chạy ở gốc repo, SAU khi mp4/ảnh đã push.
  python3 fbanh/_facebook/hen.py muc.json        thêm mục (một mục hoặc danh sách, mẫu ở đầu dang.py), push, chờ máy hẹn, in kết quả. Thoát 0 là đủ.
  python3 fbanh/_facebook/hen.py --xem PAGE [YYYY-MM-DD]   làm mới rồi in lịch đang hẹn của page (thêm ngày thì chỉ in ngày đó).
  python3 fbanh/_facebook/hen.py --huy MA        gỡ một bài do chính máy này hẹn, khi bài chưa lên.
Không cần khoá, không động tới khoá. Chỉ ghi thêm mục của mình, không sửa mục người khác."""
import json, subprocess as sp, sys, time, urllib.request, urllib.parse, datetime as dt
T = "fbanh/_facebook/"; F = T + "hang_doi.json"; LM = T + "lam_moi.txt"; VN = dt.timezone(dt.timedelta(hours=7))
def git(*a, loi=True):
    r = sp.run(["git", *a], capture_output=True, text=True)
    if loi and r.returncode: sys.exit("git " + " ".join(a) + ": " + r.stderr[-600:])
    return r
def xa(f):
    r = git("show", "origin/main:" + T + f, loi=False); return json.loads(r.stdout) if r.returncode == 0 else {}
def day(sua, file, loi_nhan):
    """Sửa một file rồi đẩy; bị từ chối thì lấy bản mới nhất và làm lại, không ép đẩy."""
    for i in range(6):
        git("pull", "-q", "--rebase", "--autostash"); sua(); git("add", file); git("commit", "-qm", loi_nhan, "--", file)
        if git("push", "-q", "origin", "HEAD:main", loi=False).returncode == 0: return
        git("reset", "-q", "--soft", "HEAD~1"); git("restore", "--staged", "--worktree", file); time.sleep(3 + 3 * i)
    sys.exit("không đẩy được lên repo sau 6 lần")
def cho(xong, phut=12):
    het = time.time() + phut * 60
    while time.time() < het:
        time.sleep(10); git("fetch", "-q", "origin", "main", loi=False)
        if xong(): return True
    return False
def bay_gio(): return dt.datetime.now(VN).isoformat(timespec="seconds")
def lam_moi():
    luc = bay_gio(); day(lambda: open(LM, "w").write(luc + "\n"), LM, "Facebook: lam moi lich")
    if not cho(lambda: xa("trang_thai.json").get("chay_luc", "") >= luc): sys.exit("máy chưa làm mới sau 12 phút, xem https://github.com/trananhtqta-bot/trananhtqta-bot.github.io/actions")
def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    if sys.argv[1] == "--xem":
        lam_moi(); L = xa("lich.json").get(sys.argv[2])
        if L is None: sys.exit("không đọc được lịch page này: " + json.dumps(xa("trang_thai.json").get("loi"), ensure_ascii=False))
        for x in L:
            if len(sys.argv) < 4 or x["gio"].startswith(sys.argv[3]): print(x["gio"], "|", x["bai"].replace("\n", " ")[:110])
        return
    if sys.argv[1] == "--huy":
        k = sys.argv[2]
        def bo():
            q = json.load(open(F)); assert any(x["ma"] == k for x in q), ("không có mã này trong hàng đợi", k)
            for x in q:
                if x["ma"] == k: x["huy"] = True
            json.dump(q, open(F, "w"), ensure_ascii=False, indent=1)
        luc = bay_gio(); day(bo, F, "Facebook: go " + k); cho(lambda: xa("da_hen.json").get(k, {}).get("da_huy") or (xa("trang_thai.json").get("chay_luc", "") >= luc and k in xa("trang_thai.json").get("loi", {})))
        ok = xa("da_hen.json").get(k, {}).get("da_huy"); print("ĐÃ GỠ" if ok else "CHƯA GỠ", k, "" if ok else xa("trang_thai.json").get("loi", {}).get(k, "")); git("pull", "-q", "--rebase", "--autostash"); sys.exit(0 if ok else 1)
    m = json.load(open(sys.argv[1])); m = m if isinstance(m, list) else [m]; luc = bay_gio()
    co = set(xa("da_hen.json"))
    for v in m:
        assert v.get("ma") and v.get("page") and (v.get("mo_ta") or "").strip(), ("thiếu ma, page hoặc mo_ta", v.get("ma"))
        g = dt.datetime.fromisoformat(v["gio"]); assert g.tzinfo, ("giờ phải có +07:00", v["ma"]); assert g.timestamp() - time.time() > 20 * 60, ("giờ đăng phải cách ít nhất 20 phút", v["ma"], v["gio"])
        assert v["ma"] not in co, ("mã này đã hẹn rồi", v["ma"])
        f = v.get("video") or v.get("anh")
        if f:
            u = f if f.startswith("http") else "https://thaibinh.shop/" + urllib.parse.quote(f)
            for i in range(40):
                try: r = urllib.request.urlopen(urllib.request.Request(u, method="HEAD", headers={"User-Agent": "Mozilla/5.0"}), timeout=40); break
                except Exception as e: loi = e; time.sleep(15)
            else: sys.exit(f"sau 10 phút vẫn chưa tải được {u}: {loi}")
            n = int(r.headers.get("Content-Length") or 0); assert n < (99e6 if f.startswith("https://raw.githubusercontent.com/") and "/fbanh/" not in f else 22e6), ("file quá 22MB (phim dài ở nhánh phim-dai: 99MB)", f, n)
    def them():
        q = json.load(open(F)); cu = {x["ma"] for x in q}; q += [v for v in m if v["ma"] not in cu]; json.dump(q, open(F, "w"), ensure_ascii=False, indent=1)
    day(them, F, "Facebook: hen " + ", ".join(v["ma"] for v in m)[:80])
    ma = [v["ma"] for v in m]
    cho(lambda: all(k in xa("da_hen.json") or (xa("trang_thai.json").get("chay_luc", "") >= luc and k in xa("trang_thai.json").get("loi", {})) for k in ma))
    d, t = xa("da_hen.json"), xa("trang_thai.json"); hong = 0
    for k in ma:
        if k in d: print("ĐÃ HẸN", k, d[k]["gio"], d[k].get("xu_ly", ""))
        else: hong = 1; print("CHƯA HẸN", k, t.get("loi", {}).get(k, "máy chưa trả lời, xem Actions trên GitHub"))
    git("pull", "-q", "--rebase", "--autostash"); sys.exit(hong)
if __name__ == "__main__": main()
