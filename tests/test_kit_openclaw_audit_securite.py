"""Audit : cible explicite, collecte distincte des sondes et des corrections."""
from pathlib import Path
import os
import re
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class AuditSecuriteTest(unittest.TestCase):
    def setUp(self):
        self.security = (DL / "kit-openclaw/securite.md").read_text(encoding="utf-8")
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text(encoding="utf-8")
        self.section = self.security.split("### 11.", 1)[1].split("### 12.", 1)[0]
        self.text = " ".join(self.section.replace("**", "").split())

    def test_cible_et_docker_sans_demarrage_implicite(self):
        for term in ("même compte", "même profil", "configuration", "conteneur déjà démarré", "dossier du kit", "docker compose exec -T openclaw-gateway node dist/index.js security audit"):
            self.assertIn(term, self.text)
        for unsafe in ("docker compose run", "docker compose up", "sudo openclaw", "bilan complet"):
            self.assertNotIn(unsafe, self.section)
        for block in re.findall(r"```bash\n(.*?)```", self.section, re.S):
            result = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_lecture_sondes_et_corrections_distinctes(self):
        for term in ("lecture seule", "--deep", "passerelle active", "plugins", "--fix", "sauvegarde", "permissions", "groupPolicy", "ne renouvelle pas", "ne désactive pas", "ne change pas", "secretDiagnostics"):
            self.assertIn(term, self.text)
        for block in re.findall(r"```bash\n(.*?)```", self.section, re.S):
            for forbidden in ("--fix", "--deep", "--token", "--password", "chmod", "sudo"):
                self.assertNotIn(forbidden, block)

    def test_limites_confidentialite_sources_et_guide(self):
        for term in ("checkId", "suppressedFindings", "masqués", "ne prouve pas", "pare-feu", "secrets", "ne publiez pas", "2026-12-16", "pas un audit réel"):
            self.assertIn(term, self.text)
        for url in ("https://docs.openclaw.ai/cli/security", "https://docs.openclaw.ai/gateway/security/running-the-audit", "https://docs.docker.com/reference/cli/docker/compose/exec/"):
            self.assertIn(url, self.section)
        intro = self.guide.split("## 8. Et maintenant ?", 1)[1].split("### 8.1", 1)[0]
        self.assertIn("point 11", intro)
        self.assertIn("securite.md", intro)
        self.assertIn("sans correction automatique", intro)

    def test_archive_et_fichiers_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("securite.md"), self.security.encode("utf-8"))
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
