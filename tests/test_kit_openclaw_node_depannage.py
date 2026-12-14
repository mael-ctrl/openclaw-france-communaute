"""Dépannage Node : identifier le runtime, pas réinstaller sans diagnostic."""
from pathlib import Path
import os
import re
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class NodeDepannageTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text(encoding="utf-8")

    def section(self):
        self.assertIn("### 7.3 Node.js", self.guide)
        return self.guide.split("### 7.3 Node.js", 1)[1].split("### 7.4", 1)[0].split("## 8.", 1)[0]

    def test_tableau_ne_prescrit_pas_reinstallation(self):
        rows = [line for line in self.guide.splitlines() if line.startswith("| Node.js trop ancien |")]
        self.assertEqual(len(rows), 1)
        for term in ("runtime", "section 7.3", "service", "Docker"):
            self.assertIn(term, rows[0])
        self.assertNotIn("bash scripts/install.sh", rows[0])
        self.assertNotIn("il met Node à jour", rows[0])

    def test_commandes_bornees_sans_installation(self):
        section = self.section()
        blocks = re.findall(r"```bash\n(.*?)```", section, re.S)
        self.assertEqual(len(blocks), 2)
        commands = []
        for block in blocks:
            run = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            commands.extend(line for line in block.splitlines() if line.strip())
        self.assertEqual(commands, ["node -v", "node -p process.execPath", "docker compose exec -T openclaw-gateway node -v"])
        for command in commands:
            self.assertNotRegex(command, r"\b(install|update|restart|sudo|up|rm)\b|--fix|--force")

    def test_contextes_sources_et_limites(self):
        section = self.section()
        text = " ".join(section.replace("**", "").split())
        for term in ("même compte", "macOS/Linux", "service", "Node de votre terminal", "déjà démarrée", "mêmes fichiers Compose", "hôte", "SQLite", "sauvegarde", "installe aussi OpenClaw", "onboarding", "ne prouve pas", "2026-12-11", "pas une mise à niveau Node testée"):
            self.assertIn(term, text)
        for url in ("https://docs.openclaw.ai/install/node", "https://docs.openclaw.ai/install/docker", "https://docs.openclaw.ai/install"):
            self.assertIn(url, section)
        self.assertIn("Ne lancez pas", text)
        self.assertIn("ne publiez pas", text)

    def test_archive_et_guide_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
