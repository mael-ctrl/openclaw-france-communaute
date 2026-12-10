"""Le dépannage sépare collecte de diagnostics et lancement de réparation."""
from pathlib import Path
import os
import re
import shlex
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class TriageConfidentialiteTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text()
        self.section = self.guide.split("## 7. Dépannage de base", 1)[1].split("### 7.1", 1)[0]
        self.text = " ".join(self.section.replace("**", "").split())

    def test_commandes_de_collecte_ne_lancent_pas_agent(self):
        commands = []
        for block in re.findall(r"```bash\n(.*?)```", self.section, re.S):
            syntax = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(syntax.returncode, 0, syntax.stderr)
            commands.extend(shlex.split(line, comments=True) for line in block.splitlines() if line.strip())
        triage = [c for c in commands if c[:2] == ["openclaw", "triage"]]
        self.assertEqual(triage, [["openclaw", "triage", "--non-interactive"]])
        self.assertIn("--json", self.section)
        self.assertIn("ne retirez pas", self.text.lower())

    def test_lancement_interactif_et_fournisseur_sont_explicites(self):
        for term in ("sans confirmation de lancement", "agent de code", "permissions existantes", "modifier des fichiers", "fournisseur distant", "coûts", "installation classique", "même profil", "Docker"):
            self.assertIn(term, self.text)
        self.assertNotIn("ne quitte pas votre machine sans votre accord", self.text)
        self.assertNotIn("prépare un résumé propre", self.text)

    def test_artefacts_a_relire_et_limites_documentees(self):
        for term in ("logs/support/", "chemins absolus", "Relisez", "ne publiez pas", "journaux bruts", "ne prouve pas", "2026-12-10", "pas un test de réparation réel"):
            self.assertIn(term, self.text)
        self.assertIn("https://docs.openclaw.ai/cli/triage", self.section)
        self.assertIn("sans lancer", self.text)
        self.assertIn("écrit", self.text)

    def test_archive_et_guide_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode())

if __name__ == "__main__":
    unittest.main()
