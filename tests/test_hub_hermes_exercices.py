"""Découvrir les exercices existants sans dupliquer les recettes du kit."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

SITE = Path(__file__).resolve().parents[1] / "sites" / "openclaw-france"

class Document(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags, self.parts = [], []
        self.feed(html)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
    def handle_data(self, text):
        self.parts.append(text)
    def text(self):
        return " ".join(" ".join(self.parts).split())

class HermesExercicesTest(unittest.TestCase):
    def setUp(self):
        self.html = (SITE / "hermes/index.html").read_text(encoding="utf-8")
        match = re.search(r'<section id="exercices"[^>]*>(.*?)</section>', self.html, re.S)
        self.section = match.group(1) if match else ""

    def test_acces_depuis_hero_et_section_nommee(self):
        hero = re.search(r'<section class="heros">(.*?)</section>', self.html, re.S).group(1)
        self.assertIn("#exercices", [a.get("href") for tag, a in Document(hero).tags if tag == "a"])
        doc = Document(self.html)
        ids = [a["id"] for _, a in doc.tags if "id" in a]
        for ident in ("exercices", "titre-exercices"):
            self.assertEqual(ids.count(ident), 1)
        section = next(a for tag, a in doc.tags if tag == "section" and a.get("id") == "exercices")
        self.assertEqual(section.get("aria-labelledby"), "titre-exercices")
        self.assertIn("scroll-margin-top", section.get("style", ""))

    def test_choix_coherents_avec_document_existant(self):
        self.assertTrue(self.section, "Point d’entrée exercices manquant")
        doc = Document(self.section)
        self.assertEqual(sum(tag == "li" for tag, _ in doc.tags), 3)
        guide = (SITE / "dl/kit-hermes/demarrage.md").read_text(encoding="utf-8")
        for number, title in ((2, "Diagnostiquer l’espace disque"), (3, "Corriger du code"), (5, "Veille et recherche web")):
            self.assertIn(f"Usage {number}", doc.text())
            self.assertIn(title, doc.text())
            self.assertIn(f"### {number}. {title}", guide)
        for word in ("sans nettoyage", "diff", "tests", "sources", "limites"):
            self.assertIn(word, doc.text())

    def test_fichier_brut_accessible_et_precautions(self):
        self.assertTrue(self.section, "Point d’entrée exercices manquant")
        doc = Document(self.section)
        links = [a.get("href", "") for tag, a in doc.tags if tag == "a"]
        self.assertIn("/dl/kit-hermes/demarrage.md", links)
        self.assertNotIn("<script", self.section)
        for href in links:
            if href.startswith("/dl/"):
                self.assertNotIn("#", href, "Pas de fausse ancre sur le Markdown brut")
                self.assertTrue((SITE / href.lstrip("/")).is_file())
        for text in ("Markdown", "numéro", "sans compte", "sans secrets", "permissions techniques", "modèle", "outils", "payants"):
            self.assertIn(text, doc.text())
        self.assertIn("#confidentialite", links)
        self.assertIn("#budget", links)

if __name__ == "__main__":
    unittest.main()
