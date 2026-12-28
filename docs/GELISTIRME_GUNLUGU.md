# BÖRÜ geliştirme günlüğü

Haftalık otomatik geliştirme oturumları bu dosyayı okuyup kaldığı yerden devam eder ve sonuna kendi kaydını ekler.
Proje sahibi kod bilmiyor: her kayıt kısa ve sade Türkçe olmalı.

## Yön (Kasım 2026'da kararlaştırıldı)

- **Amaç:** BÖRÜ, DownStroke Studios'un maskotu ve ilk açık kaynak projesi. Ücretsiz kalır. Görevi, sevilen ve gerçekten
  kullanılan bir araç olarak stüdyonun sosyal medyasına ve oyunlarına kitle getirmek; ileride gönüllü katkıcıları stüdyoya
  çekmek.
- **Hedef kitle:** Claude Code ya da Codex ile oyun geliştiren bağımsız geliştiriciler ve sanatçılar (Godot, Unity, Blender).
- **Ürün:** masaüstünde yapay zekâyı izleyen canlı kurt (tatlı taraf, video içeriği) + projeyi koruyan bekçi (yedek, geri al,
  işlemden önce sor) + çalışma yöntemi + 3B paketi.
- **Yapılmayacaklar:** yerel model geliştirmesi (donduruldu), ücretli ürün, Steam.
- Ayrıntılı plan: README.tr.md > Yol haritası. Kanca bilgisi: docs/KANCA_ARASTIRMASI.md.

## Çalışma kuralları (otomatik oturumlar için)

- Haftada bir oturum; oturum başına 1-2 küçük, bitmiş ve sınanmış iş. Büyük işi parçala, gerisini "Sıradakiler"e yaz.
- Kod değişikliğinde `python sinama/kanca_sinama.py` ve ilgili sınamalar geçmeli; yeni özelliğe sınama ekle.
- Pencereyi Linux'ta görmek için: `apt` ile gelen `/usr/bin/python3.12` (tkinter var) + `xvfb-run` + `boru.py --shot`.
  Sahte ev/veri: `BORU_EV`, `BORU_VERI`. Bağlantı sorusu çıkmasın diye veri klasörüne `ayar.json` = `{"baglanti_sorma": true}`.
- Kullanıcıya görünen her yeni metin `_()` ile sarılır ve İngilizcesi `dil_en.json`'a eklenir.
- Gizlilik: hiçbir şey varsayılan olarak bilgisayardan çıkmaz; yeni bir veri yolu PRIVACY.md'ye yazılır.
- Dürüstlük: README'deki "Dürüst sınırlar" her zaman gerçeği söyler.
- Sürüm etiketi (`v*`) atmak kullanıcıya ulaşan bir yayındır: önce proje sahibine sor.
- Sürüm notu: `docs/surum_notlari/<etiket>.md` yaz, sonra `surum_notu` iş akışını (Actions, workflow_dispatch, girdi `etiket`) çalıştır.
- İki haftada bir (çift ISO haftalarında) oturumun başında kısa bir araştırma: benzer araçlar, Claude Code/Codex'teki
  yenilikler, oyun geliştirici topluluklarında yapay zekâ dertleri, içerik fikirleri. Bulguları buraya "Araştırma" başlığıyla yaz.

## Sıradakiler

Sıra proje sahibiyle 24 Kasım 2026'da onaylandı (Blender/Godot/Unity eklentileri ve 3B karşılaştırması aynı gün eklendi; 17 Aralık'ta Kara kutu Blender'ın önüne alındı). Yukarıdan aşağı ilerle; bir madde Windows ya da proje sahibi
beklediği için tıkanırsa bir sonrakine geç ve tıkanıklığı son mesajda söyle.

1. **Windows sınaması:** proje sahibi "şimdi deneyelim" dediğinde yapılır. Bekleme, sorma, hatırlatma; geliştirmeye devam et.
   Yapılınca adımları tek tek, kopyala-yapıştır olarak ver; sonuçları docs/KANCA_ARASTIRMASI.md'ye işle.
2. **0.7 sürümü: kurt daha canlı.**
   - ✅ Uyku ve uyanma (30 Kasım): uzun süre iş yokken ya da uzun bir komut sürerken kurt kıvrılıp uyur, iş bitince uyanır. Yeni
     "uyuyor" karesi gerekir; maskot setinde olmayan kare için yedek kare kullan (eski maskotlar bozulmasın).
   - ✅ Sesler (7 Aralık): riskli komutta kısa havlama, iş bitince küçük sevinç sesi, uzun iş bitince uluma. Varsayılan kısık, menüden
     tamamen kapatılabilir; yalnız önemli anlarda. Yalnız serbest lisanslı (CC0) ya da stüdyonun kendi kaydı; kaynak ve
     lisans bir dosyada yazılı. Windows'ta `winsound` (ek kütüphane yok).
   - ✅ Daha sıcak konuşma dili (7 Aralık): uyarının ciddiyeti korunarak kişilikli metinler (ör. "Emin misin patron?"). TR ve EN.
   - ✅ Sürüm numaraları 0.7.0 ve sürüm notu taslağı (14 Aralık; etiket bekliyor). (`boru.py` SURUM, `surum_bilgisi.txt`, `kurulum/boru.iss`), sürüm notu; etiket için proje sahibine sor.
3. ✅ **README için hareketli GIF (14 Aralık):** kurdun kendi çizimiyle (xvfb + `--shot` kareleri ya da doğrudan çizim) düzenleme →
   silme uyarısı → sevinç akışı. 0.7 ile birlikte.
4. **Kara kutu, "BÖRÜ, geri getir!":** Write/Edit öncesi dosyanın kopyası; riskli komut öncesi proje klasörünün anlık
   kopyası (aynı içeriği iki kez saklamayan depo; büyük asset'lere dikkat; boyut sınırı ve eski kopyaları temizleme).
   Kurda tıklayınca son değişiklikler listesi ve *Geri getir*. Proje sahibi 17 Aralık'ta öne aldı (rakiplerden ayıran özellik).
   - ✅ 1. parça (21 Aralık): Write/Edit öncesi kopya (`karakutu.py`, aynı içerik bir kez, 64 MB/1 GB/30 gün sınırı).
   - ✅ 2. parça (28 Aralık): menüden "Son değişiklikler" penceresi ve *Geri getir* (`karakutu.son_degisiklikler`, `geri_getir` hazır).
   - 3. parça: riskli komuttan (rm, git reset --hard…) önce proje klasörünün anlık kopyası (büyük asset sınırıyla).
5. **Blender eklentisi (0.8): kurt senin işine de tepki versin.** Blender eklentisi (GPL) aynı yerel dinleyiciye
   (`127.0.0.1`, `kanca.py`) haber gönderir: render başladı → kurt uyur, bitti → uyanıp sevinir, çöktü/iptal → havlar;
   kayıt; sahnede üçgen sayısı ya da doku boyutu sınırı aşınca uyarı (3B paketindeki ölçümlerle aynı mantık). Claude
   kullanmayan Blender kullanıcıları da kurdu kullanabilsin. Kurulum sade olmalı (BÖRÜ menüsünden "Blender'a ekle").
   Blender'ın `bpy.app.handlers` (render_init, render_complete, render_cancel, save_post) olaylarını kullan.
6. **"Emin misin patron?": işlemden önce sor.** Claude Code `PreToolUse` ile silme, üstüne yazma, `git push -f`,
   `git reset --hard` gibi işlemlerde kurt kendi penceresinde sorar; *Hayır* → `deny`. Oyun projesi kuralları (`Assets`,
   `.tscn`, `.unity`, `.blend`, kayıt dosyaları). Sonra Codex (yalnız `deny` destekli).
7. **Koku alma: gizli anahtar uyarısı.** `.env` ve benzeri gizli dosyalar okunurken uyarı; `git push`/`commit` öncesi
   gönderilecek değişikliklerde API anahtarı ve şifre taraması. 5. madde gelince gönderimi durdurabilir.
8. **Maskot paylaşma ve galeri:** maskotu tek dosyayla dışa/içe aktarma, depoda galeri, katkı rehberi (CONTRIBUTING.md).
9. **Token ateşi:** kancanın verdiği `transcript_path` kaydından harcanan token'lar; kurt ateşe kemik atar. Dolar değil
   (abonelikle kullananlar token başına ödemez); gerçek tutar gösterilebiliyorsa ayrıca doğrula. Aynı komutun art arda
   denenmesi (döngü) → ateş büyür, kurt terler.
10. **Godot ve Unity eklentileri:** editör eklentisi derleme/oynatma başlayınca ve bitince, hata çıkınca kurda haber
   verir (aynı dinleyici). Önce Godot (açık kaynak, Türk bağımsız geliştiricilerde yaygın), sonra Unity.
11. **"Claude tek başına" ve "Claude + BÖRÜ" 3B karşılaştırması:** aynı karakter işi iki kez; sonuçlar yan yana,
   video içeriği. Öncesinde 3B paketine yeni kontroller: ters yüzler, bozuk UV, iskelet ağırlığı sorunları, aşırı büyük
   dokular. Model eğitimi yok; Claude'u araçla güçlendirmek.
12. **Böcek kovalama:** komut hata verince kurt böcek kovalar, aynı komut başarılı olunca yakalar (PostToolUse).
13. **Sonra:** anı yakala (GIF kaydedici; balonda dosya adı/komut sızmasına dikkat), isteğe bağlı mola hatırlatıcısı.


Sürekli: her sürüm için 30-45 sn video senaryosu (storyboard) taslağı `docs/icerik/` altına; topluluk için
"good first issue" adayları.

## Kayıtlar

### 24 Kasım 2026: yön değişikliği ve canlı kurt
- README ve yol haritası yeni yöne göre yeniden yazıldı (oyun geliştiriciler, canlı kurt, stüdyo maskotu).
- Kanca araştırması yapıldı (docs/KANCA_ARASTIRMASI.md).
- Canlı kurt ilk sürüm: `kanca.py`, sağ tık > Canlı kurt (Claude Code). Yalnız izler. Sınama: `sinama/kanca_sinama.py`.
- Linux'ta sanal ekranla üç durum görüldü (düzenleme, silme uyarısı, iş bitti): docs/img/canli_kurt_tr.png.
- Windows'ta henüz denenmedi.
- Tanıtım metinleri eşitlendi (yükleyici, açılış mesajları, HF kartı kaynağı); v0.4.0 sürüm notundaki "durdurur" abartısı düzeltildi.
- GitHub depo açıklaması ve HF kartı proje sahibinin elle değiştirmesine bırakıldı (araç izni yok).
- Proje sahibinden gelen iki fikir listesi değerlendirildi; birleşik sıra onaylandı (yukarıda "Sıradakiler").
- Yeni yön: kurt yalnız yapay zekâya değil, kullanıcının Blender/Godot/Unity işine de tepki verecek (kitleyi Claude Code dışına genişletir). Sıraya 4, 10 ve 11. madde olarak eklendi.

### 30 Kasım 2026: uyku ve uyanma
- Zamanlanmış oturum işi yaptı ama GitHub'a gönderemedi (otomatik açılan oturumun depoya yazma izni yoktu); iş kayboldu.
  Ana oturumda yeniden yapıldı. Zamanlanmış görev artık yazma izni olan ana oturumda çalışıyor.
- Kurt 5 dakika (BORU_UYKU_SN) hiçbir haber almazsa uyur: gözler kapalı, yavaş nefes, yükselen "z"ler. Maskot setinde
  isteğe bağlı "uyuyor.png" varsa o, yoksa "kirp" karesi. Claude'dan haber, soru ya da tıklama uyandırır; haberle uyanınca
  "Uyandım!" der. Uyandıran tıklama paneli açmaz.
- Linux'ta sanal ekranda hazır maskot ve çizim kurtla görüldü. Windows'ta denenmedi.

### 7 Aralık 2026: sesler, sıcak dil ve araştırma
- Üç kısa ses (`sesler/`, BÖRÜ'nün kendi ürettiği, CC0; üretici `sesler/uret.py`): riskli komutta uyarı, iş bitince sevinç,
  2 dakikadan uzun iş bitince uluma. Kısık, en az 3 sn arayla, sağ tık > Sesler ile kapanır. Yalnız Windows'ta çalar (`winsound`).
- Kurdun metinleri daha sıcak: "Hop, patron! Claude dosya siliyor. Gözünü dört aç.", "İş bitti, patron!" (TR ve EN).
- Sınamalar güncellendi ve geçti; Linux'ta sanal ekranda açıldı. Sesler Windows'ta denenmedi (Linux'ta ses yok).
- 0.7'de kalan tek iş: sürüm numaraları ve sürüm notu; etiket için proje sahibine sorulacak.

#### Araştırma (ISO hafta 50)
- **Rakipler çıktı:** Claude Code için masaüstü evcil hayvanları var: Claudlet, ClaudePet (macOS), Woofy (havlayan Shiba),
  birkaç "claude-pet" deposu. Çoğu yalnız "Claude çalışıyor/bitti" gösterir. BÖRÜ'nün farkı tatlılık olamaz; **koruma**
  (kara kutu, geri getir, işlemden önce sor), **oyun geliştirme/Blender odağı**, Türkçe ve stüdyo karakteri olmalı.
- **Gerçek olaylar** koruma ihtiyacını gösteriyor: yapay zekâ ajanlarının proje klasörünü ya da diski silmesi (Claude Code
  ile on binlerce dosyanın silinmesi, bir Unity projesinde 100 GB kayıp, bir sürücünün tamamen silinmesi haberleri).
  Oyun projelerinde ikili dosyalar (sahne, `.blend`, `.uasset`) git'le kolay geri alınamıyor.
- **Öneri (17 Aralık'ta proje sahibi onayladı, uygulandı):** 5. madde "Kara kutu"yu 3-4'ün önüne almak. Rakiplerden ayıran en
  güçlü özellik ve video içeriği olarak en çarpıcısı ("BÖRÜ, geri getir!").

### 14 Aralık 2026: 0.7.0 hazır, README'de hareketli kurt
- Sürüm numaraları 0.7.0 yapıldı, sürüm notu yazıldı (`docs/surum_notlari/v0.7.0.md`). Proje sahibi 17 Aralık’ta onayladı; yayınlandı (aşağıya bak).
  Etiket onaylanınca: yükleyiciyi yap, `v0.7.0` etiketiyle yayınla, `surum_notu` iş akışını çalıştır.
- README'lerde hareketli görüntü (`docs/img/canli_kurt_tr.gif` / `_en.gif`): kurt işe koyulur → dosya düzenlenir → silme
  uyarısı → iş bitti. Yeniden üretmek için: `xvfb-run /usr/bin/python3.12 docs/img/gif_yap.py tr` (ya da `en`).
  Bunun için `boru.py`'ye yalnız denemede kullanılan `BORU_FILM` (kare kare kayıt) eklendi.
- Hata düzeltmesi: Windows yolu başka sistemde okununca balonda tam yol görünüyordu; artık yalnız dosya adı.
- Araştırma haftası değil (ISO 51). Sınamalar geçti; Windows'ta denenmedi.

### 17 Aralık 2026: 0.7.0 yayını
- Proje sahibi onayladı. Bu ortamdan etiket gönderilemiyor (izin yok); bu yüzden `derle` iş akışına `etiket` girdisi eklendi:
  Actions > derle > Run, `etiket` = `v0.7.0` → derler, etiketi ve yayını oluşturur, notu `docs/surum_notlari/` altından alır.
- Proje sahibi "Geri getir" özelliğini öne aldı: Sıradakiler'de 4. madde artık Kara kutu, Blender eklentisi 5.

### 21 Aralık 2026: SignPath hazırlığı (ChatGPT, proje sahibi adına)
- `signpath-readiness` dalını ChatGPT hazırladı (henüz incelenmedi, birleşmedi): ücretsiz kod imzalama (SignPath Foundation) başvurusu için hazırlık; onay bekleniyor.
- O dal birleşene kadar `geribildirim.py`, `sunucu/geribildirim/`, `PRIVACY.md`, `.github/workflows/derle.yml`, `kurulum/`
  dosyalarına dokunma (çakışma olmasın). Gizlilik sıkılaştırması ve yeni geri bildirim izni o dalda zaten var.
- Birleşince derleme iş akışı yayın yapamaz; sürümü proje sahibi elle onaylar ve yayınlar (bkz. CODE_SIGNING.md).
- Kendi yapay zekâ modeli / veri paneli önerisi (ChatGPT): şimdilik hayır; gerçek kullanıcı yok. ~50 düzenli kullanıcıda yeniden konuşulacak.

### 21 Aralık 2026: kara kutu, 1. parça (+ araştırma)
- Canlı kurt açıkken Claude bir dosyayı yazmadan/düzenlemeden hemen önce kurt kopyasını `Belgeler\BORU\karakutu`'ya saklıyor.
  Kopya, kurt Claude Code'a "tamam" demeden alınıyor; yani dosya değişmeden önce. Aynı içerik bir kez saklanır; 64 MB'tan
  büyük dosya saklanmaz; 30 gün / 1 GB sınırı aşılınca en eskiler silinir. Geri getirme kodda hazır, düğmesi gelecek hafta.
- Sınama: `sinama/karakutu_sinama.py` (saklama, geri getirme, silinmiş dosyayı geri getirme, temizlik, kancadan önce kopya). Geçti.
  Windows'ta denenmedi. PRIVACY.md'de yalnız canlı kurt bölümüne ekleme yapıldı (SignPath dalıyla çakışmasın diye).

#### Araştırma (ISO hafta 52)
- Yapay zekâ ajanlarının proje silmesi 2026 boyunca sürüyor (Google AI Studio'da bir RPG projesinin tamamı, Cursor'da
  "checkpoint geri getirmedi" şikâyetleri). Ortak ders: araç içi "checkpoint"ler komutla yapılan silmeyi ve elle yapılan
  değişikliği geri getirmiyor. BÖRÜ'nün kara kutusu araçtan bağımsız ve diskte; 3. parça (komut öncesi anlık kopya) bu yüzden önemli.
- Unity'nin kendi yapay zekâ asistanında da "checkpoint" var: Unity kullanıcıları için fark, BÖRÜ'nün Claude/Codex ve Blender'ı da kapsaması olmalı.
- Claude Code kancalarında `Notification` için `agent_needs_input` / `agent_completed` eşleştiricileri var (v2.1.198+): kurdun
  "seni bekliyor" tepkisi daha isabetli yapılabilir. Öneri olarak not edildi, sıra değişmedi.

### 28 Aralık 2026: kara kutu, 2. parça (geri getir penceresi)
- Sağ tık > "Son değişiklikler (geri getir)…": en yeni 40 kopya (saat, dosya adı, klasör). Seç > "Geri getir" > onay > dosya eski
  hâline döner; önce şimdiki hâli saklanır. Kurt sevinip ne yaptığını söyler. Çift tıklama da çalışır. TR/EN.
- Linux'ta sanal ekranda denendi (sınama ortamı `BORU_KARAKUTU_SINA`): liste, geri getirme ve kurdun mesajı doğru. Seçili satır
  yazısı okunmuyordu, düzeltildi. Windows'ta denenmedi. Araştırma haftası değil (ISO 53).
- Not: `messagebox` içe aktarması fonksiyonun içinde (SignPath dalı aynı satırı değiştiriyor; çakışmasın).
