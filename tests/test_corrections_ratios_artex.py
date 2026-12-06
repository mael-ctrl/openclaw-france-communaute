"""Corrections ciblées ARTEX / attribution ChatGPT ; aucun réseau requis."""
import copy
import html
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'engine'))
import construction


class CorrectionsCiblees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.identites = json.loads((ROOT / 'tests/fixtures/corrections-identites-2026-12-06.json').read_text())

    def articles(self):
        for original in self.identites:
            yield original, json.loads((ROOT / original['path']).read_text())

    def test_six_notes_visibles_attribuees(self):
        self.assertEqual(len(self.identites), 6)
        for old, article in self.articles():
            with self.subTest(path=old['path']):
                rendered = construction.page_article(article, [])
                self.assertIn('id="correction-editoriale"', rendered)
                self.assertEqual(article['correction']['original_sha256'], old['sha256'])
                self.assertIn('IA', article['correction']['preparation'])
                self.assertNotIn('non publiée', article['correction']['preparation'])
                self.assertIn(html.escape(article['correction']['note'], quote=True), rendered)
                self.assertNotIn('Aucun fait inventé', rendered)

    def test_identites_sources_ancres_et_dates_preservees(self):
        for old, article in self.articles():
            with self.subTest(path=old['path']):
                before = copy.deepcopy(article)
                for field in ('slug', 'pivot', 'date', 'tags', 'gen'):
                    self.assertEqual(article[field], old[field])
                self.assertEqual(article['sources'][:-1], old['sources'])
                rendered = construction.page_article(article, [])
                self.assertEqual(article, before)
                self.assertIn('rel="canonical" href="https://communaute-ia.fr/articles/' + old['slug'] + '/"', rendered)
                for anchor in old['anchors']:
                    self.assertIn('id="' + anchor + '"', rendered)
                ids = re.findall(r'\bid="([^"]+)"', rendered)
                self.assertEqual(len(ids), len(set(ids)))
                self.assertNotIn('"dateModified"', rendered)
                self.assertNotIn('"datePublished"', rendered)
                self.assertIn('<details class="sommaire-article">', rendered)

    def test_artex_distingue_tentatives_et_compromissions(self):
        rows = [a for _, a in self.articles() if a['pivot'] == 'b8bbbc3f9a58e7fe']
        self.assertEqual(len(rows), 1)
        a = rows[0]
        for text in ('certaines intrusions', '67 000 personnes', 'tentatives de connexion vers plus de 2 250 tenants', 'ne signifie pas que tous ces environnements ont été compromis', 'pas une mesure indépendante'):
            self.assertIn(text, a['html'])
        self.assertIn('https://www.ic3.gov/CSA/2026/261113.pdf', [s['url'] for s in a['sources']])
        self.assertNotIn('rend obsolète une détection', a['html'])

    def test_cinq_reprises_attribuent_ratio_et_limites(self):
        rows = [a for _, a in self.articles() if a['pivot'] != 'b8bbbc3f9a58e7fe']
        self.assertEqual(len(rows), 5)
        for a in rows:
            with self.subTest(slug=a['slug']):
                for text in ('Adam Fry', 'environ un cinquième', 'chiffre revendiqué par OpenAI', 'pas d’une mesure indépendante', 'ne mesure ni une part de marché de 20 %', 'transfert causal', 'sa réponse n’a pas été accessible'):
                    self.assertIn(text, a['html'])
                self.assertIn('https://www.bigtechnology.com/p/openai-chatgpt-search-is-about-20', [s['url'] for s in a['sources']])
                for residue in ("un basculement d'usage chiffré", "c'est une part qui s'installe", 'la comparaison porte sur le trafic'):
                    self.assertNotIn(residue, a['html'])
                self.assertIn('sans nouvelle validation', a['correction']['note'])


if __name__ == '__main__':
    unittest.main()
