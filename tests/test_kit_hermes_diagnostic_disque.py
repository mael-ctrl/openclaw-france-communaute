"""Diagnostic disque : périmètre documentaire et commandes sur un dossier fictif."""
from pathlib import Path
import os
import re
import shutil
import subprocess
import tempfile
import unittest
import zipfile

DL = Path(os.environ.get("KIT_HERMES_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))
DOCS = "https://hermes-agent.nousresearch.com/docs/"

class KitHermesDiagnosticDisqueTest(unittest.TestCase):
    def setUp(self):
        self.raw = (DL / "kit-hermes/demarrage.md").read_text()
        self.block = self.raw.split("### 2.", 1)[1].split("### 3.", 1)[0]
        self.section = " ".join(self.block.replace("\n> ", " ").replace("**", "").split())

    def test_perimetre_et_absence_de_nettoyage(self):
        for phrase in ("sans secrets", "hermes tools", "permissions techniques", "terminal", "modèle distant", "Remplacez", "[chemin exact]", "sans suppression", "sans déplacement", "sans installation", "sans sudo", "Ne lis pas le contenu", "liens symboliques", "accord explicite", "30 secondes", "cinq sous-dossiers"):
            with self.subTest(phrase=phrase): self.assertTrue(phrase in self.section, phrase)
        self.assertNotIn("vous n’avez rien à taper", self.section)

    def test_mesures_partielles_et_limites(self):
        for phrase in ("volume", "blocs", "instant donné", "ne mesure pas", "taille apparente", "non mesuré", "pas zéro", "code de sortie", "erreurs", "pas un audit", "WSL", "Windows natif", "conteneur", "cache", "droits", "confine"):
            with self.subTest(phrase=phrase): self.assertTrue(phrase in self.section, phrase)

    @unittest.skipUnless(shutil.which("df") and shutil.which("du"), "Commandes Unix df/du absentes")
    def test_commandes_sur_dossier_fictif_sans_modifier_les_fichiers(self):
        commands = re.findall(r"```bash\n(.*?)```", self.block, re.S)
        self.assertEqual(len(commands), 1)
        expected = ['df -h "./dossier-test"', 'du -sk "./dossier-test"']
        self.assertEqual(commands[0].strip().splitlines(), expected)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "dossier-test"
            folder.mkdir()
            data = {"exemple.txt": b"contenu fictif\n", "second.bin": b"x" * 8192}
            for name, content in data.items(): (folder/name).write_bytes(content)
            env = dict(os.environ, LC_ALL="C")
            df = subprocess.run(["df", "-h", "./dossier-test"], cwd=root, capture_output=True, text=True, timeout=30, env=env)
            du = subprocess.run(["du", "-sk", "./dossier-test"], cwd=root, capture_output=True, text=True, timeout=30, env=env)
            self.assertEqual(df.returncode, 0, df.stderr)
            self.assertGreaterEqual(len(df.stdout.strip().splitlines()), 2)
            self.assertEqual(du.returncode, 0, du.stderr)
            self.assertRegex(du.stdout.strip(), r"^\d+\s+\./dossier-test$")
            self.assertEqual({p.name: p.read_bytes() for p in folder.iterdir()}, data)

    def test_sources_datees_et_archive_exacte(self):
        self.assertIn("2026-11-29", self.section)
        for path in ("user-guide/features/tools#using-toolsets", "user-guide/security#file-write-safety", "user-guide/security#terminal-backend-security-comparison"):
            self.assertIn(DOCS + path, self.section)
        with zipfile.ZipFile(DL / "kit-hermes.zip") as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(archive.read("demarrage.md"), self.raw.encode())

if __name__ == "__main__":
    unittest.main()
