import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
const code = await readFile(new URL("../sunucu/geribildirim/worker.js", import.meta.url), "utf8");
const { default: worker } = await import("data:text/javascript;base64," + Buffer.from(code).toString("base64"));

test("legacy client payload and public export cannot expose free text, IDs, or precise timestamps", async () => {
  const m = new Map();
  const env = { GERI: {
    get: async k => m.get(k) ?? null,
    put: async (k,v) => m.set(k,v),
    list: async () => ({keys:[...m.keys()].filter(k=>k.startsWith("kayit:")).map(name=>({name})),list_complete:true})
  }};
  const legacy = {
    sema:1, surum:"0.7.0", dil:"tr", os:"Windows 11", kurulum:"a".repeat(32),
    donem:{bas:"PRIVATE_SECRET",son:"PRIVATE_SECRET"},
    araclar:{boru_kontrol:{cagri:2,hata:1,ortanca_sure:3.4,extra:"PRIVATE_SECRET"},PRIVATE_SECRET:{cagri:1}},
    onaylar:{teslim:{kabul:1,ret:0,yanitsiz:0,extra:"PRIVATE_SECRET"}},
    dersler:[{tur:"tekrar_eden_durma",baslik:"PRIVATE_SECRET",kanit:2},{tur:"PRIVATE_SECRET",kanit:1}]
  };
  const post = await worker.fetch(new Request("https://example.test/gonder",{method:"POST",body:JSON.stringify(legacy)}),env);
  assert.equal(post.status,200);
  const stored = [...m.entries()].find(([k])=>k.startsWith("kayit:"))[1];
  assert.ok(!stored.includes("PRIVATE_SECRET"));
  assert.ok(!stored.includes("kurulum"));
  assert.ok(!stored.includes("donem"));
  m.set("kayit:legacy",JSON.stringify({...legacy,alindi:"2026-01-01T01:02:03Z"}));
  const get = await worker.fetch(new Request("https://example.test/veri"),env);
  const pub = await get.json();
  assert.equal(pub.kayitlar.length,2);
  for (const row of pub.kayitlar) {
    assert.ok(!JSON.stringify(row).includes("PRIVATE_SECRET"));
    assert.ok(!("kurulum" in row));
    assert.ok(!("donem" in row));
    assert.equal(row.alindi.length,10);
    assert.deepEqual(row.dersler,[{tur:"tekrar_eden_durma",kanit:2}]);
  }
});
