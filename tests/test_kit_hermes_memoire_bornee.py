"""Usage 6 : contrats documentaires uniquement, aucun appel Hermes ni installateur."""
from pathlib import Path
import hashlib
import os
import unittest
import zipfile

ROOT = Path(os.environ.get('P10_TREE', Path(__file__).resolve().parents[1]))
DL = ROOT / 'sites/openclaw-france/dl'
DOCS = 'https://hermes-agent.nousresearch.com/docs/'

class MemoireBorneeTest(unittest.TestCase):
    def setUp(self):
        self.raw = (DL / 'kit-hermes/demarrage.md').read_text(encoding='utf-8')
        self.part = self.raw.split('### 6.', 1)[1].split('### 7.', 1)[0]
        self.text = ' '.join(self.part.replace('**', '').replace('\n> ', ' ').split())

    def test_exercice_fictif_et_preuve_de_persistance(self):
        for phrase in ('profil de test', 'sans secrets', 'ESSAI-MEMOIRE-LUNE',
                       'préférence fictive', 'trois puces', 'USER.md', 'MEMORY.md',
                       'outil `memory`', 'pas une preuve', 'même profil',
                       'nouvelle session', '`/help`', '`/new`', 'ne remplace pas',
                       'relisez', 'capacité', 'n’effacez pas d’autres notes'):
            self.assertIn(phrase, self.text)
        self.assertNotIn('Retiens pour la prochaine fois que je travaille sur [projet]', self.text)

    def test_memoire_historique_et_fournisseurs_distincts(self):
        for phrase in ('mémoire intégrée', '~/.hermes/memories/', 'HERMES_HOME',
                       'contexte du modèle', 'instantané', 'historique', 'state.db',
                       'session_search', 'fournisseur distant', 'fournisseur de mémoire externe',
                       'modèles auxiliaires', 'conditions de conservation', 'sauvegarde exhaustive'):
            self.assertIn(phrase, self.text)

    def test_retrait_cible_sans_promesse_effacement(self):
        for phrase in ('accord explicite', 'entrée exacte', 'retrait',
                       '/memory pending', '/memory approve <ID>', '/memory reject <ID>',
                       'identifiant exact', 'en attente', 'autres entrées',
                       'historiques', 'journaux', 'exports', 'sauvegardes', 'fournisseurs',
                       'ne prouve pas un effacement', 'peut réapparaître', 'non vérifié'):
            self.assertIn(phrase, self.text)
        for forbidden in ('/memory clear', '/memory reset', '/memory forget', '/memory approve all', 'rm -rf', 'garantit l’effacement'):
            self.assertNotIn(forbidden, self.part)

    def test_sources_limites_et_archive_exacte(self):
        for phrase in ('Crabe (IA)', '2026-11-30', 'recette documentaire et statique',
                       'aucune session Hermes', 'aucune mémoire réellement effacée',
                       DOCS+'user-guide/features/memory', DOCS+'user-guide/features/memory-providers',
                       DOCS+'user-guide/sessions'):
            self.assertIn(phrase, self.text)
        with zipfile.ZipFile(DL / 'kit-hermes.zip') as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(archive.read('demarrage.md'), self.raw.encode('utf-8'))
        self.assertIn(hashlib.sha256((DL/'kit-hermes.zip').read_bytes()).hexdigest()+'  kit-hermes.zip', (DL/'SHA256SUMS.txt').read_text())

if __name__ == '__main__':
    unittest.main()
