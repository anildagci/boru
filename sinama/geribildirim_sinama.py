import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

import geribildirim as gb


class GeriBildirimSinama(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        kok = Path(self.tmp.name)
        for target, val in [("dersler.KOK", str(kok)), ("geribildirim.AYAR", str(kok / "feedback.json")),
                            ("geribildirim.KLASOR", str(kok / "gonderilenler"))]:
            p = patch(target, val)
            p.start()
            self.addCleanup(p.stop)
        # A historical opt-in in general settings must not grant the new consent.
        (kok / "ayar.json").write_text('{"geribildirim": true, "maskot": "test"}', encoding="utf-8")
        self.records = [
            {"zaman":"2099-01-01 10:00:00","arac":"boru_kontrol","sure":1.5,"hata":True,"yanit":"PRIVATE_SECRET /private/Project"},
            {"zaman":"2099-01-01 10:01:00","arac":"boru_kontrol","sure":2,"hata":True,"yanit":"PRIVATE_SECRET /private/Project"},
            {"zaman":"2099-01-01 10:02:00","arac":"boru_profil","yanit":"PRIVATE_SECRET"},
            {"zaman":"2099-01-01 10:03:00","arac":"boru_sor","yanit":"PRIVATE_SECRET"},
            {"zaman":"2099-01-01 10:04:00","arac":"boru_not","not":"PRIVATE_SECRET"},
            {"zaman":"2099-01-01 10:05:00","arac":"PRIVATE_SECRET","sure":3},
            {"zaman":"2099-01-01 10:06:00","arac":"boru_incele","sinama":True},
            {"zaman":"1999-01-01 10:00:00","arac":"boru_basla"},
            {"zaman":"2099-01-01 10:07:00","onay":"PRIVATE_SECRET","onay_tur":"PRIVATE_SECRET","cevap":"Hayır","secenekler":["Evet","Hayır"]},
        ]
        p = patch("dersler.kayitlar", return_value=self.records)
        p.start()
        self.addCleanup(p.stop)

    @patch("urllib.request.urlopen")
    def test_default_off_and_opt_out(self, request):
        self.assertIsNone(gb.izin())
        self.assertEqual(gb.gonder("0.7.0", "tr", zorla=True)[0], "izin yok")
        gb.izin_yaz(True)
        gb.izin_yaz(False)
        self.assertEqual(gb.gonder("0.7.0", "tr", zorla=True)[0], "izin yok")
        request.assert_not_called()

    @patch("urllib.request.urlopen")
    def test_only_allowed_statistics_and_weekly_limit(self, request):
        gb.izin_yaz(True)
        request.return_value.read.return_value = b'{"tamam":true}'
        status, path = gb.gonder("0.7.0", "tr")
        self.assertEqual(status, "gönderildi")
        payload = json.loads(request.call_args.args[0].data)
        self.assertEqual(payload, json.loads(Path(path).read_text(encoding="utf-8")))
        self.assertEqual(set(payload["araclar"]), {"boru_kontrol"})
        self.assertEqual(payload["araclar"]["boru_kontrol"]["cagri"], 2)
        self.assertEqual(payload["onaylar"]["diger"]["ret"], 1)
        self.assertEqual(payload["dersler"], [{"tur":"tekrar_eden_durma","kanit":2}])
        self.assertEqual(payload["donem"], {"bas":"", "son":""})
        self.assertNotIn("PRIVATE_SECRET", json.dumps(payload))
        self.assertNotEqual(payload["kurulum"], gb.ozet("0.7.0","tr")["kurulum"])
        self.assertEqual(gb.gonder("0.7.0", "tr")[0], "zamanı gelmedi")
        request.assert_called_once()

    @patch("urllib.request.urlopen")
    def test_revocation_during_send_is_not_restored(self, request):
        gb.izin_yaz(True)
        def respond(*args, **kwargs):
            gb.izin_yaz(False)
            result = Mock()
            result.read.return_value = b'{"tamam":true}'
            return result
        request.side_effect = respond
        gb.gonder("0.7.0","tr")
        self.assertIs(gb.izin(), False)


if __name__ == "__main__":
    unittest.main()
