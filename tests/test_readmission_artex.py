"""Réintégration d'une route historique, pas première publication ni audit logiciel."""
import copy
import html
import json
from pathlib import Path
import re
import sys
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'engine'))
import construction


class ReadmissionArtex(unittest.TestCase):
    def setUp(self):
        self.old = json.loads((ROOT / 'tests/fixtures/readmission-artex-identite.json').read_text())

    def article(self):
        p = ROOT / self.old['path']
        self.assertTrue(p.is_file(), 'La route historique corrigée manque au catalogue')
        return json.loads(p.read_text())

    def test_identite_historique_et_sources_preservees(self):
        a = self.article()
        for k in ('slug', 'pivot', 'date', 'tags', 'gen'):
            self.assertEqual(a[k], self.old[k])
        self.assertEqual(a['sources'][:len(self.old['sources'])], self.old['sources'])
        urls = [s['url'] for s in a['sources']]
        for u in ('https://www.ic3.gov/CSA/2026/261113.pdf', 'https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities', 'https://nginx.org/en/security_advisories.html'):
            self.assertIn(u, urls)
        self.assertEqual(len(urls), len(set(urls)))

    def test_note_visible_sans_promesse_de_validation_humaine(self):
        a = self.article()
        self.assertEqual(a['correction']['original_sha256'], self.old['sha256'])
        self.assertIn('IA', a['correction']['preparation'])
        self.assertNotIn('non publiée', a['correction']['preparation'])
        self.assertIn('7 décembre 2026', a['correction']['note'])
        page = construction.page_article(a, [])
        self.assertIn('id="correction-editoriale"', page)
        self.assertIn(html.escape(a['correction']['note'], quote=True), page)
        self.assertIn('non audités ni testés', a['correction']['note'])

    def test_ancres_canonique_sommaire_et_non_mutation(self):
        a = self.article()
        before = copy.deepcopy(a)
        page = construction.page_article(a, [a])
        self.assertEqual(a, before)
        self.assertIn('rel="canonical" href="https://communaute-ia.fr/articles/' + a['slug'] + '/"', page)
        self.assertIn('<details class="sommaire-article">', page)
        for anchor in self.old['anchors']:
            self.assertIn('id="' + anchor + '"', page)
            self.assertIn('href="#' + anchor + '"', page)
        ids = re.findall(r'\bid="([^"]+)"', page)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertNotIn('"dateModified"', page)
        self.assertNotIn('"datePublished"', page)

    def test_portee_des_cinq_sujets_et_synthese(self):
        a = self.article()
        for text in ('certaines intrusions', 'tentatives de connexion vers plus de 2 250 tenants', 'pas un nombre de compromissions réussies', 'responsable européen anonyme', 'pas un rapport technique public', 'CVE-2026-123007', 'CVE-2026-123633', 'près de six ans', 'HTTP/2 activé', 'ne compte pas les sites effectivement vulnérables', 'non vérifié ici', 'facultatives', 'Aucun pilote', 'non un recomptage indépendant', 'ni une accélération uniforme'):
            self.assertIn(text, a['html'])
        self.assertIn('sources rapportent', a['titre'])
        self.assertNotIn('deux failles cachées depuis onze ans', a['titre'])

    def test_date_de_correction_ne_rajeunissant_pas_news(self):
        a = self.article()
        class Clock(datetime):
            @classmethod
            def now(cls, tz=None):
                return cls(2026, 12, 7, 12, 0, tzinfo=timezone.utc)
        with patch.object(construction, 'datetime', Clock):
            news = construction.news_sitemap_xml([a], [])
        self.assertNotIn(a['slug'], news)

    def test_les_autres_readmissions_restent_exclues(self):
        self.article()
        self.assertFalse((ROOT / 'data/articles/chatgpt-pese-desormais-20-du-volume-de-recherche-de-google-18d0d2.json').exists())


if __name__ == '__main__':
    unittest.main()
