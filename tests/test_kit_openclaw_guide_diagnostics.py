"""Le guide distingue diagnostic Docker, délai par sonde et succès effectif."""
from pathlib import Path
import os
import re
import subprocess
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class GuideDiagnosticsTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text()
        self.section = self.guide.split("### 6.3 ", 1)[1].split("\n---", 1)[0]
        self.text = " ".join(self.section.replace("**", "").split())
        self.script = (DL / "kit-openclaw/scripts/mise-a-jour.sh").read_text()

    def test_sonde_manuelle_bornee_comme_le_script(self):
        command = "curl -fsS --connect-timeout 2 --max-time 5 http://127.0.0.1:18789/healthz"
        self.assertIn(command, self.section)
        self.assertIn("--connect-timeout 2 --max-time 5", self.script)
        for block in re.findall(r"```bash\n(.*?)```", self.section, re.S):
            result = subprocess.run(["bash", "-n"], input=block, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
        for text in ("par sonde", "2 secondes", "5 secondes", "pas la durée totale", "port hôte", "contexte Docker distant"):
            self.assertIn(text, self.text)

    def test_sortie_non_nulle_et_classique_distingues(self):
        for text in ("docker compose ps", "12 tentatives", "code de sortie non nul", "mode classique", "non bloquants", "confirmation refusée", "code 0"):
            self.assertIn(text, self.text)
        self.assertNotIn("Les diagnostics finaux restent indicatifs", self.text)
        self.assertIn("while [ \"$i\" -le 12 ]", self.script)
        self.assertGreater(self.script.index("ok \"Mise à jour terminée.\""), self.script.index("if [ \"$sante\" -eq 1 ]"))

    def test_echec_sans_retour_arriere_automatique_et_sources(self):
        for text in ("pas un retour arrière automatique", "déjà remplacé", "Ne relancez pas", "pas une réponse du modèle", "readiness", "journaux bruts", "2026-12-09", "pas une mise à jour Docker testée"):
            self.assertIn(text, self.text)
        for url in ("https://docs.openclaw.ai/gateway/health", "https://curl.se/docs/manpage.html#--connect-timeout", "https://curl.se/docs/manpage.html#--max-time"):
            self.assertIn(url, self.section)

    def test_guide_distribue_identique(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode())

if __name__ == "__main__":
    unittest.main()
