"""Docker : contrôler le backend et les ports, pas appliquer un bloc universel."""
from pathlib import Path
import os
import re
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class DockerParefeuTest(unittest.TestCase):
    def setUp(self):
        self.security = (DL / "kit-openclaw/securite.md").read_text(encoding="utf-8")
        self.section = self.security.split("### 5.", 1)[1].split("### 6.", 1)[0]
        self.text = " ".join(self.section.replace("**", "").replace("`", "").split())

    def test_backend_identifie_sans_bloc_a_appliquer(self):
        for term in ("Docker Engine sur Linux", "bridge", "firewall-backend", "iptables", "nftables", "pas de chaîne DOCKER-USER", "host", "macvlan", "ipvlan"):
            self.assertIn(term, self.text)
        for obsolete in ("à ajouter tel quel", "sudo ufw reload", "-A DOCKER-USER", "nmap -sT -p 1-65535", "La doc officielle fournit le bloc"):
            self.assertNotIn(obsolete, self.section)
        self.assertEqual(re.findall(r"```(?:bash|console)\n(.*?)```", self.section, re.S), [])

    def test_publication_locale_distincte_du_bind_interne(self):
        for term in ("127.0.0.1:${OPENCLAW_GATEWAY_PORT:-18789}:18789", "--bind lan", "conteneur", "hôte", "0.0.0.0", "DNAT", "port interne", "port publié", "28.0.0", "routage direct", "IPv4", "IPv6"):
            self.assertIn(term, self.text)
        compose = (DL / "kit-openclaw/docker-compose.yml").read_text(encoding="utf-8")
        self.assertIn("127.0.0.1:${OPENCLAW_GATEWAY_PORT:-18789}:18789", compose)

    def test_secours_limites_et_sources(self):
        for term in ("console du fournisseur", "retour arrière", "Ne modifiez pas", "connexions sortantes", "autre réseau", "vos propres serveurs", "UDP", "80/443", "aucun pare-feu réel modifié", "2026-12-23"):
            self.assertIn(term, self.text)
        for name in ("packet-filtering-firewalls", "firewall-iptables", "firewall-nftables", "port-publishing"):
            self.assertIn("https://docs.docker.com/engine/network/" + name + "/", self.section)

    def test_archive_et_fichier_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("securite.md"), self.security.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
