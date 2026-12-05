"""Contrats du parcours de mise à jour : aucun service réel modifié."""
from pathlib import Path
import os
import re
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class MiseAJourTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text()
        self.section = self.guide.split("## 6. ", 1)[1].split("\n## 7. ", 1)[0]
        self.text = " ".join(self.section.split()).replace("**", "")

    def test_selects_installation_before_backup(self):
        for word in ("bonne machine", "même compte", "profil", "MODE=auto", "mêmes fichiers Compose", "contexte Docker", "surcharges", "avant tout téléchargement", "FAIRE_SAUVEGARDE=0"):
            self.assertIn(word, self.text)
        self.assertIn("MODE=classique bash scripts/mise-a-jour.sh", self.section)
        self.assertIn("MODE=docker bash scripts/sauvegarde.sh", self.section)
        self.assertNotIn("MODE=docker bash scripts/mise-a-jour.sh", self.section)
        self.assertNotIn("fait les trois d'un coup", self.section)

    def test_docker_order_and_bash_syntax(self):
        steps = [
            "MODE=docker bash scripts/sauvegarde.sh",
            "docker compose pull openclaw-gateway openclaw-cli",
            "docker compose stop openclaw-gateway",
            "docker compose up -d openclaw-gateway",
            "docker compose ps",
        ]
        positions = [self.section.index(step) for step in steps]
        self.assertEqual(positions, sorted(positions))
        for block in re.findall(r"```bash\n(.*?)```", self.section, re.S):
            result = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("arrêtez-vous à la première erreur", self.text)
        self.assertIn("une seule passerelle", self.text)
        self.assertIn("ne supprimez ni données ni verrous", self.text)

    def test_checks_are_not_update_or_recovery_guarantees(self):
        for word in ("openclaw update status", "openclaw gateway status --require-rpc", "/healthz", "port hôte", "latest", "digest", "pas une réponse du modèle", "code de sortie 0", "journaux bruts", "restauration", "namespace PID", "2026-12-05", "pas une mise à jour Docker testée"):
            self.assertIn(word, self.text)
        for url in ("https://docs.openclaw.ai/install/updating", "https://docs.openclaw.ai/install/docker#upgrading-container-images", "https://docs.openclaw.ai/cli/backup"):
            self.assertIn(url, self.section)
        self.assertNotIn("2026.9.5", self.section)
        self.assertNotIn("openclaw doctor --fix", self.section)

    def test_download_archive_contains_same_guidance(self):
        self.assertIn("### 6.2", self.section)
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode())

if __name__ == "__main__":
    unittest.main()
