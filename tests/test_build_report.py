"""Raportin laskennan testit. Aja: python -m unittest discover -s tests -v"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))
from build_report import build_report  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
