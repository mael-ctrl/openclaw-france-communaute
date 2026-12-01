"""Premier essai documentaire : statut, réponse et sécurité restent distincts."""
from pathlib import Path
import os
import re
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))
DOCS = "https://docs.openclaw.ai/"


class KitOpenClawPremierEssaiTest(unittest.TestCase):
    def setUp(self):
        self.raw = (DL / "kit-openclaw/GUIDE.md").read_text()
        self.section = self.raw.split("### 2.4", 1)[1].split("\n---", 1)[0]
        self.text = " ".join(self.section.split())

    def test_statut_et_reponse_ne_sont_pas_des_garanties(self):
        for phrase in ("openclaw --version", "openclaw gateway status --require-rpc", "openclaw dashboard", "code de sortie 0", "pas une réponse du modèle", "pas un audit de sécurité", "pas une installation testée"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.text)
        self.assertNotIn("c’est gagné", self.text)
        self.assertNotIn("c" + chr(39) + "est gagné", self.text)
        commands = re.findall(r"```bash\n(.*?)```", self.section, re.S)
        self.assertTrue(commands)
        for block in commands:
            check = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True, timeout=10)
            self.assertEqual(check.returncode, 0, check.stderr)
            self.assertNotIn("sudo", block)
            self.assertNotIn("--fix", block)

    def test_acces_couts_et_secrets_avant_le_message(self):
        before = self.text.split("Premier message à copier", 1)[0]
        for phrase in ("Avant le premier message", "environnement de test", "permissions techniques", "pas une barrière technique", "plafond", "modèle distant", "section 4", "ne rendez pas le port public"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, before)
        self.assertLess(self.text.index("Avant le premier message"), self.text.index("Premier message à copier"))

    def test_demande_fictive_et_resultat_controlable(self):
        for phrase in ("Données fictives", "mardi à 14 h", "salle Azur", "sans utiliser d’outil", "Ne lis aucun fichier", "n’envoie aucun message", "réponse attendue", "appels d’outils", "ne publiez pas", "2026-12-01"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.text)
        for path in ("start/getting-started", "cli/gateway/query#gateway-status", "gateway/security/hardened-baseline", "tools#configure-access-and-approvals"):
            self.assertIn(DOCS + path, self.section)

    def test_archive_identique_et_sections_voisines_preservees(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(archive.read("GUIDE.md"), self.raw.encode())
            self.assertIn("Premier message à copier", archive.read("GUIDE.md").decode())
        for heading in ("### 2.3", "## 3.", "## 5."):
            self.assertIn(heading, self.raw)


if __name__ == "__main__":
    unittest.main()
