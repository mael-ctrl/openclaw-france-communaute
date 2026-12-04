"""Contrats documentaires EACCES : aucune permission ni installation modifiée."""
from pathlib import Path
import os
import re
import shlex
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class PermissionsDockerTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text()

    def section(self):
        self.assertIn("### 7.2", self.guide)
        return self.guide.split("### 7.2", 1)[1].split("\n---\n", 1)[0]

    def test_table_routes_to_diagnosis_not_recursive_chown(self):
        row = next(line for line in self.guide.splitlines() if line.startswith("| Docker : erreurs de permission"))
        self.assertIn("section 7.2", row)
        self.assertNotIn("chown", row)
        self.assertNotIn("sudo", row)

    def test_scope_identity_and_limits_are_explicit(self):
        text = " ".join(self.section().split()).replace("**", "")
        for item in ("bonne machine", "mêmes fichiers Compose", "UID", "GID", "1000", "rootless", "Docker Desktop", "liens symboliques", "lecture seule", "sauvegarde", "chmod 777", "ne modifiez pas", "journaux bruts", "2026-12-04", "pas une réparation Docker testée"):
            self.assertIn(item, text)
        for source, target in (("donnees/etat", "/home/node/.openclaw"), ("donnees/secrets-auth", "/home/node/.config/openclaw"), ("sauvegardes", "/home/node/sauvegardes")):
            self.assertIn(f"`{source}` → `{target}`", self.section())
        self.assertIn("https://docs.openclaw.ai/install/docker/compose-operations#permissions-and-eacces", text)
        self.assertIn("https://docs.docker.com/engine/storage/bind-mounts/", text)

    def test_diagnostic_commands_do_not_mutate_permissions(self):
        section = self.section()
        blocks = re.findall(r"```bash\n(.*?)```", section, re.S)
        commands = [shlex.split(line) for block in blocks for line in block.splitlines() if line.strip()]
        self.assertEqual(commands, [
            ["pwd", "-P"],
            ["ls", "-ldn", "donnees", "donnees/etat", "donnees/secrets-auth", "sauvegardes"],
            ["docker", "compose", "ps", "-a", "-q", "openclaw-gateway"],
            ["docker", "inspect", "--format", "{{json .Mounts}}", "ID_DU_CONTENEUR"],
            ["docker", "compose", "exec", "-T", "openclaw-gateway", "id"],
        ])
        for block in blocks:
            result = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("déjà en cours", section)
        self.assertIn("ID_DU_CONTENEUR", section)
        self.assertIn("ne le copiez pas tel quel", section)

    def test_download_archive_contains_same_guidance(self):
        self.section()
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode())

if __name__ == "__main__":
    unittest.main()
