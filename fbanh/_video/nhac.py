# -*- coding: utf-8 -*-
"""Nhạc nền êm dịu cho video Bè Gỗ (tự tổng hợp, không bản quyền).
Chỉ dùng tiếng đệm (pad) mềm + vài nốt "piano nỉ" thưa, có vang nhẹ.
KHÔNG chuông, KHÔNG cồng chiêng, không tiếng kim loại; âm lượng nhỏ, mở/kết từ từ.
Dùng: python nhac.py out.wav 32 [seed]"""
import sys, wave, numpy as np

SR = 44100


def _lowpass(x, cut):
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.empty_like(x)
    acc = 0.0
    b = 1 - a
    # lọc 1 cực (chạy theo khối cho nhanh vừa đủ)
    for i in range(len(x)):
        acc = b * x[i] + a * acc
        y[i] = acc
    return y


def _lowpass_fast(x, cut):
    # lọc thông thấp bằng FFT (mềm, không vang ngân)
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / np.sqrt(1 + (f / cut) ** 4)
    return np.fft.irfft(X, n)


def _vang(x, seed, giay=2.6, tron=0.28):
    rng = np.random.default_rng(seed + 99)
    n = int(giay * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t * 3.2)
    ir = _lowpass_fast(ir, 3500)
    ir[0] = 0
    ir /= np.sqrt((ir ** 2).sum())
    m = len(x) + n
    nfft = 1 << (m - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[:len(x)]
    return (1 - tron) * x + tron * y * 0.9


def _hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def tao_nhac(giay, seed=1):
    rng = np.random.default_rng(seed)
    n = int(giay * SR)
    t = np.arange(n) / SR
    goc = int(rng.choice([48, 50, 53, 55, 57]))        # C, D, F, G, A (thấp, ấm)
    # vòng hợp âm nhẹ (bậc trong giọng trưởng): I - vi - IV - V(sus) / I - IV - vi - V
    vong = rng.choice([[(0, 4, 7, 11), (9, 12, 16, 19), (5, 9, 12, 16), (7, 11, 14, 17)],
                       [(0, 4, 7, 14), (5, 9, 12, 16), (9, 12, 16, 19), (7, 12, 14, 19)],
                       [(0, 7, 11, 16), (5, 12, 16, 21), (2, 9, 12, 17), (7, 14, 17, 23)]])
    dai = float(rng.choice([4.0, 4.8, 5.4]))           # mỗi hợp âm vài giây, chậm rãi
    pad = np.zeros(n)
    k = 0
    bat = 0.0
    while bat < giay:
        hop = vong[k % len(vong)]
        s0 = int(bat * SR)
        s1 = min(n, int((bat + dai + 1.8) * SR))
        tt = np.arange(s1 - s0) / SR
        env = np.minimum(1, tt / 1.6) * np.minimum(1, np.maximum(0, (dai + 1.8 - tt) / 1.8))
        for j, iv in enumerate(hop):
            f = _hz(goc + iv + (12 if j >= 2 else 0) - (12 if j == 0 else 0) + 12)
            for det in (-0.12, 0.12):                  # hơi lệch tần để ấm, không chói
                ff = f * 2 ** (det / 12)
                ph = rng.uniform(0, 6.28)
                pad[s0:s1] += env * (np.sin(2 * np.pi * ff * tt + ph) + 0.18 * np.sin(4 * np.pi * ff * tt + ph)) * 0.06
        bat += dai
        k += 1
    pad = _lowpass_fast(pad, 1400)
    # vài nốt "piano nỉ" thưa, ngũ cung, mềm
    ngu = [0, 2, 4, 7, 9]
    mel = np.zeros(n)
    tg = float(rng.uniform(1.5, 2.6))
    while tg < giay - 2.5:
        bac = int(rng.choice(ngu)) + 12 * int(rng.choice([1, 2], p=[0.55, 0.45]))
        f = _hz(goc + 12 + bac)
        s0 = int(tg * SR)
        L = min(n - s0, int(3.0 * SR))
        tt = np.arange(L) / SR
        env = (1 - np.exp(-tt / 0.012)) * np.exp(-tt / 0.95)
        v = float(rng.uniform(0.05, 0.085))
        mel[s0:s0 + L] += v * env * (np.sin(2 * np.pi * f * tt) + 0.22 * np.sin(4 * np.pi * f * tt) * np.exp(-tt / 0.4)
                                     + 0.06 * np.sin(6 * np.pi * f * tt) * np.exp(-tt / 0.25))
        tg += float(rng.choice([1.2, 1.6, 2.0, 2.4, 3.2]))
    mel = _lowpass_fast(mel, 2600)
    x = pad + mel
    x = _vang(x, seed)
    # mở / kết từ từ
    fi, fo = int(2.0 * SR), int(3.5 * SR)
    x[:fi] *= np.linspace(0, 1, fi) ** 2
    x[-fo:] *= np.linspace(1, 0, fo) ** 1.5
    # âm lượng nhỏ, êm: RMS khoảng -24 dBFS, đỉnh không quá -9 dBFS
    rms = np.sqrt((x ** 2).mean()) + 1e-9
    x *= 10 ** (-24 / 20) / rms
    pk = np.abs(x).max()
    if pk > 10 ** (-9 / 20):
        x *= 10 ** (-9 / 20) / pk
    return x


def ghi_wav(path, x):
    st = np.stack([x, np.roll(x, 220) * 0.97], 1)       # stereo nhẹ
    d = (np.clip(st, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(d.tobytes())


if __name__ == "__main__":
    out = sys.argv[1]
    g = float(sys.argv[2]) if len(sys.argv) > 2 else 32
    sd = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    ghi_wav(out, tao_nhac(g, sd))
    print("ok", out)
