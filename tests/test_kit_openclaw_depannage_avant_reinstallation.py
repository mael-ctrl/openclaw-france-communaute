"""Conseil ciblé : une passerelle arrêtée exige un diagnostic, pas une installation réflexe."""
from pathlib import Path
import os
import re
import unittest

DL = Path(os.environ.get('KIT_OPENCLAW_DL', Path(__file__).resolve().parents[1] / 'sites/openclaw-france/dl'))

class DepannageAvantReinstallationTest(unittest.TestCase):
    def test_passerelle_arretee_diagnostic_avant_mutation(self):
        guide = (DL / 'kit-openclaw/GUIDE.md').read_text(encoding='utf-8')
        rows = [line for line in guide.splitlines() if line.startswith('| La passerelle ne tourne pas |')]
        self.assertEqual(len(rows), 1)
        row = rows[0]
        commands = re.findall(r'`([^`]+)`', row)
        self.assertEqual(commands, [
            'openclaw gateway status', 'openclaw logs --follow',
            'docker compose ps --all', 'docker compose logs --tail 50 openclaw-gateway',
        ], 'Le conseil doit diagnostiquer, pas installer/redémarrer une passerelle sans cause identifiée')
        for term in ('avant', 'même compte', 'même profil', 'mêmes fichiers Compose', 'même contexte', 'Ctrl+C', 'masquez les secrets', 'conservez les données'):
            self.assertIn(term, row)
        for command in commands:
            self.assertNotRegex(command, r'\b(install|restart|up|reset|uninstall)\b|--fix|--force|down -v|rm -rf')

if __name__ == '__main__':
    unittest.main()
