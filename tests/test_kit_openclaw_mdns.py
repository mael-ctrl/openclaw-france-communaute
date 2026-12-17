"""Découverte locale : minimal ne désactive pas mDNS, off ne ferme pas le réseau."""
from pathlib import Path
import json
import os
import re
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class MdnsTest(unittest.TestCase):
    def setUp(self):
        self.security = (DL / "kit-openclaw/securite.md").read_text(encoding="utf-8")
        self.section = self.security.split("### 8.", 1)[1].split("### 9.", 1)[0]
        self.text = " ".join(self.section.replace("**", "").split())

    def test_minimal_distinct_de_off_et_configuration_valide(self):
        for term in ("minimal", "ne désactive pas", "multicast local", "plugin", "macOS", "Linux"):
            self.assertIn(term, self.text)
        blocks = re.findall(r"```json\n(.*?)```", self.section, re.S)
        self.assertEqual(len(blocks), 1)
        self.assertEqual(json.loads(blocks[0]), {"discovery": {"mdns": {"mode": "off"}}})
        self.assertNotIn("Équivalent en configuration", self.section)

    def test_configuration_et_environnement_cibles_sans_demarrage(self):
        for term in ("même compte", "même profil", "sans remplacer", "donnees/etat/openclaw.json", "OPENCLAW_DISABLE_BONJOUR=1", "processus", "pas dans le JSON", "recréation", "docker compose restart"):
            self.assertIn(term, self.text)
        for forbidden in ("sudo", "docker compose up", "openclaw plugins enable", "OPENCLAW_DISABLE_BONJOUR=0"):
            self.assertNotIn(forbidden, self.section)
        compose = (DL / "kit-openclaw/docker-compose.yml").read_text()
        self.assertIn("OPENCLAW_DISABLE_BONJOUR: ${OPENCLAW_DISABLE_BONJOUR:-}", compose)
        self.assertIn("./donnees/etat:/home/node/.openclaw", compose)

    def test_limites_controles_et_sources(self):
        for term in ("wide-area DNS-SD", "gateway.bind", "pare-feu", "authentification", "même réseau local", "ne prouve pas", "2026-12-17", "aucun réglage actif modifié"):
            self.assertIn(term, self.text)
        for url in ("https://docs.openclaw.ai/gateway/bonjour", "https://docs.openclaw.ai/gateway/security/network-exposure", "https://docs.docker.com/reference/cli/docker/compose/restart/"):
            self.assertIn(url, self.section)

    def test_archive_et_fichier_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("securite.md"), self.security.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
