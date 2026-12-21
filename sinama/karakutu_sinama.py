# Kara kutu sınaması: python sinama/karakutu_sinama.py  (sahte veri klasöründe çalışır, gerçek dosyalara dokunmaz)
import os, sys, json, time, queue, tempfile, urllib.request
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GECICI = tempfile.mkdtemp(prefix="boru_karakutu_")
os.environ["BORU_VERI"] = os.path.join(GECICI, "veri"); os.environ["BORU_KANCA_PORT"] = "47396"; os.environ["BORU_DIL"] = "tr"
sys.path.insert(0, KOK)
import karakutu, kanca

hata = []
def bekle(kosul, ad):
    print(("  tamam: " if kosul else "  SORUN: ") + ad)
    if not kosul:
        hata.append(ad)

proje = os.path.join(GECICI, "oyun"); os.makedirs(proje)
p = os.path.join(proje, "player.gd")
open(p, "w", encoding="utf-8").write("ilk hal\n")

print("1. Saklama")
k = karakutu.sakla(p, "Edit")
bekle(k["durum"] == "saklandi" and os.path.isfile(karakutu._blob(k["ozet"])), "dosyanın kopyası alındı")
bekle(karakutu.sakla(p, "Edit") == k and len(karakutu.kayitlar()) == 1, "aynı içerik ikinci kez kaydedilmedi")
bekle(karakutu.sakla(os.path.join(proje, "yeni.gd"), "Write")["durum"] == "yeni", "olmayan dosya 'yeni' diye kaydedildi")
bekle(karakutu.sakla("player.gd", "Edit", cwd=proje)["yol"] == os.path.abspath(p), "göreli yol çalışma klasörüne göre çözüldü")
eski_sinir = karakutu.DOSYA_SINIR; karakutu.DOSYA_SINIR = 3
open(p + ".buyuk", "w").write("1234")
bekle(karakutu.sakla(p + ".buyuk", "Write")["durum"] == "buyuk", "sınırı aşan büyük dosya saklanmadı")
karakutu.DOSYA_SINIR = eski_sinir

print("2. Geri getirme")
open(p, "w", encoding="utf-8").write("bozuk hal\n")
son = karakutu.son_degisiklikler()[0]
bekle(son["yol"] == os.path.abspath(p), "son değişiklikler listesinde")
karakutu.geri_getir(son)
bekle(open(p, encoding="utf-8").read() == "ilk hal\n", "dosya eski hâline döndü")
bekle(any(x.get("arac") == "geri_getir_oncesi" for x in karakutu.kayitlar()), "geri getirmeden önceki hâl de saklandı")
os.remove(p); karakutu.geri_getir(son)
bekle(open(p, encoding="utf-8").read() == "ilk hal\n", "silinmiş dosya da geri geldi")

print("3. Temizlik")
bekle(karakutu.temizle(depo_sinir=0) >= 1 and karakutu.son_degisiklikler() == [], "sınır aşılınca eski kopyalar silindi")
karakutu.sakla(p, "Edit")
bekle(karakutu.temizle() == 0 and len(karakutu.son_degisiklikler()) == 1, "sınır içindeki kopyaya dokunulmadı")

print("4. Canlı kurtla")
q = queue.Queue(); sunucu = kanca.dinle(q)
open(p, "w", encoding="utf-8").write("kancadan önce\n")
olay = {"hook_event_name": "PreToolUse", "tool_name": "Write", "cwd": proje, "tool_input": {"file_path": "player.gd", "content": "x"}}
urllib.request.urlopen(urllib.request.Request(kanca._url(), data=json.dumps(olay).encode()), timeout=5).read()
son = karakutu.son_degisiklikler()[0]
bekle(open(karakutu._blob(son["ozet"]), encoding="utf-8").read() == "kancadan önce\n", "Claude yazmadan önce kopya alındı (yanıttan önce)")
sunucu.shutdown()

print()
print("SONUÇ:", "hepsi tamam" if not hata else "%d sorun" % len(hata))
sys.exit(1 if hata else 0)
