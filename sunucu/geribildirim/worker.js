// BÖRÜ anonim geri bildirim alıcısı (Cloudflare Worker + KV).
// POST /gonder : BÖRÜ'nün (kullanıcının açıkça izin verdiği) anonim özetini kaydeder.
// GET  /veri   : kayıtları sayfa sayfa döner (anonim olduğu için herkese açık; bkz. PRIVACY.md).
// GET  /       : kısa bilgi.
// Gizli anahtar gerekmez. Kötüye kullanıma karşı: boyut sınırı, şema denetimi, IP başına günlük sınır (IP saklanmaz, özeti tutulur).

const AZAMI_BOYUT = 32 * 1024;
const GUNLUK_SINIR = 20;
const IZINLI = ["sema", "surum", "dil", "os", "kurulum", "donem", "araclar", "onaylar", "dersler"];

function json(veri, durum = 200) {
  return new Response(JSON.stringify(veri, null, 1), { status: durum, headers: { "content-type": "application/json; charset=utf-8" } });
}

async function ozet(metin) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(metin));
  return [...new Uint8Array(b)].slice(0, 8).map((x) => x.toString(16).padStart(2, "0")).join("");
}

// Project-defined categories only. Legacy clients may send titles and timestamps;
 // neither is persisted or returned. Never expose stable installation identifiers.
const ARACLAR = "boru_basla boru_durum boru_incele boru_gozler boru_oturt boru_birlestir boru_teslim boru_kontrol boru_denetle boru_dersler boru_yontem boru_risk boru_liste boru_model".split(" ");
const ONAYLAR = "teslim bekci renk ders model diger".split(" ");
const DERSLER = "tekrar_eden_durma uc_deneme onay_yanitsiz onay_red bekci_hep_devam bekci_ihlal yavas".split(" ");
const nesne = v => v !== null && typeof v === "object" && !Array.isArray(v);
const sayi = v => Number.isSafeInteger(v) && v >= 0 && v <= 1000000 ? v : 0;
const sure = v => Number.isFinite(v) && v >= 0 && v <= 86400 ? Math.round(v * 10) / 10 : 0;

function gecerli(v) {
  if (!nesne(v)) return "nesne değil";
  if (v.sema !== 1) return "şema 1 değil";
  for (const k of Object.keys(v)) if (!IZINLI.includes(k)) return "izinsiz alan";
  if (typeof v.kurulum !== "string" || !/^[0-9a-f]{32}$/.test(v.kurulum)) return "paket kimliği geçersiz";
  if (!nesne(v.araclar) || !nesne(v.onaylar) || !Array.isArray(v.dersler) || v.dersler.length > 50) return "özet geçersiz";
  return null;
}

function temiz(v) {
  const araclar = {}, onaylar = {}, dersler = [];
  for (const ad of ARACLAR) {
    const x = v.araclar?.[ad];
    if (nesne(x)) araclar[ad] = { cagri: sayi(x.cagri), hata: sayi(x.hata), ortanca_sure: sure(x.ortanca_sure) };
  }
  for (const ad of ONAYLAR) {
    const x = v.onaylar?.[ad];
    if (nesne(x)) onaylar[ad] = { kabul: sayi(x.kabul), ret: sayi(x.ret), yanitsiz: sayi(x.yanitsiz) };
  }
  if (Array.isArray(v.dersler)) for (const x of v.dersler.slice(0, 50)) {
    if (nesne(x) && DERSLER.includes(x.tur)) dersler.push({ tur: x.tur, kanit: sayi(x.kanit) });
  }
  return { sema: 1,
    surum: typeof v.surum === "string" && /^\d{1,4}\.\d{1,4}\.\d{1,4}$/.test(v.surum) ? v.surum : "0.0.0",
    dil: ["tr", "en"].includes(v.dil) ? v.dil : "diger",
    os: typeof v.os === "string" && /^Windows(?: \d+)?$/.test(v.os) ? "Windows" : "diger",
    araclar, onaylar, dersler };
}

export default {
  async fetch(istek, env) {
    const url = new URL(istek.url);
    if (istek.method === "GET" && url.pathname === "/") {
      return json({ ad: "BÖRÜ geri bildirim", kaynak: "https://github.com/anildagci/boru", gizlilik: "https://github.com/anildagci/boru/blob/main/PRIVACY.md" });
    }
    if (istek.method === "POST" && url.pathname === "/gonder") {
      const govde = await istek.text();
      if (new TextEncoder().encode(govde).length > AZAMI_BOYUT) return json({ hata: "çok büyük" }, 413);
      let v;
      try { v = JSON.parse(govde); } catch { return json({ hata: "JSON değil" }, 400); }
      const sorun = gecerli(v);
      if (sorun) return json({ hata: sorun }, 400);
      const gun = new Date().toISOString().slice(0, 10).replace(/-/g, "");
      const ip = await ozet((istek.headers.get("cf-connecting-ip") || "?") + gun);
      const sayacAnahtar = "sayac:" + gun + ":" + ip;
      const sayac = parseInt((await env.GERI.get(sayacAnahtar)) || "0", 10);
      if (sayac >= GUNLUK_SINIR) return json({ hata: "günlük sınır" }, 429);
      await env.GERI.put(sayacAnahtar, String(sayac + 1), { expirationTtl: 2 * 86400 });
      v = temiz(v);
      v.alindi = new Date().toISOString().slice(0, 10);
      const anahtar = "kayit:" + gun + ":" + crypto.randomUUID();
      await env.GERI.put(anahtar, JSON.stringify(v));
      return json({ tamam: true, anahtar });
    }
    if (istek.method === "GET" && url.pathname === "/veri") {
      const liste = await env.GERI.list({ prefix: "kayit:" + (url.searchParams.get("gun") || ""), cursor: url.searchParams.get("imlec") || undefined, limit: 100 });
      const kayitlar = [];
      for (const k of liste.keys) {
        const ham = await env.GERI.get(k.name);
        if (!ham) continue;
        try {
          const v = JSON.parse(ham);
          // Also sanitize historical records at the public read boundary.
          if (nesne(v)) kayitlar.push({ ...temiz(v), alindi: typeof v.alindi === "string" && /^\d{4}-\d{2}-\d{2}/.test(v.alindi) ? v.alindi.slice(0, 10) : null });
        } catch { /* ignore malformed historic rows */ }
      }
      return json({ kayitlar, imlec: liste.list_complete ? null : liste.cursor });
    }
    return json({ hata: "yok" }, 404);
  },
};
