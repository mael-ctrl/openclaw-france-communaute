"""L'image de partage générique a une URL immuable, sans changer le dessin."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))
import config
import construction


class Metas(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.values = {}
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "meta":
            a = dict(attrs)
            self.values.setdefault(a.get("property") or a.get("name"), []).append(a.get("content"))


class OgVersionneeTests(unittest.TestCase):
    def test_partage_generique_utilise_sha256_des_octets(self):
        data = (config.DOSSIER_ASSETS / "og-crabe.png").read_bytes()
        url = config.URL_SITE + "/assets/versionnes/og-crabe." + hashlib.sha256(data).hexdigest() + ".png"
        html = construction.page("Titre", "Description", "<p>Témoin.</p>", "/test/")
        meta = Metas(html).values
        self.assertEqual(meta["og:image"], [url])
        self.assertEqual(meta["twitter:image"], [url])
        self.assertEqual(meta["og:image:type"], ["image/png"])
        self.assertEqual(meta["og:image:width"], ["1200"])
        self.assertEqual(meta["og:image:height"], ["630"])
        self.assertEqual(meta["twitter:image:alt"], meta["og:image:alt"])
        self.assertNotIn("/assets/og-crabe.png", html)


    def test_cache_annuel_reserve_au_png_generique_versionne(self):
        import re
        texte = (ROOT / "assets/versionnes/.htaccess").read_text()
        motif = re.search(r'<FilesMatch "([^"]+)">', texte).group(1)
        self.assertIsNotNone(re.fullmatch(motif, "og-crabe." + "a" * 64 + ".png"))
        for nom in ("og-crabe.png", "og-crabe." + "A" * 64 + ".png",
                    "og-crabe." + "a" * 63 + ".png", "og-crabe." + "a" * 64 + ".jpg",
                    "autre." + "a" * 64 + ".png", "og-crabe." + "a" * 64 + ".png.bak"):
            self.assertIsNone(re.fullmatch(motif, nom), nom)


    def test_couverture_editoriale_prioritaire_et_metas_intactes(self):
        couverture = {"path": "/assets/couvertures/" + "b" * 64 + ".jpg",
                      "type": "image/jpeg", "width": 1280, "height": 720, "alt": "Illustration du sujet"}
        meta = Metas(construction.page("Titre", "Description", "Texte", "/test/", couverture=couverture)).values
        self.assertEqual(meta["og:image"], [config.URL_SITE + couverture["path"]])
        self.assertEqual(meta["twitter:image"], meta["og:image"])
        self.assertEqual(meta["og:image:type"], ["image/jpeg"])
        self.assertEqual(meta["og:image:width"], ["1280"])
        self.assertEqual(meta["og:image:height"], ["720"])

    def test_copie_exacte_reproductible_et_original_preserve(self):
        import assets_versionnes
        import tempfile
        from unittest.mock import patch
        data = (config.DOSSIER_ASSETS / "og-crabe.png").read_bytes()
        original_stat = (config.DOSSIER_ASSETS / "og-crabe.png").stat().st_mtime_ns
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            breves = root / "breves.json"
            breves.write_text("[]")
            signatures = []
            for i in range(2):
                sortie = root / str(i)
                with patch.object(config, "DOSSIER_SORTIE", sortie), \
                        patch.object(config, "FICHIER_BREVES", breves), \
                        patch.object(config, "DOSSIER_ARTICLES", root / "absent"):
                    construction.construire()
                copie = sortie / assets_versionnes.url("og-crabe.png").lstrip("/")
                self.assertEqual(copie.read_bytes(), data)
                self.assertEqual((sortie / "assets/og-crabe.png").read_bytes(), data)
                self.assertEqual(copie.stat().st_mtime, assets_versionnes.MTIME)
                self.assertNotIn("/assets/versionnes/", (sortie / "sitemap.xml").read_text())
                podcast = (sortie / "podcast/index.html").read_text()
                self.assertNotIn("<script", podcast)
                self.assertNotIn("<iframe", podcast)
                signatures.append((hashlib.sha256(copie.read_bytes()).hexdigest(), copie.stat().st_mtime_ns))
            self.assertEqual(signatures[0], signatures[1])
        self.assertEqual((config.DOSSIER_ASSETS / "og-crabe.png").stat().st_mtime_ns, original_stat)

    def test_changement_des_octets_change_url(self):
        import assets_versionnes
        import tempfile
        from unittest.mock import patch
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp, patch.object(config, "DOSSIER_ASSETS", Path(tmp)):
            source = Path(tmp) / "og-crabe.png"
            urls = []
            for color in ("white", "black"):
                Image.new("RGB", (1200, 630), color).save(source)
                url = assets_versionnes.url("og-crabe.png")
                self.assertIn(hashlib.sha256(source.read_bytes()).hexdigest(), url)
                urls.append(url)
            self.assertNotEqual(urls[0], urls[1])

    def test_source_absente_et_lien_symbolique_refuses(self):
        import assets_versionnes
        import tempfile
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp, patch.object(config, "DOSSIER_ASSETS", Path(tmp)):
            with self.assertRaises(FileNotFoundError):
                assets_versionnes.url("og-crabe.png")
            (Path(tmp) / "og-crabe.png").symlink_to(ROOT / "assets/og-crabe.png")
            with self.assertRaises(ValueError):
                assets_versionnes.url("og-crabe.png")


if __name__ == "__main__":
    unittest.main()
