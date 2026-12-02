"""Le résumé Docker ne saute plus la configuration du premier démarrage."""
from pathlib import Path
import os
import re
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))


class KitOpenClawDockerExpressTest(unittest.TestCase):
    def setUp(self):
        self.root = DL / "kit-openclaw"
        self.readme = (self.root / "README.md").read_text()
        self.section = self.readme.split("### 3. Le chemin Docker", 1)[1].split("### 4.", 1)[0]
        self.text = " ".join(self.section.split())
        self.compose = (self.root / "docker-compose.yml").read_text()
        self.header = self.compose.split("services:", 1)[0]

    def test_parcours_ordonne_sans_raccourci_executable(self):
        stages = ("1. **Préparer", "2. **Configurer", "3. **Vérifier", "4. **Démarrer", "5. **Accéder")
        positions = [self.section.index(stage) for stage in stages]
        self.assertEqual(positions, sorted(positions))
        for phrase in ("3.1 à 3.3", "3.4", "3.5", "3.6", "section 4", "openclaw-gateway", "openclaw-cli", "--no-deps --entrypoint node", "allowedOrigins", "127.0.0.1"):
            self.assertIn(phrase, self.text)
        self.assertNotIn("```bash", self.section)
        self.assertNotIn("cp .env.example .env", self.section)
        self.assertNotIn("sudo chown", self.section)
        self.assertIn("[GUIDE.md](GUIDE.md)", self.section)
        self.assertTrue((self.root / "GUIDE.md").is_file())

    def test_limites_acces_et_donnees_existantes_explicites(self):
        for phrase in ("nouvelle installation", "ne remplacez pas", "sauvegarde", "arrêtez-vous", "pas une réponse du modèle", "ne publiez pas", "plafond", "pas une installation Docker testée", "2026-12-02"):
            self.assertIn(phrase, self.text)
        for url in ("https://docs.openclaw.ai/install/docker#manual-flow", "https://docs.docker.com/reference/cli/docker/compose/run/"):
            self.assertIn(url, self.section)
        self.assertNotIn("--allow-unconfigured", self.section)
        self.assertNotIn("--accept-risk", self.section)

    def test_commentaire_compose_renvoie_au_meme_ordre(self):
        for phrase in ("README.md", "GUIDE.md", "3.4", "3.5", "allowedOrigins", "assistant", "avant"):
            self.assertIn(phrase, self.header)
        self.assertLess(self.header.index("3.4"), self.header.index("3.5"))
        self.assertNotIn("docker compose up -d", self.header)
        self.assertNotIn("cp .env.example .env", self.header)
        self.assertIn("network_mode: \"service:openclaw-gateway\"", self.compose)
        self.assertIn("127.0.0.1:${OPENCLAW_GATEWAY_PORT:-18789}:18789", self.compose)

    def test_archive_et_fichiers_publics_coherents(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as archive:
            self.assertIsNone(archive.testzip())
            self.assertNotIn(".env", archive.namelist())
            for name in ("README.md", "docker-compose.yml"):
                self.assertEqual(archive.read(name), (self.root / name).read_bytes())
            self.assertIn("2. **Configurer", archive.read("README.md").decode())


if __name__ == "__main__":
    unittest.main()
