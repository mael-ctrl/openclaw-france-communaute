"""UFW : préparer les accès avant activation, sans ouvrir de ports par défaut."""
from pathlib import Path
import os
import re
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class UfwTest(unittest.TestCase):
    def setUp(self):
        self.security = (DL / "kit-openclaw/securite.md").read_text(encoding="utf-8")
        self.section = self.security.split("### 4.", 1)[1].split("### 5.", 1)[0]
        self.text = " ".join(self.section.replace("**", "").split())

    def test_secours_et_port_reel_avant_activation(self):
        for term in ("console du fournisseur", "indépendant de SSH", "point 6", "port SSH réel", "pas forcément 22", "session ouverte", "couper", "seconde connexion", "sans multiplexage"):
            self.assertIn(term, self.text)
        self.assertLess(self.text.index("console du fournisseur"), self.text.index("Activer seulement"))
        for forbidden in ("sudo ufw allow 22/tcp", "sudo ufw allow 80/tcp", "sudo ufw allow 443/tcp", "sudo ufw enable", "sudo ufw default", "sudo apt install"):
            self.assertNotIn(forbidden, self.section)

    def test_commandes_de_lecture_uniquement_et_simulation_distincte(self):
        blocks = re.findall(r"```bash\n(.*?)```", self.section, re.S)
        commands = [line.strip() for block in blocks for line in block.splitlines() if line.strip()]
        self.assertEqual(commands, ["sudo ufw status verbose", "sudo ufw status numbered"])
        for term in ("--dry-run", "ne les applique pas", "ne prouve pas", "déjà actif", "retour arrière", "ne réinitialisez pas"):
            self.assertIn(term, self.text)

    def test_ports_ipv6_docker_et_limites_sources(self):
        for term in ("80/443", "uniquement", "18789", "IPv4", "IPv6", "pare-feu du fournisseur", "Docker", "depuis un autre réseau", "2026-12-18", "aucun pare-feu réel modifié"):
            self.assertIn(term, self.text)
        for url in ("https://documentation.ubuntu.com/server/how-to/security/firewalls/", "https://manpages.ubuntu.com/manpages/noble/en/man8/ufw.8.html", "https://docs.docker.com/engine/network/packet-filtering-firewalls/"):
            self.assertIn(url, self.section)

    def test_archive_et_fichier_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("securite.md"), self.security.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
