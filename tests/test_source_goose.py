"""Flux primaire Goose : configuration et projections publiques cohérentes."""
import json
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
import annexes
import config


class SourceGooseTest(unittest.TestCase):
    def test_source_unique_exportee_et_comptee(self):
        sources = json.loads(config.FICHIER_SOURCES.read_text(encoding="utf-8"))
        url = "https://github.com/aaif-goose/goose/releases.atom"
        expected = {"nom": "Goose (releases et composants, préversions incluses)",
                    "url": url, "langue": "en", "priorite": 3}
        self.assertEqual([s for s in sources if s["url"] == url], [expected])
        self.assertFalse(any(s["url"] == "https://github.com/block/goose/releases.atom"
                             for s in sources))
        self.assertEqual(len({s["url"] for s in sources}), len(sources))
        outlines = ET.fromstring(annexes.sources_opml()).findall(".//outline[@type='rss']")
        self.assertEqual([(e.get("text"), e.get("xmlUrl")) for e in outlines],
                         [(s["nom"], s["url"]) for s in sources])
        self.assertIn(f"<strong>Collecte.</strong> {len(sources)} flux RSS et Atom",
                      annexes.page_transparence([], [], {}, []))


if __name__ == "__main__":
    unittest.main()
