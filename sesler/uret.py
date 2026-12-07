# BÖRÜ'nün sesleri: tamamen bu betikle sentezlenir (kayıt ya da dış kaynak yok), CC0 olarak verilir.
#   python sesler/uret.py   -> sesler/uyari.wav, sevinc.wav, uluma.wav
# Sesler bilerek kısıktır (Windows'un çalıcısında ses düzeyi ayarı yok; kısıklık dosyanın içinde).
import os, math, wave, struct

HZ = 22050
DUZEY = 0.22                                    # en yüksek genlik (0-1): kısık


def zarf(i, n, gir=0.01, cik=0.08):
    t = i / HZ; son = (n - i) / HZ
    return min(1.0, t / gir) * min(1.0, son / cik)


def yaz(ad, ornekler):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), ad)
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(HZ)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s)) * 32767 * DUZEY)) for s in ornekler))


def ton(frek, sure, harmonik=(1.0, 0.35, 0.15), kayma=None):
    n = int(HZ * sure); faz = 0.0; out = []
    for i in range(n):
        f = frek(i / n) if callable(frek) else frek
        faz += 2 * math.pi * f / HZ
        out.append(sum(a * math.sin(faz * (k + 1)) for k, a in enumerate(harmonik)) / sum(harmonik) * zarf(i, n))
    return out


def sessiz(sure):
    return [0.0] * int(HZ * sure)


# uyarı: kısa, alçak iki vuruş ("hav-hav" hissi; havlama taklidi değil)
yaz("uyari.wav", ton(lambda x: 330 - 90 * x, 0.12, (1, .6, .4, .2)) + sessiz(0.07) + ton(lambda x: 300 - 80 * x, 0.14, (1, .6, .4, .2)))
# sevinç: yükselen üç nota
yaz("sevinc.wav", ton(523, 0.09) + ton(659, 0.09) + ton(784, 0.18))
# uluma: yavaşça yükselip inen, titreşimli tek ses (~1.3 sn)
yaz("uluma.wav", ton(lambda x: (380 + 260 * math.sin(math.pi * min(1, x * 1.4)) - 120 * max(0, x - 0.7)) * (1 + 0.012 * math.sin(x * 60)),
                     1.3, (1, .25, .08)))
print("tamam")
