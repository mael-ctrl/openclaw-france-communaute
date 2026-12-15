"""Telegram : configuration, accès DM et réception sont trois étapes distinctes."""
from pathlib import Path
import os
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

class TelegramGuideTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / "kit-openclaw/GUIDE.md").read_text(encoding="utf-8")
        self.section = self.guide.split("## 8. Et maintenant ?", 1)[1].split("## 9.", 1)[0]
        self.text = " ".join(self.section.replace("**", "").split())

    def test_un_jeton_ne_suffit_pas(self):
        self.assertNotIn("un simple jeton de bot", self.section)
        for term in ("### 8.1 Telegram", "bonne installation", "même compte", "même profil", "Docker", "sauvegarde", "@BotFather", "tokenFile", "botToken", "TELEGRAM_BOT_TOKEN", "compte par défaut", "long polling", "port public", "webhook"):
            self.assertIn(term, self.text)
        self.assertNotIn("openclaw channels login telegram", self.section)

    def test_autorisation_ciblee_et_pas_administrateur(self):
        for term in ("dmPolicy", "pairing", "groupPolicy", "disabled", "identifiant numérique", "une heure", "Settings → Channels → DM access requests", "Approve", "propriétaire", "groupes", "liste d’autorisation", "ne réapprouvez pas", "appairage des appareils"):
            self.assertIn(term, self.text)
        for unsafe in ("--owner", "--notify", "allowFrom: [\"*\"]", "openclaw devices approve", "openclaw pairing approve", "--token"):
            self.assertNotIn(unsafe, self.section)

    def test_reception_couts_confidentialite_et_sources(self):
        for term in ("ne prouve pas", "réception", "sans données sensibles", "Telegram", "fournisseur", "facturable", "outils", "ne publiez pas", "2026-12-15", "pas un test de connexion réel", "section 7.5"):
            self.assertIn(term, self.text)
        for suffix in ("channels/telegram/setup", "channels/telegram/access-control", "channels/pairing", "cli/pairing"):
            self.assertIn("https://docs.openclaw.ai/" + suffix, self.section)

    def test_archive_et_guide_identiques(self):
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("GUIDE.md"), self.guide.encode("utf-8"))

if __name__ == "__main__":
    unittest.main()
