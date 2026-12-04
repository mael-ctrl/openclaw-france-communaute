"""Contrats documentaires : aucun appareil approuvé ni commande OpenClaw exécutée."""
from pathlib import Path
import os
import re
import shlex
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class AppairageTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text()

    def section(self):
        self.assertIn("### 7.1", self.guide)
        return self.guide.split("### 7.1", 1)[1].split("\n---\n", 1)[0]

    def test_decision_is_scoped_and_verified(self):
        text = " ".join(self.section().split()).replace("**", "")
        for item in ("unauthorized", "pairing required", "identifiant de demande", "pas l’identifiant de l’appareil", "rôles", "scopes", "juste avant", "ID_DE_DEMANDE", "ne l’approuvez pas", "relancez la liste", "ni une réponse du modèle", "2026-12-04", "pas un test d’appairage réel"):
            self.assertIn(item, text)
        self.assertIn("section 7.1", self.guide.split("### 7.1", 1)[0])

    def test_complete_commands_without_secret_or_bulk_approval(self):
        section = self.section()
        commands = [shlex.split(line) for block in re.findall(r"```bash\n(.*?)```", section, re.S) for line in block.splitlines() if line.strip()]
        self.assertEqual(commands, [
            ["openclaw", "devices", "list"],
            ["docker", "compose", "run", "--rm", "openclaw-cli", "devices", "list"],
            ["openclaw", "devices", "approve", "ID_DE_DEMANDE"],
            ["docker", "compose", "run", "--rm", "openclaw-cli", "devices", "approve", "ID_DE_DEMANDE"],
        ])
        self.assertNotIn("--latest", section)
        self.assertNotIn("--token", section)
        self.assertNotIn("devices clear", section)
        self.assertIn("https://docs.openclaw.ai/cli/devices", section)

    def test_archive_matches_guide_and_is_valid(self):
        self.section()
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode())

if __name__ == "__main__":
    unittest.main()
