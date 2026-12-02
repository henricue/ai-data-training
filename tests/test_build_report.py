"""Raportin laskennan testit. Aja: python -m unittest discover -s tests -v"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))
from build_report import DATA_FILE, build_report, parse_location, read_rows  # noqa: E402


def row(laji="MA", vakav="1", vuosi="2024", pohj="6675786.73", ita="25501661.91"):
    """Yksi onnettomuusrivi samassa muodossa kuin data/onnettomuudet.csv."""
    return {"LAJI": laji, "pohj_etrs": pohj, "ita_etrs": ita, "VAKAV_A": vakav, "VV": vuosi}


class TestBuildReport(unittest.TestCase):
    def test_loukkaantumiset_lasketaan_koodilla_2(self):
        rows = [row(vakav="1"), row(vakav="2"), row(vakav="2")]
        report, _ = build_report(rows)
        self.assertEqual(report["years"], [{"year": 2024, "total": 3, "injury": 2}])
        self.assertEqual(report["injury_share"], 0.6667)

    def test_puuttuva_koordinaatti_ohitetaan_mutta_lasketaan_maariin(self):
        rows = [row(), row(pohj="", ita="")]
        report, missing = build_report(rows)
        self.assertEqual(missing, 1)
        self.assertEqual(report["years"][0]["total"], 2)

    def test_vuodet_jarjestetaan_nousevasti(self):
        rows = [row(vuosi="2025"), row(vuosi="2000"), row(vuosi="2012"), row(vuosi="2000")]
        report, _ = build_report(rows)
        self.assertEqual([y["year"] for y in report["years"]], [2000, 2012, 2025])
        self.assertEqual(report["years"][0]["total"], 2)

    def test_lajit_lasketaan_erikseen(self):
        rows = [row(laji="PP", vakav="2"), row(laji="PP", vakav="1"), row(laji="JK", vakav="2")]
        report, _ = build_report(rows)
        by_code = {t["code"]: t for t in report["by_type"]}
        self.assertEqual((by_code["PP"]["total"], by_code["PP"]["injury"]), (2, 1))
        self.assertEqual((by_code["JK"]["total"], by_code["JK"]["injury"]), (1, 1))
        self.assertEqual((by_code["MA"]["total"], by_code["MA"]["injury"]), (0, 0))

    def test_kaikki_lajit_ovat_raportissa_suomenkielisin_nimin(self):
        report, _ = build_report([row()])
        self.assertEqual(
            [(t["code"], t["label"]) for t in report["by_type"]],
            [("MA", "Moottoriajoneuvo"), ("PP", "Polkupyörä"), ("JK", "Jalankulkija"),
             ("MP", "Mopo tai moottoripyörä")],
        )

    def test_raportissa_on_lahde_ja_lisenssi(self):
        report, _ = build_report([row()])
        self.assertIn("Helsingin kaupunki", report["source"])
        self.assertEqual(report["license"], "CC BY 4.0")

    def test_pelkat_omaisuusvahingot_antaa_osuudeksi_nolla(self):
        report, _ = build_report([row(vakav="1"), row(vakav="1")])
        self.assertEqual(report["injury_share"], 0)
        self.assertEqual(report["years"][0]["injury"], 0)

    def test_tyhjia_valilyonteja_sisaltava_koordinaatti_tulkitaan_puuttuvaksi(self):
        self.assertIsNone(parse_location(row(pohj="  ", ita="25501661.91")))
        self.assertIsNone(parse_location(row(pohj="6675786.73", ita="")))
        self.assertEqual(parse_location(row()), (6675786.73, 25501661.91))

    def test_read_rows_lukee_puolipisteella_erotetun_csvn(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pieni.csv"
            path.write_text(
                "LAJI;pohj_etrs;ita_etrs;VAKAV_A;VV\n"
                "JK;6675786.73;25501661.91;1;2022\n"
                "PP;;;2;2023\n",
                encoding="utf-8",
            )
            rows = read_rows(path)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1], {"LAJI": "PP", "pohj_etrs": "", "ita_etrs": "", "VAKAV_A": "2", "VV": "2023"})


class TestKnownNumbers(unittest.TestCase):
    """Oikea data vs. data/README.md:n tunnetut luvut (backlog 0012)."""

    @classmethod
    def setUpClass(cls):
        cls.rows = read_rows(DATA_FILE)
        cls.report, _ = build_report(cls.rows)

    def test_rivimaara_ja_loukkaantumiset(self):
        self.assertEqual(len(self.rows), 54496)
        self.assertEqual(sum(y["injury"] for y in self.report["years"]), 11504)
        self.assertEqual(round(self.report["injury_share"] * 100), 21)

    def test_vuosi_2024(self):
        year = next(y for y in self.report["years"] if y["year"] == 2024)
        self.assertEqual((year["total"], year["injury"]), (755, 289))

    def test_vuoden_2019_ja_2020_pudotus(self):
        totals = {y["year"]: y["total"] for y in self.report["years"]}
        self.assertEqual((totals[2019], totals[2020]), (1718, 905))

    def test_pyoraonnettomuudet_2024(self):
        rows_2024 = [r for r in self.rows if r["VV"] == "2024"]
        report, _ = build_report(rows_2024)
        pp = next(t for t in report["by_type"] if t["code"] == "PP")
        self.assertEqual((pp["total"], pp["injury"]), (93, 71))

    def test_julkaistu_report_json_vastaa_dataa(self):
        import json
        published = json.loads((ROOT / "public" / "report.json").read_text(encoding="utf-8"))
        self.assertEqual(published, self.report)


if __name__ == "__main__":
    unittest.main()
