# Privacy / Gizlilik

[Türkçe aşağıda](#türkçe)

## English

**By default BÖRÜ sends nothing.** Everything it keeps (settings, log, lesson candidates, your own mascots) stays on your
computer in `Documents\BORU`.

### Optional usage feedback (off unless you turn it on)

This describes the upcoming installer and updated Worker; earlier installers did not offer the installation checkbox,
and older server records may contain lesson titles and persistent random identifiers. The server update must be deployed
and historical stored records reviewed before releasing this version.

The installer shows this policy and offers an **unchecked** feedback option. Standalone builds ask on first launch.
You may enable or disable it at any time in the right-click menu. The new consent is stored separately in
`Documents\BORU\geribildirim_ayar.json`; it starts a new collection period and does not reuse legacy consent.
Only activity after explicit consent is considered. An update without the checkbox selected opts out.

**Sent:** app version, language, OS family, random per-packet ID, fixed tool call/error counts and median duration,
approval counts and lesson categories/evidence counts. Actual journal timestamps, file/folder/person names, profiles,
questions, lesson titles, model notes, images, models and test runs are not sent. Profile/question/note tools are excluded.

At most once a week during ordinary use, BÖRÜ saves the exact intended payload to
`Documents\BORU\gonderilenler\` before sending via HTTPS. A local log records successful or failed requests.
Turning feedback off stops new sends; a request already in progress may finish. Previously public data cannot always be recalled.

**Destination and use:** Cloudflare Worker (`boru-geribildirim.anilcan-dagci.workers.dev`, source in
[`sunucu/geribildirim`](sunucu/geribildirim)) stores validated statistics in Cloudflare KV. The Worker uses a daily IP-derived
hash for rate limiting (two-day retention); this is not raw IP storage by the application and is not a guarantee of anonymity.
Cloudflare processes network requests. Statistics returned by `/veri` omit packet identifiers, precise times and free text.
Curated statistics may be publicly released (e.g. on Hugging Face) to improve BÖRÜ or train its small model. Do not opt in
if you do not agree with this use. Public feedback is not automatically used as trustworthy training data.

### Local model (optional)

If you turn on the local model, BÖRÜ talks only to Ollama on your own computer (`127.0.0.1`). Your questions, the rules and
your private profile (`Documents\BORU\ozel\PROFIL.md`) go to that local model and nowhere else. The one-time model
download comes from Ollama's registry. Questions asked through `boru_sor` and your profile are never part of feedback.

### Claude Code / Codex settings

BÖRÜ changes `~\.claude.json` or `~\.codex\config.toml` only after you click *Connect*; it backs the file up first and
writes only the `boru` entry.

### Live wolf (optional)

If you turn on the live wolf, BÖRÜ adds its own entries to `~\.claude\settings.json` (after a backup) so that Claude Code
tells BÖRÜ what it is doing. These updates go only to BÖRÜ on your own computer (`127.0.0.1`), never to the internet.
BÖRÜ keeps a short local log of them in `Documents\BORU\kanca_gunlugu.jsonl` (time, event, tool name, file name or the
first 200 characters of a command). This log is never part of feedback. Turning the live wolf off removes only BÖRÜ's
entries from the settings file.

**Black box:** while the live wolf is on, just before Claude Code writes or edits a file, BÖRÜ copies that file's current
content to `Documents\BORU\karakutu` (with its full path), so it can be brought back. Files larger than 64 MB are not
copied. Copies older than 30 days, or beyond 1 GB in total, are deleted automatically. Nothing from the black box is ever
sent anywhere; you can delete the folder at any time.

## Türkçe

**BÖRÜ varsayılan olarak hiçbir şey göndermez.** Tuttuğu her şey (ayarlar, günlük, ders adayları, kendi maskotların)
bilgisayarında, `Belgeler\BORU` altında kalır.

### İsteğe bağlı kullanım geri bildirimi (sen açmadıkça kapalı)

Bu bölüm yeni yükleyici ve güncellenmiş Worker içindir. Önceki yükleyicilerde kurulum kutusu yoktu; eski sunucu
kayıtları ders başlığı ve kalıcı rastgele kimlik içerebilir. Yeni sürüm yayımlanmadan önce sunucu güncellenmeli ve
geçmiş kayıtlar gözden geçirilmelidir.

Kurulum gizlilik politikasını gösterir ve **işaretsiz** bir geri bildirim seçeneği sunar. Bağımsız çalıştırmada ilk
açılışta sorulur. Sağ tık menüsünden istediğin an açıp kapatabilirsin. Yeni izin
`Belgeler\BORU\geribildirim_ayar.json` içinde ayrı tutulur; eski izni kullanmaz, yeni bir toplama dönemi başlatır.
Yalnız açık izin sonrasındaki etkinlik değerlendirilir. Güncellemede kutuyu işaretlemezsen geri bildirim kapanır.

**Gönderilen:** sürüm, dil, işletim sistemi ailesi, her paket için rastgele kimlik, sabit araç çağrı/hata sayıları ve
ortanca süre, onay sayıları ve ders kategorileri/kanıt sayıları. Günlük zamanları, dosya/klasör/kişi adları, profil,
soru, ders başlığı, model notu, görsel, model ve sınama kaydı gönderilmez. Profil/soru/not araçları hariç tutulur.

Normal kullanımda haftada en çok bir kez, amaçlanan paketin tam hâli HTTPS ile gönderilmeden önce
`Belgeler\BORU\gonderilenler\` altına yazılır. Yerel günlük başarı/başarısızlık durumunu tutar. İzni kapatmak yeni
gönderimleri durdurur; başlamış istek tamamlanabilir. Önceden yayımlanan veriler her zaman geri alınamaz.

**Hedef ve amaç:** Cloudflare Worker (`boru-geribildirim.anilcan-dagci.workers.dev`, kaynak
[`sunucu/geribildirim`](sunucu/geribildirim)) doğrulanmış istatistikleri Cloudflare KV'de saklar. Kötüye kullanımı
sınırlamak için IP'den türetilmiş günlük özet iki gün tutulur; bu, uygulamanın ham IP saklamadığı anlamına gelir, anonimlik
garantisi değildir. Cloudflare ağ isteklerini işler. `/veri` paket kimliğini, kesin zamanı ve serbest metni dışarı vermez.
Seçilen istatistikler BÖRÜ'yü geliştirmek ve küçük modelini eğitmek için açık veri seti olarak (ör. Hugging Face)
yayımlanabilir. Bu kullanımı kabul etmiyorsan izin verme. Açık geri bildirim doğrudan güvenilir eğitim verisi sayılmaz.

### Yerel model (isteğe bağlı)

Yerel modeli açarsan BÖRÜ yalnız kendi bilgisayarındaki Ollama ile (`127.0.0.1`) konuşur. Soruların, kurallar ve özel
profilin (`Belgeler\BORU\ozel\PROFIL.md`) yalnız o yerel modele gider. Modelin bir kerelik indirmesi Ollama'nın kayıt
deposundan yapılır. `boru_sor` ile sorulan sorular ve profilin hiçbir zaman geri bildirime girmez.

### Claude Code / Codex ayarları

BÖRÜ `~\.claude.json` ya da `~\.codex\config.toml` dosyasını yalnız sen *Bağla* dedikten sonra değiştirir; önce yedekler,
yalnız `boru` girdisini yazar.

### Canlı kurt (isteğe bağlı)

Canlı kurdu açarsan BÖRÜ, Claude Code ne yaptığını kendisine haber versin diye `~\.claude\settings.json` dosyasına (önce
yedekleyerek) kendi girdilerini ekler. Bu haberler yalnız kendi bilgisayarındaki BÖRÜ'ye (`127.0.0.1`) gider, internete
çıkmaz. BÖRÜ bunların kısa bir yerel günlüğünü `Belgeler\BORU\kanca_gunlugu.jsonl` dosyasında tutar (zaman, olay, araç
adı, dosya adı ya da komutun ilk 200 karakteri). Bu günlük hiçbir zaman geri bildirime girmez. Canlı kurdu kapatınca ayar
dosyasından yalnız BÖRÜ'nün girdileri silinir.

**Kara kutu:** canlı kurt açıkken Claude Code bir dosyayı yazmadan ya da düzenlemeden hemen önce BÖRÜ o dosyanın o anki
içeriğini (tam yoluyla birlikte) `Belgeler\BORU\karakutu` altına kopyalar; böylece geri getirilebilir. 64 MB'tan büyük
dosyalar kopyalanmaz. 30 günden eski ya da toplamı 1 GB'ı aşan kopyalar kendiliğinden silinir. Kara kutudan hiçbir şey
hiçbir yere gönderilmez; klasörü istediğin an silebilirsin.
