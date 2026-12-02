"""Karttapisteiden testit. Aja: python -m unittest discover -s tests -v"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))
from build_points import build_points  # noqa: E402
from build_report import DATA_FILE, read_rows  # noqa: E402

CODES = {"MA", "PP", "JK", "MP"}


def row(laji="MA", vuosi="2024", pohj="6675786.73", ita="25501661.91"):
    """Yksi onnettomuusrivi samassa muodossa kuin data/onnettomuudet.csv."""
    return {"LAJI": laji, "pohj_etrs": pohj, "ita_etrs": ita, "VAKAV_A": "1", "VV": vuosi}


class TestBuildPoints(unittest.TestCase):
    def test_piste_sisaltaa_vuoden_lajin_ja_koordinaatit(self):
        points, _ = build_points([row(laji="PP", vuosi="2023")])
        self.assertEqual(points, [{"year": 2023, "code": "PP", "pohj": 6675786.73, "ita": 25501661.91}])

    def test_puuttuva_koordinaatti_ohitetaan_ja_lasketaan(self):
        points, missing = build_points([row(), row(pohj="", ita="")])
        self.assertEqual(len(points), 1)
        self.assertEqual(missing, 1)

    def test_lajit_ovat_tunnettuja_koodeja(self):
        points, _ = build_points([row(laji=code) for code in sorted(CODES)])
        self.assertEqual({p["code"] for p in points}, CODES)


class TestTunnetutLuvut(unittest.TestCase):
    def test_vuoden_2024_pisteet_vastaavat_tunnettua_lukua(self):
        points, _ = build_points(read_rows(DATA_FILE))
        self.assertEqual(sum(1 for p in points if p["year"] == 2024), 755)

    def test_aineiston_rivit_ovat_pisteina_tai_ohitettuina(self):
        points, missing = build_points(read_rows(DATA_FILE))
        self.assertEqual(len(points) + missing, 54496)
        self.assertEqual(missing, 3)
        self.assertTrue(all(p["code"] in CODES for p in points))


if __name__ == "__main__":
    unittest.main()
