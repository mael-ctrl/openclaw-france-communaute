"""La source française primaire est filtrée et exportée sans doublon."""
import json
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
import annexes
import config


class SourceCNILTest(unittest.TestCase):
    def test_source_officielle_filtree_exportee_et_comptee(self):
        sources = json.loads(config.FICHIER_SOURCES.read_text(encoding="utf-8"))
        url = "https://cnil.fr/fr/rss.xml"
        expected = {"nom": "CNIL (actualités, filtre IA)", "url": url,
                    "langue": "fr", "priorite": 4, "filtre_ia": True}
        self.assertEqual([s for s in sources if s["url"] == url], [expected])
        self.assertEqual(len({s["url"] for s in sources}), len(sources))
        outlines = ET.fromstring(annexes.sources_opml()).findall(".//outline[@type='rss']")
        self.assertEqual([(e.get("text"), e.get("xmlUrl")) for e in outlines],
                         [(s["nom"], s["url"]) for s in sources])
        self.assertIn(f"<strong>Collecte.</strong> {len(sources)} flux RSS et Atom",
                      annexes.page_transparence([], [], {}, []))


if __name__ == "__main__":
    unittest.main()
