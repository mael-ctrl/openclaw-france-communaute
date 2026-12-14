"""Absence de réponse : isoler le modèle, sans changer les accès à l’aveugle."""
from pathlib import Path
import os
import re
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class ModeleDepannageTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text(encoding="utf-8")

    def section(self):
        self.assertIn("### 7.5 Aucune réponse", self.guide)
        return self.guide.split("### 7.5 Aucune réponse", 1)[1].split("## 8.", 1)[0]

    def test_tableau_ne_prescrit_pas_changement_de_cle(self):
        rows = [line for line in self.guide.splitlines() if line.startswith("| L") and "IA ne répond pas |" in line]
        self.assertEqual(len(rows), 1)
        for term in ("passerelle", "fournisseur", "messagerie", "section 7.5"):
            self.assertIn(term, rows[0])
        self.assertNotIn("openclaw configure", rows[0])
        self.assertNotIn("`.env`", rows[0])

    def test_commandes_ciblees_sans_sonde_ni_modification(self):
        blocks = re.findall(r"```bash\n(.*?)```", self.section(), re.S)
        self.assertEqual(len(blocks), 2)
        commands = []
        for block in blocks:
            result = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            commands.extend(line for line in block.splitlines() if line.strip())
        self.assertEqual(commands, [
            "openclaw models status --agent \"ID_AGENT\"",
            "docker compose exec -T openclaw-gateway node dist/index.js models status --agent \"ID_AGENT\"",
        ])
        for command in commands:
            self.assertNotRegex(command, r"--probe|--fix|--force|\b(stop|restart|install|sudo|up|rm|login|set)\b")

    def test_distingue_etat_appel_et_livraison(self):
        section = self.section()
        text = " ".join(section.replace("**", "").split())
        for term in ("même compte", "même profil", "ID_AGENT", "ne le copiez pas tel quel", "déjà démarrée", "mêmes fichiers Compose", "même contexte", "même projet", "pas un test d’appel au modèle", "résoudre des secrets", "--probe", "facturables", "verrous", "réglage propre à la conversation", "/model status", "indeterminate", "429", "403", "facturation", "liste d’autorisation", "sauvegarde", "ne publiez pas", "pas une réparation testée", "2026-12-14"):
            self.assertIn(term, text)
        for url in ("https://docs.openclaw.ai/cli/models", "https://docs.openclaw.ai/gateway/troubleshooting/skills-and-model-providers", "https://docs.openclaw.ai/gateway/troubleshooting/agent-replies-and-control-ui"):
            self.assertIn(url, section)
        self.assertIn("node", (DL / "kit-openclaw/docker-compose.yml").read_text())

    def test_archive_et_guide_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
