"""Port occupé : identifier le service et distinguer ports hôte/conteneur."""
from pathlib import Path
import os
import re
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class PortDepannageTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text(encoding="utf-8")

    def section(self):
        self.assertIn("### 7.4 Port occupé", self.guide)
        return self.guide.split("### 7.4 Port occupé", 1)[1].split("### 7.5", 1)[0].split("## 8.", 1)[0]

    def test_tableau_identifie_avant_de_changer(self):
        rows = [line for line in self.guide.splitlines() if line.startswith("| Le port 18789 est occupé |")]
        self.assertEqual(len(rows), 1)
        for term in ("Identifiez", "avant", "section 7.4"):
            self.assertIn(term, rows[0])
        self.assertNotIn("Changez `OPENCLAW_GATEWAY_PORT`", rows[0])

    def test_commandes_diagnostic_sans_arret(self):
        blocks = re.findall(r"```bash\n(.*?)```", self.section(), re.S)
        self.assertEqual(len(blocks), 3)
        commands = []
        for block in blocks:
            run = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            commands.extend(line for line in block.splitlines() if line.strip())
        self.assertEqual(commands, ["openclaw gateway status", "lsof -nP -iTCP:18789 -sTCP:LISTEN", "docker compose ps --all", "docker compose port openclaw-gateway 18789"])
        for command in commands:
            self.assertNotRegex(command, r"\b(kill|stop|restart|install|sudo|up|rm)\b|--force")

    def test_mapping_contexte_et_limites(self):
        section = self.section()
        text = " ".join(section.replace("**", "").split())
        for term in ("même compte", "même profil", "macOS/Linux", "mêmes fichiers Compose", "même contexte", "hôte du moteur", "port publié sur l’hôte", "port interne reste 18789", "127.0.0.1", "sauvegarde", "ne prouve pas", "--force", "ne publiez pas", "2026-12-12", "pas une résolution de conflit testée"):
            self.assertIn(term, text)
        for url in ("https://docs.openclaw.ai/cli/gateway/query", "https://docs.openclaw.ai/cli/gateway/running", "https://docs.docker.com/reference/cli/docker/compose/port/"):
            self.assertIn(url, section)
        compose = (DL / "kit-openclaw/docker-compose.yml").read_text()
        self.assertIn("127.0.0.1:${OPENCLAW_GATEWAY_PORT:-18789}:18789", compose)
        self.assertIn("OPENCLAW_GATEWAY_PORT: \"18789\"", compose)
        self.assertIn("OPENCLAW_GATEWAY_PORT", text)
        self.assertIn("gateway.port", text)

    def test_archive_et_guide_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
