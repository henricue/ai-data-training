"""Raporttisivun selaintestit Playwrightilla (backlog 0013).

Asennus: pip install playwright && python -m playwright install chromium
Ilman Playwrightia testit ohitetaan.
"""
import functools
import re
import threading
import unittest
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    raise unittest.SkipTest("Playwright ei ole asennettu")

PUBLIC = Path(__file__).resolve().parent.parent / "public"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def digits(text):
    return re.sub(r"\s", "", text)


class TestReportPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(QuietHandler, directory=str(PUBLIC))
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_address[1]}/"
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        self.page = self.browser.new_page()
        self.addCleanup(self.page.close)

    def open(self, query=""):
        self.page.goto(self.base_url + query)
        self.page.wait_for_selector("#types tbody tr")

    def type_rows(self):
        return [
            [cell.strip() for cell in row.locator("td").all_inner_texts()]
            for row in self.page.locator("#types tbody tr").all()
        ]

    def test_kpi_luvut_vastaavat_tunnettuja_lukuja(self):
        self.open()
        self.assertEqual(digits(self.page.inner_text("#kpi-total")), "54496")
        self.assertEqual(self.page.inner_text("#kpi-injury-share"), "21 %")

    def test_ilman_suodatinta_naytetaan_kaikki_lajit(self):
        self.open()
        self.assertEqual(
            [row[0] for row in self.type_rows()],
            ["Moottoriajoneuvo", "Polkupyörä", "Jalankulkija", "Mopo tai moottoripyörä"],
        )
        self.assertTrue(self.page.locator("#selected").is_hidden())

    def test_laji_pp_nayttaa_vain_pyoraonnettomuudet(self):
        self.open("?laji=PP")
        rows = self.type_rows()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], "Polkupyörä")
        self.assertEqual(self.page.inner_text("#selected"), "Valittu laji: Polkupyörä")

    def test_laji_pienilla_kirjaimilla_toimii(self):
        self.open("?laji=jk")
        self.assertEqual([row[0] for row in self.type_rows()], ["Jalankulkija"])

    def test_tuntematon_laji_nayttaa_kaikki_lajit(self):
        self.open("?laji=XX")
        self.assertEqual(len(self.type_rows()), 4)
        self.assertEqual(self.page.inner_text("#selected"), "Valittu laji: XX")

    def test_url_parametrin_html_naytetaan_tekstina(self):
        self.open("?laji=<b>testi</b>")
        selected = self.page.locator("#selected")
        self.assertEqual(selected.inner_text(), "Valittu laji: <b>testi</b>")
        self.assertEqual(selected.locator("b").count(), 0)

    def test_vuosikaaviossa_kaksi_pylvasta_per_vuosi(self):
        self.open()
        bars = self.page.locator("#years rect")
        self.assertEqual(bars.count(), 2 * 26)  # vuodet 2000–2025
        titles = self.page.locator("#years rect title").all_text_contents()
        self.assertTrue(any(t.startswith("2024: 755 onnettomuutta, joista 289") for t in titles))

    def test_alatunnisteessa_lahde_ja_lisenssi(self):
        self.open()
        footer = self.page.inner_text("footer")
        self.assertIn("Helsingin kaupunki", footer)
        self.assertIn("CC BY 4.0", footer)

    def test_virheilmoitus_kun_raporttia_ei_voi_ladata(self):
        self.page.route("**/report.json", lambda route: route.abort())
        self.page.goto(self.base_url)
        message = self.page.locator("#message")
        message.wait_for(state="visible")
        self.assertIn("Raporttia ei voitu ladata", message.inner_text())


if __name__ == "__main__":
    unittest.main()
