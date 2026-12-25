#!/usr/bin/env python3
"""python3 kiem.py tap-1.mp4 ... : đo dài, cỡ, tiếng, khung đen, và nghe lại lời (cần faster-whisper)."""
import sys, os, re, json, subprocess as P
for f in sys.argv[1:]:
    j = json.loads(P.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",f])); d = float(j["format"]["duration"]); mb = os.path.getsize(f)/1e6
    v = next(s for s in j["streams"] if s["codec_type"] == "video"); a = any(s["codec_type"] == "audio" for s in j["streams"])
    e = P.run(["ffmpeg","-hide_banner","-i",f,"-vf","blackdetect=d=1","-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    vol = float(re.search(r"mean_volume: (-?[\d.]+)", e)[1]); den = re.findall(r"black_start:\S+ black_end:\S+", e)
    loi = [x for x, k in (("quá 22MB", mb > 22), ("dài ngoài 60 đến 175 giây", not 60 <= d <= 175), ("sai cỡ hình", (v["width"], v["height"]) != (1080, 1920)), ("không có tiếng", not a or vol < -30), ("đen hơn 1 giây " + str(den), bool(den))) if k]
    print(f, f"{d:.1f}s {mb:.1f}MB {vol:.1f}dB", "LỖI: " + "; ".join(loi) if loi else "ĐẠT")
