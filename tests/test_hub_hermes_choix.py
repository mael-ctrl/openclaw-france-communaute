"""FAQ Hermes : choisir un parcours sans double installation imposée."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

SITE = Path(__file__).resolve().parents[1] / "sites" / "openclaw-france"

class Document(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.parts, self.tags = [], []
        self.feed(html)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
    def handle_data(self, text):
        self.parts.append(text)
    def text(self):
        return " ".join(" ".join(self.parts).split())

class HermesChoixTest(unittest.TestCase):
    def setUp(self):
        html = (SITE / "hermes/index.html").read_text(encoding="utf-8")
        self.faq = next((block for block in re.findall(r"<details\b[^>]*>.*?</details>", html, re.S)
                         if "Et OpenClaw" in block), "")
        self.assertTrue(self.faq, "FAQ comparative introuvable")
        self.doc = Document(self.faq)

    def test_un_parcours_sans_preuve_sociale_inventee(self):
        text = self.doc.text()
        self.assertIn("pas besoin d’installer les deux", text)
        self.assertIn("un seul parcours", text)
        self.assertNotIn("Beaucoup installent", text)
        self.assertIn("Nous Research", text)
        self.assertIn("projets distincts", text)

    def test_telechargement_distinct_de_configuration(self):
        text = self.doc.text()
        self.assertIn("téléchargement", text)
        self.assertIn("ne configure pas", text)
        self.assertIn("guides et fichiers", text)
        self.assertNotIn("installe l’assistant", text.replace(chr(39), "’"))

    def test_lien_vers_choix_existant_et_faq_native(self):
        links = [attrs["href"] for tag, attrs in self.doc.tags if tag == "a"]
        target = "/guides/demarrer-openclaw-hermes/#choisir"
        self.assertIn(target, links)
        self.assertIn("/openclaw/", links)
        url = urlsplit(target)
        destination = Document((SITE / url.path.lstrip("/") / "index.html").read_text())
        self.assertEqual(sum(attrs.get("id") == url.fragment for _, attrs in destination.tags), 1)
        self.assertEqual(sum(tag == "summary" for tag, _ in self.doc.tags), 1)
        self.assertNotIn("onclick", self.faq)
        self.assertNotIn("<script", self.faq)

if __name__ == "__main__":
    unittest.main()
