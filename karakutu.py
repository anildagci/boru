# Kara kutu ("BÖRÜ, geri getir!"): Claude bir dosyayı yazmadan/düzenlemeden hemen önce o dosyanın kopyasını saklar.
# Yalnız canlı kurt açıkken çalışır (haberi Claude Code'un PreToolUse kancası getirir; Claude, BÖRÜ yanıt verene kadar bekler).
# Her şey bu bilgisayarda kalır: Belgeler\BORU\karakutu (BORU_VERI ile değişir). Hiçbir şey gönderilmez.
#   depo/<ab>/<özet>  aynı içerik bir kez saklanır (SHA-256 adıyla)
#   kayit.jsonl       her kopya için: zaman, dosyanın tam yolu, özet, boyut, araç
# Sınırlar: tek dosya en çok DOSYA_SINIR; toplam DEPO_SINIR'ı ya da SAKLAMA_GUN'ü geçen en eski kopyalar silinir.
import os, json, time, shutil, hashlib, threading

DOSYA_SINIR = 64 * 1024 * 1024                   # bundan büyük dosyalar (ör. dev sahne/asset) saklanmaz, yalnız kaydı düşülür
DEPO_SINIR = 1024 * 1024 * 1024                  # kara kutunun toplam boyutu
SAKLAMA_GUN = 30
KILIT = threading.Lock()


def kok():
    import dersler
    return os.path.join(dersler.KOK, "karakutu")


def _kayit_yolu():
    return os.path.join(kok(), "kayit.jsonl")


def _blob(ozet):
    return os.path.join(kok(), "depo", ozet[:2], ozet)


def _ozet(yol):
    h = hashlib.sha256()
    with open(yol, "rb") as f:
        for parca in iter(lambda: f.read(1024 * 1024), b""):
            h.update(parca)
    return h.hexdigest()


def kayitlar():
    try:
        with open(_kayit_yolu(), encoding="utf-8") as f:
            return [json.loads(s) for s in f if s.strip()]
    except (OSError, ValueError):
        return []


def _kayit_ekle(k):
    os.makedirs(kok(), exist_ok=True)
    with open(_kayit_yolu(), "a", encoding="utf-8") as f:
        f.write(json.dumps(k, ensure_ascii=False) + "\n")


def tam_yol(yol, cwd=None):
    yol = str(yol or "")
    if yol and not os.path.isabs(yol) and cwd:
        yol = os.path.join(cwd, yol)
    return os.path.abspath(yol) if yol else ""


def sakla(yol, arac="", cwd=None):
    """Dosya varsa içeriğini kara kutuya koyar ve kaydı döner; dosya yoksa (yeni dosya) 'yeni' kaydı düşer.
    Hata fırlatabilir; kara kutu bozulsa bile Claude'un işi durmasın diye çağıran taraf (kanca.py) hatayı yutar."""
    yol = tam_yol(yol, cwd)
    if not yol:
        return None
    k = {"zaman": time.strftime("%Y-%m-%d %H:%M:%S"), "yol": yol, "arac": arac}
    with KILIT:
        if not os.path.isfile(yol):
            k["durum"] = "yeni"
        elif os.path.getsize(yol) > DOSYA_SINIR:
            k.update(durum="buyuk", boyut=os.path.getsize(yol))
        else:
            ozet = _ozet(yol); hedef = _blob(ozet)
            son = next((x for x in reversed(kayitlar()) if x.get("yol") == yol), None)
            if son and son.get("ozet") == ozet:
                return son                                   # aynı içerik az önce saklandı: kaydı çoğaltma
            if not os.path.isfile(hedef):
                os.makedirs(os.path.dirname(hedef), exist_ok=True)
                gecici = hedef + ".yaziliyor"
                shutil.copyfile(yol, gecici); os.replace(gecici, hedef)
            k.update(durum="saklandi", ozet=ozet, boyut=os.path.getsize(hedef))
        _kayit_ekle(k)
    return k


def son_degisiklikler(n=20):
    """Geri getirilebilecek en yeni kopyalar (en yeni önce)."""
    return [k for k in reversed(kayitlar()) if k.get("durum") == "saklandi" and os.path.isfile(_blob(k["ozet"]))][:n]


def geri_getir(k):
    """Kaydın kopyasını dosyanın yerine koyar. Önce dosyanın şimdiki hâlini de saklar (geri getirme de geri alınabilsin)."""
    if k.get("durum") != "saklandi" or not os.path.isfile(_blob(k["ozet"])):
        raise FileNotFoundError(k.get("yol"))
    if os.path.isfile(k["yol"]):
        sakla(k["yol"], "geri_getir_oncesi")
    os.makedirs(os.path.dirname(k["yol"]), exist_ok=True)
    gecici = k["yol"] + ".boru_geri"
    shutil.copyfile(_blob(k["ozet"]), gecici); os.replace(gecici, k["yol"])
    return k["yol"]


def temizle(depo_sinir=None, gun=None):
    """Süresi geçen ya da sınırı aşan en eski kayıtları ve artık kullanılmayan kopyaları siler. Silinen kopya sayısını döner."""
    depo_sinir = DEPO_SINIR if depo_sinir is None else depo_sinir
    esik = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time() - (SAKLAMA_GUN if gun is None else gun) * 86400))
    with KILIT:
        K = [k for k in kayitlar() if k.get("zaman", "") >= esik]
        boyut = {}
        for k in K:
            if k.get("ozet"):
                boyut[k["ozet"]] = k.get("boyut", 0)
        while K and sum(boyut.values()) > depo_sinir:          # en eskiden başlayarak bırak
            k = K.pop(0)
            if k.get("ozet") and not any(x.get("ozet") == k["ozet"] for x in K):
                boyut.pop(k["ozet"], None)
        kalan = {k["ozet"] for k in K if k.get("ozet")}
        os.makedirs(kok(), exist_ok=True)
        gecici = _kayit_yolu() + ".yeni"
        with open(gecici, "w", encoding="utf-8") as f:
            for k in K:
                f.write(json.dumps(k, ensure_ascii=False) + "\n")
        os.replace(gecici, _kayit_yolu())
        silinen = 0
        depo = os.path.join(kok(), "depo")
        for kl, _dl, dosyalar in os.walk(depo):
            for d in dosyalar:
                if d not in kalan:
                    os.remove(os.path.join(kl, d)); silinen += 1
        return silinen
