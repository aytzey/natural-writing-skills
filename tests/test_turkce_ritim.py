"""Depo kökünden çalıştırın: python3 -m unittest discover -s tests -v"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "dogal-turkce-yaz" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from turkce_ritim_tara import audit

TOOL = SCRIPTS / "turkce_ritim_tara.py"


class SunumTest(unittest.TestCase):
    def test_soru_dizisi(self):
        titles = (["Neden?"] * 10 + ["Ara"] + ["Nasıl?"] * 9 + ["Deney"]
                  + ["Sonuç?"] * 9 + ["Veri"] * 6)
        result = audit("\n".join("## " + title for title in titles), "sunum")
        self.assertEqual(result["heading_count"], 36)
        self.assertEqual(result["question_heading_count"], 28)
        self.assertEqual(result["longest_question_run"], 10)
        self.assertTrue(any("10 başlık art arda" in w for w in result["warnings"]))

    def test_daginik_sorular(self):
        result = audit("## İlk?\n## Son?\n## Ara\n" * 2, "sunum")
        self.assertEqual(result["longest_question_run"], 2)
        self.assertTrue(any("6 başlığın 4 tanesi" in w for w in result["warnings"]))

    def test_acik_baslik_ve_govde(self):
        result = audit("Slayt 1 — **Ne değişti?**\n1. iş\n2. iş\nSlayt 2: Ölçüm\nNeden?", "sunum")
        self.assertEqual(result["headings"], ["Ne değişti?", "Ölçüm"])
        self.assertEqual(result["question_heading_count"], 1)
        self.assertEqual(result["warnings"], [])

    def test_numarali_basliklar(self):
        result = audit("1. İlk?\n\n2. Son?\n3. **Ölçüm**\n4. Ne zaman?", "sunum")
        self.assertEqual(result["heading_count"], 4)
        self.assertEqual(result["longest_question_run"], 2)

    def test_sss_ve_notlar(self):
        faq = audit("# SSS\n" + "## Kimler katılabilir?\n" * 5, "landing", partial=True)
        self.assertEqual(faq["warnings"], [])
        self.assertEqual(audit("Testi henüz çalıştırmadık.", "sunum")["warnings"], [])

    def test_kod_ornekleri(self):
        sample = ("~~~md\n## Soru?\n~~~\n```py\n## Kod?\n```"
                  + "\n## [**Deney?**](https://example.org/soru?x=1) ##\nTek temiz koşu.")
        result = audit(sample, "sunum")
        self.assertEqual(result["headings"], ["Deney?"])
        self.assertEqual(result["question_marks"], 1)
        self.assertEqual(result["review_lines"][0]["line"], 8)

    def test_anlam_uyarisi(self):
        result = audit("İzin denetiminin sonucu da gözlemdir.", "sunum")
        self.assertEqual(result["review_lines"][0]["rule"], "soyut sonuç")
        self.assertFalse(audit("İzin çıkmadı. Test hiç başlamadı.", "sunum")["review_lines"])


class SayfaTest(unittest.TestCase):
    def test_parca_ve_sayfa(self):
        for mode in ("landing", "satis"):
            sample = "Son sözü misafir söyler"
            self.assertEqual(audit(sample, mode, partial=True)["warnings"], [])
            self.assertTrue(any("CTA" in w for w in audit(sample, mode)["warnings"]))
            self.assertTrue(audit("Son şans!", mode, partial=True)["warnings"])

    def test_dugme_ve_baglanti(self):
        for label in ("Demo talep et", "Demo talep edin", "Bizi arayın", "Nasıl çalıştığını gör",
                      "Demoyu izle", "Örnek yazışmayı gör", "Teklif iste", "Fiyatları inceleyin"):
            with self.subTest(label=label):
                result = audit(f"[{label}](https://example.org/kaydol)", "landing")
                self.assertEqual(result["cta_count"], 1)
                self.assertEqual(result["warnings"], [])

    def test_sozcuk_parcasi_ve_kod(self):
        result = audit("İndirimi incele. Teklif almaya karar verdik.\n~~~\nBizi arayın", "landing")
        self.assertEqual(result["cta_count"], 0)

    def test_ayni_dugme(self):
        result = audit("Demo talep et\n\nDemo talep et", "landing")
        self.assertEqual(result["cta_count"], 2)
        self.assertEqual(result["cta_types"], ["görüşme"])
        self.assertEqual(result["warnings"], [])

    def test_iki_farkli_islem(self):
        result = audit("Satın al\nDemo iste", "satis")
        self.assertEqual(len(result["cta_types"]), 2)
        self.assertTrue(any("CTA" in w for w in result["warnings"]))

    def test_konusma_ve_tur_ayrimi(self):
        sample = "İş oda servisine açılır.\nYalnız istisnalar müdüre gider."
        result = audit(sample, "landing", partial=True)
        self.assertEqual([f["line"] for f in result["review_lines"]], [1, 2])
        self.assertFalse(audit(sample, "kurmaca")["review_lines"])
        self.assertFalse(audit("Talep aynı gün yeniden açılır.", "landing")["review_lines"])


class ArayuzTest(unittest.TestCase):
    def test_kayit_ve_kisi(self):
        for mode in ("arayuz", "crm"):
            sample = "## Liste\nMüşteri burada oluşur."
            result = audit(sample, mode)
            self.assertEqual(result["review_lines"][0]["line"], 2)
            self.assertEqual(result["review_lines"][0]["match"], "Müşteri burada oluşur")
            self.assertFalse(audit("Yeni müşteriyi bu listede görürsünüz.", mode)["warnings"])
            self.assertFalse(audit("Kayıt otomatik olarak oluşur.", mode)["warnings"])

    def test_tutarli_etiketleri_koru(self):
        sample = "Dosya kaydedildi.\nDosya taşındı.\nDosya silindi."
        self.assertEqual(audit(sample, "arayuz")["warnings"], [])

    def test_stdin_json(self):
        process = subprocess.run(
            [sys.executable, str(TOOL), "-", "--mode", "landing", "--parca", "--json"],
            input="Müşteri görüşmeleri\n", text=True, capture_output=True, check=True,
            encoding="utf-8",
        )
        result = json.loads(process.stdout)
        self.assertTrue(result["partial"])
        self.assertEqual(result["warnings"], [])

    def test_onceki_ornekler(self):
        process = subprocess.run(
            [sys.executable, str(TOOL), "-", "--selftest"],
            text=True, capture_output=True, check=True,
        )
        self.assertIn("selftest ok", process.stdout)


class EpostaTest(unittest.TestCase):
    def test_tek_hatirlatma(self):
        result = audit("Yarınki toplantıyı sadece hatırlatmak istedim.", "eposta")
        self.assertEqual(result["channel_pattern_counts"]["içeriksiz takip"], 1)
        self.assertEqual(result["warnings"], [])

    def test_tesekkur_ve_tekrar(self):
        once = "Şimdiden teşekkürler."
        self.assertEqual(audit(once, "eposta")["warnings"], [])
        result = audit(once + " Peşinen teşekkür ederim.", "eposta")
        self.assertTrue(any("teşekkür tekrarlanıyor" in w for w in result["warnings"]))

    def test_suclama(self):
        result = audit("Henüz dönüş yapmadınız.", "eposta")
        self.assertTrue(any("suçlayıcı" in w for w in result["warnings"]))

    def test_uzunluk_tek_basina_kusur_sayilmaz(self):
        result = audit(" ".join(f"ürün{i}" for i in range(270)), "eposta")
        self.assertGreater(result["words"], 250)
        self.assertEqual(result["warnings"], [])


if __name__ == "__main__":
    unittest.main()
