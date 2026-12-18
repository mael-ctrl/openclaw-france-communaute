"""Contrat documentaire SSH seulement : ne lance ni ssh, ni sshd, ni script du kit."""
from pathlib import Path
import hashlib
import os
import unittest
import zipfile
DL=Path(os.environ.get('KIT_OPENCLAW_DL',Path(__file__).resolve().parents[1]/'sites/openclaw-france/dl'))
def flat(text):return ' '.join(text.replace('**','').replace('`','').split())
class SshSecoursTest(unittest.TestCase):
    def test_secours_et_validation_avant_restriction(self):
        section=(DL/'kit-openclaw/securite.md').read_text().split('### 6.',1)[1].split('### 7.',1)[0]
        text=flat(section)
        markers=('1. Préparer le secours','2. Tester la clé','3. Préparer et valider','4. Appliquer et retester')
        positions=[]
        for marker in markers:
            self.assertIn(marker,text);positions.append(text.index(marker))
        self.assertEqual(positions,sorted(positions))
        for term in ('Avant toute désactivation','session actuelle ouverte','console du fournisseur','indépendant de SSH','seconde connexion','nouvelle connexion réseau','multiplexage','ControlPath none','compte','port','clé publique','phrase secrète','PasswordAuthentication no','KbdInteractiveAuthentication','PAM','AuthenticationMethods','Include','Match','sshd -t','sshd -T','-C','reload','restart','SIGHUP','distribution','ne prouve pas','ne poursuivez pas','2026-12-18','aucun accès SSH réel testé'):
            self.assertIn(term,text)
        self.assertLess(text.index('console du fournisseur'),text.index('PasswordAuthentication no'))
        self.assertLess(text.index('seconde connexion'),text.index('PasswordAuthentication no'))
        self.assertNotIn('sudo systemctl restart ssh',section)
        self.assertNotIn('```bash',section)
        for path in ('sshd.8','sshd_config.5','ssh_config.5','sshd.c'):
            self.assertIn('https://github.com/openssh/openssh-portable/blob/f4fd1fd49680566003e4411484bd15620e7c9b35/'+path,section)
    def test_guide_readme_renvoient_sans_promesse(self):
        for name in ('GUIDE.md','README.md'):
            with self.subTest(name=name):
                text=flat((DL/'kit-openclaw'/name).read_text())
                for term in ('securite.md','point 6','avant de désactiver','seconde connexion','console du fournisseur','session actuelle','pas un accès SSH testé'):
                    self.assertIn(term,text)
        security=flat((DL/'kit-openclaw/securite.md').read_text().split('## Les 12 points',1)[0])
        self.assertIn('OpenSSH',security)
        self.assertNotIn('tout ce qui suit vient de la',security)
        self.assertNotIn('vous dormez tranquille',(DL/'kit-openclaw/README.md').read_text())
    def test_archive_et_sommes_alignent_les_trois_notices(self):
        with zipfile.ZipFile(DL/'kit-openclaw.zip') as archive:
            self.assertIsNone(archive.testzip())
            for name in ('GUIDE.md','README.md','securite.md'):
                self.assertEqual(archive.read(name),(DL/'kit-openclaw'/name).read_bytes(),name)
        for line in (DL/'SHA256SUMS.txt').read_text().splitlines():
            expected,name=line.split('  ')
            self.assertEqual(hashlib.sha256((DL/name).read_bytes()).hexdigest(),expected,name)
if __name__=='__main__':unittest.main()
