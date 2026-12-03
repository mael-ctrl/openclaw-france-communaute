"""Contrats purement statiques : aucun shell, installateur ou conteneur lancé."""
from pathlib import Path
import json
import os
import re
import shlex
import unittest
import zipfile

DL = Path(os.environ.get('KIT_OPENCLAW_DL', Path(__file__).resolve().parents[1] / 'sites/openclaw-france/dl'))


def commands(section):
    result = []
    for block in re.findall(r'```bash\n(.*?)```', section, re.S):
        for line in block.replace('\\\n', ' ').splitlines():
            args = shlex.split(line, comments=True)
            if args:
                result.append(args)
    return result


class DockerGuideTest(unittest.TestCase):
    def setUp(self):
        self.guide = (DL / 'kit-openclaw/GUIDE.md').read_text()
        self.section = self.guide.split('## 3.', 1)[1].split('\n---\n', 1)[0]

    def test_prestart_settings_written_and_read_before_start(self):
        cmds = commands(self.section)
        batches = [c for c in cmds if 'config' in c and '--batch-json' in c]
        self.assertEqual(len(batches), 1, 'Réglages officiels absents du pré-démarrage')
        batch = batches[0]
        self.assertEqual(json.loads(batch[batch.index('--batch-json') + 1]), [
            {'path': 'gateway.mode', 'value': 'local'},
            {'path': 'gateway.bind', 'value': 'lan'},
            {'path': 'gateway.controlUi.allowedOrigins', 'value': ['http://localhost:18789', 'http://127.0.0.1:18789']},
        ])
        start = next(i for i,c in enumerate(cmds) if c[:4] == ['docker','compose','up','-d'])
        onboard = next(i for i,c in enumerate(cmds) if 'onboard' in c)
        self.assertLess(onboard, cmds.index(batch))
        self.assertLess(cmds.index(batch), start)
        for c in (c for c in cmds[:start] if 'onboard' in c or 'config' in c):
            self.assertEqual(c[:9], ['docker','compose','run','--rm','--no-deps','--entrypoint','node','openclaw-gateway','dist/index.js'])
            self.assertNotIn('openclaw-cli', c)
            self.assertNotIn('--service-ports', c)
        reads = [c[-1] for c in cmds[:start] if c[9:11] == ['config','get']]
        self.assertEqual(reads, ['gateway.mode','gateway.bind','gateway.controlUi.allowedOrigins'])


    def test_preparation_network_and_limits_are_explicit(self):
        text = ' '.join(self.section.split())
        before = text.split('docker compose pull', 1)[0]
        for item in ('nouvelle installation', 'umask 077', 'cp -n .env.example .env', 'chmod 600 .env', 'chmod 700 donnees', 'UID 1000', 'Linux', 'Docker Desktop', 'rootless', 'plafond de dépense', 'OPENCLAW_CONFIG_PATH=/home/node/.openclaw/openclaw.json', 'pas interpolé par le Compose du kit'):
            self.assertIn(item, before)
        for item in ('127.0.0.1:18789:18789', 'l’intérieur du conteneur', 'port local du tunnel SSH', 'Aucun joker', 'première erreur', 'pas une réponse du modèle', 'pas une installation Docker testée', '2026-12-03', 'namespace PID', 'ne garantit pas l’isolation'):
            self.assertIn(item, text)
        cmds = commands(self.section)
        for cmd in cmds:
            for forbidden in ('--allow-unconfigured', '--accept-risk', '--privileged', '--service-ports', '--gateway-token'):
                self.assertNotIn(forbidden, cmd)
        onboard = next(c for c in cmds if 'onboard' in c)
        self.assertIn('--gateway-token-ref-env', onboard)
        self.assertIn('--suppress-gateway-token-output', onboard)
        self.assertIn('700d97933e74692a374ebf97756fecb7f820733d', text)

    def test_archive_contains_new_guide(self):
        with zipfile.ZipFile(DL / 'kit-openclaw.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(archive.read('GUIDE.md'), self.guide.encode())
            self.assertEqual(archive.read('README.md'), (DL / 'kit-openclaw/README.md').read_bytes())


if __name__ == '__main__':
    unittest.main()
