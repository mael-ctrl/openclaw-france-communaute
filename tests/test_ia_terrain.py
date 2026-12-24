import json, sys, unittest
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'engine'))
import construction as site


class Terrain(unittest.TestCase):
    def test_sobriete(self):
        workflow = (ROOT / '.github/workflows/maj.yml').read_text()
        self.assertNotIn('schedule:', workflow)
        self.assertIn('workflow_dispatch:', workflow)
        self.assertNotIn('toutes les 30 min', site.page_accueil([], [], {}, []).lower())
        self.assertNotIn('un article par jour', site.page_articles([]))

    def test_guide_terrain(self):
        root = ROOT / 'sites/openclaw-france'
        path = '/guides/agent-ia-immobilier-suivi-visite/'
        self.assertIn(path, (root / 'index.html').read_text())
        self.assertIn('https://openclaw-france.fr' + path, (root / 'sitemap.xml').read_text())
        page = (root / path.strip('/') / 'index.html').read_text()
        self.assertIn('/recrutement/', page)
        self.assertIn('utm_source=openclaw-france', page)
        self.assertIn('https://www.vendezvotrebien.com/contact/?utm_source=openclaw-france', page)
        self.assertIn('agent IA personnalisé', page)
        self.assertEqual(page.count('<h1'), 1)

    def test_pratique_pas_une_depeche(self):
        slug = 'vendre-son-bien-retours-de-visite-ia'
        fiche = ROOT / 'data/articles' / (slug + '.json')
        self.assertTrue(fiche.exists())
        a = json.loads(fiche.read_text())
        page = site.page_article(a, [])
        self.assertIn('utm_source=communaute-ia', page)
        self.assertIn('https://www.vendezvotrebien.com/contact/?utm_source=communaute-ia', page)
        self.assertIn('acheter.html', page)
        self.assertIn('#estimation', page)
        self.assertNotIn('NewsArticle', page)
        self.assertNotIn('Assemblé automatiquement', page)
        self.assertIn(slug, site.page_articles([a]))
        self.assertIn(slug, site.page_accueil([], [a], {}, []))
        self.assertIn(slug, site.feed_xml([], [a]))
        a['date'] = site.datetime.now(site.timezone.utc).isoformat()
        self.assertNotIn(slug, site.news_sitemap_xml([a], []))
        self.assertIn(slug, site.sitemap_xml(['/articles/' + slug + '/'], {}))
        ET.fromstring(site.feed_xml([], [a]))
