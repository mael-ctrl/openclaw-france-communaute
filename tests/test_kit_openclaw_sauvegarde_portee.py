"""Contrat documentaire : capture, vérification et restauration distinctes.
Aucun script du kit ni OpenClaw exécuté ; pas de sauvegarde utilisateur.
"""
from pathlib import Path
import hashlib
import os
import unittest
import zipfile

DL = Path(os.environ.get('KIT_OPENCLAW_DL', Path(__file__).resolve().parents[1] / 'sites/openclaw-france/dl'))

def flat(text):
    return ' '.join(text.replace('**', '').replace('`', '').split())

class SauvegardePorteeTest(unittest.TestCase):
    def test_capture_verification_et_restauration_ne_sont_pas_confondus(self):
        guide = (DL/'kit-openclaw/GUIDE.md').read_text()
        section = flat(guide.split('## 5.', 1)[1].split('## 6.', 1)[0])
        for term in ('même compte', 'profil', 'OPENCLAW_STATE_DIR', 'OPENCLAW_CONFIG_PATH',
                     'même contexte Docker', 'mêmes fichiers Compose', 'capture locale',
                     'pas un essai de restauration', 'manifest.json', 'secrets',
                     'sans chiffrement', 'PostgreSQL', 'activation', '2026-12-17'):
            self.assertIn(term, section)
        self.assertIn('références', section)
        self.assertIn('hors réseau', section)
        self.assertNotIn('sécurisé, sauvegardé', guide.split('## 1.', 1)[0])
        checklist = flat((DL/'kit-openclaw/securite.md').read_text().split('### 12.', 1)[1].split('---', 1)[0])
        for term in ('section 5', '~/Backups/openclaw', 'sauvegardes/', 'MODE=classique',
                     'MODE=docker', 'secrets', '--verify', 'pas une restauration',
                     'environnement isolé', 'version', '2026-12-17'):
            self.assertIn(term, checklist)
        self.assertNotIn('volontairement manuelle', checklist)
        self.assertNotIn('puis copiez le dossier', checklist)
        readme = (DL/'kit-openclaw/README.md').read_text()
        self.assertIn('archive, pas restauration', readme)
        self.assertNotIn('bash scripts/sauvegarde.sh        # une première sauvegarde', readme)

    def test_commentaires_ne_promettent_pas_tout_restaurer(self):
        script = (DL/'kit-openclaw/scripts/sauvegarde.sh').read_text()
        header = script.split('set -euo pipefail', 1)[0]
        for excessive in ("l'état complet", 'tout restaurer', '30 3 * * *'):
            self.assertNotIn(excessive, header)
        self.assertIn('pas une restauration testée', header)
        self.assertIn('section 5', header)

    def test_sources_archive_et_sommes_identiques(self):
        with zipfile.ZipFile(DL/'kit-openclaw.zip') as archive:
            self.assertIsNone(archive.testzip())
            for name in ('GUIDE.md', 'securite.md', 'README.md', 'scripts/sauvegarde.sh'):
                self.assertEqual(archive.read(name), (DL/'kit-openclaw'/name).read_bytes(), name)
        for line in (DL/'SHA256SUMS.txt').read_text().splitlines():
            expected, name = line.split('  ')
            self.assertEqual(hashlib.sha256((DL/name).read_bytes()).hexdigest(), expected)

if __name__ == '__main__':
    unittest.main()
