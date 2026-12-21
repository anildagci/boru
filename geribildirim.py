"""Opt-in, strictly structured feedback. No journal text or file paths are uploaded."""
import json
import math
import os
import platform
import re
import tempfile
import threading
import time
import urllib.request
import uuid

import dersler

ADRES = os.environ.get("BORU_GERI_ADRES", "https://boru-geribildirim.anilcan-dagci.workers.dev/gonder")
SIKLIK = 7 * 86400
KLASOR = os.path.join(dersler.KOK, "gonderilenler")
AYAR = os.path.join(dersler.KOK, "geribildirim_ayar.json")
REGISTRY_KEY = r"Software\DownStroke Studios\BORU"
REGISTRY_VALUE = "FeedbackConsent"
KILIT = threading.RLock()
GONDERIM = threading.Lock()
ARACLAR = frozenset("boru_basla boru_durum boru_incele boru_gozler boru_oturt boru_birlestir boru_teslim boru_kontrol boru_denetle boru_not boru_dersler boru_yontem boru_risk boru_liste boru_model".split())
ONAYLAR = frozenset("teslim bekci renk ders model diger".split())
DERSLER = frozenset("tekrar_eden_durma uc_deneme onay_yanitsiz onay_red bekci_hep_devam bekci_ihlal yavas".split())


def bilgi(dil):
    if dil == "tr":
        return ("İstersen haftada en çok bir kez kullanım özeti gönderilir: araç/başarı/hata/süre ve "
                "onay sayıları, ders kategorileri. Dosya, soru, profil ve serbest metin gönderilmez. "
                "Özetler Cloudflare'da saklanır, kimliksiz istatistikler herkese açık olabilir ve "
                "BÖRÜ'nün geliştirilmesi/model eğitimi için kullanılabilir. İstediğin an kapatabilirsin. "
                "Ayrıntı: github.com/anildagci/boru/blob/main/PRIVACY.md")
    return ("Optional weekly usage summary: tool calls, errors, durations, approval counts and lesson categories. "
            "No files, questions, profiles or free text. Summaries are stored on Cloudflare; de-identified statistics "
            "may be public and used to improve BÖRÜ or train its model. Turn this off at any time. "
            "Details: github.com/anildagci/boru/blob/main/PRIVACY.md")


def _oku():
    try:
        with open(AYAR, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _ayar_yaz(d):
    os.makedirs(dersler.KOK, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dersler.KOK, prefix=".feedback-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=1, ensure_ascii=False)
        os.replace(tmp, AYAR)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def _yeni_izin(deger):
    # New consent begins a new collection period; old journal entries are not uploaded.
    return {"geribildirim": deger is True, "geribildirim_son": time.strftime("%Y-%m-%d %H:%M:%S")}


def _ayar():
    with KILIT:
        d = _oku()
        if os.name != "nt":
            return d
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, REGISTRY_KEY, 0,
                                winreg.KEY_QUERY_VALUE | winreg.KEY_SET_VALUE | winreg.KEY_WOW64_32KEY) as key:
                value, typ = winreg.QueryValueEx(key, REGISTRY_VALUE)
                d = _yeni_izin(typ == winreg.REG_DWORD and value == 1)
                _ayar_yaz(d)
                winreg.DeleteValue(key, REGISTRY_VALUE)
        except FileNotFoundError:
            pass
        except OSError:
            # If a new installer preference cannot be read/applied, fail closed.
            return {"geribildirim": False}
        return d


def izin():
    """True: consent; False: declined; None: not yet asked."""
    return _ayar().get("geribildirim")


def izin_yaz(deger):
    with KILIT:
        eski = _ayar()
        if eski.get("geribildirim") is not (deger is True):
            _ayar_yaz(_yeni_izin(deger))


def ozet(surum, dil, a=None):
    """Build a package without sending. Only allowlisted numerical/categorical fields."""
    a = _ayar() if a is None else a
    son = a.get("geribildirim_son", "")
    K = [k for k in dersler.kayitlar() if isinstance(k, dict)
         and isinstance(k.get("zaman"), str) and re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d", k["zaman"])
         and k["zaman"] > son and not k.get("sinama")
         and k.get("arac") not in ("boru_profil", "boru_sor", "boru_not")]
    araclar = {}
    for k in K:
        if k.get("arac") in ARACLAR:
            x = araclar.setdefault(k["arac"], {"cagri": 0, "hata": 0, "sure": []})
            x["cagri"] += 1
            x["hata"] += bool(k.get("hata"))
            sure = k.get("sure")
            if isinstance(sure, (int, float)) and math.isfinite(sure) and 0 <= sure <= 86400:
                x["sure"].append(round(sure, 1))
    for x in araclar.values():
        s = sorted(x.pop("sure"))
        x["ortanca_sure"] = s[len(s) // 2] if s else 0
    onaylar = {}
    for k in K:
        if "onay" in k:
            t = dersler._onay_tur(k)
            t = t if t in ONAYLAR else "diger"
            c, sec = k.get("cevap"), k.get("secenekler") or []
            sonuc = "yanitsiz" if c is None else ("kabul" if sec and c == sec[0] else "ret")
            onaylar.setdefault(t, {"kabul": 0, "ret": 0, "yanitsiz": 0})[sonuc] += 1
    ders = [{"tur": x["tur"], "kanit": len(x["kanit"])}
            for x in dersler.adaylar(K) if x["tur"] in DERSLER][:50]
    zamanlar = [k["zaman"] for k in K]
    return {"sema": 1, "surum": surum if re.fullmatch(r"\d+\.\d+\.\d+", surum) else "0.0.0",
            "dil": dil if dil in ("tr", "en") else "diger", "os": "Windows" if platform.system() == "Windows" else "diger",
            "kurulum": uuid.uuid4().hex,  # fresh random packet ID, not a persistent installation ID
            "donem": {"bas": min(zamanlar, default=""), "son": max(zamanlar, default="")},
            "araclar": araclar, "onaylar": onaylar, "dersler": ders}


def gonder(surum, dil, zorla=False):
    if not GONDERIM.acquire(blocking=False):
        return "gönderim sürüyor", None
    try:
        a = _ayar()
        if a.get("geribildirim") is not True:
            return "izin yok", None
        if not zorla and time.time() - a.get("geribildirim_zaman", 0) < SIKLIK:
            return "zamanı gelmedi", None
        p = ozet(surum, dil, a)
        if not (p["araclar"] or p["onaylar"] or p["dersler"]):
            return "yeni kayıt yok", None
        # Exact transmitted data excludes journal timestamps; watermark stays local.
        giden = dict(p, donem={"bas": "", "son": ""})
        os.makedirs(KLASOR, exist_ok=True)
        yol = os.path.join(KLASOR, time.strftime("%Y-%m-%d_%H%M%S") + "_" + p["kurulum"][:8] + ".json")
        with open(yol, "w", encoding="utf-8") as f:
            json.dump(giden, f, indent=1, ensure_ascii=False)
        if _ayar() != a:
            return "izin değişti", yol
        try:
            istek = urllib.request.Request(ADRES, data=json.dumps(giden).encode("utf-8"),
                                            headers={"content-type": "application/json", "user-agent": "BORU/" + p["surum"]})
            cevap = json.loads(urllib.request.urlopen(istek, timeout=15).read().decode("utf-8"))
            durum = "gönderildi" if cevap.get("tamam") else "sunucu reddetti"
        except Exception:
            durum = "gönderilemedi"
        with KILIT:
            # Do not restore consent that was revoked while the request was in flight.
            if _ayar() == a and durum == "gönderildi":
                a["geribildirim_zaman"] = time.time()
                a["geribildirim_son"] = p["donem"]["son"] or a["geribildirim_son"]
                _ayar_yaz(a)
        with open(os.path.join(KLASOR, "_gunluk.txt"), "a", encoding="utf-8") as f:
            f.write("%s  %s  %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), os.path.basename(yol), durum))
        return durum, yol
    finally:
        GONDERIM.release()


def arka_planda(surum, dil):
    threading.Thread(target=lambda: gonder(surum, dil), daemon=True).start()
