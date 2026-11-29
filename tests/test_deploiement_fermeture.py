"""Un refus FTP ferme la connexion, sans valider le cache ni masquer l'erreur."""
import ftplib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
import config
import deploiement


class FermetureFTPTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        racine = Path(self.tmp.name)
        self.site = racine / "site"
        self.site.mkdir()
        (self.site / "index.html").write_bytes(b"page")
        self.etat = racine / "deploy.json"
        self.avant = b'{"ancien": [1, 2]}'
        self.etat.write_bytes(self.avant)
        self.ftp = Mock(spec=ftplib.FTP)
        self.params = patch.multiple(config, DOSSIER_SORTIE=self.site,
                                    FICHIER_DEPLOY_ETAT=self.etat, FTP_DOSSIER="www",
                                    FTP_SERVEUR="test.invalid", FTP_UTILISATEUR="test")
        self.params.start()
        self.addCleanup(self.params.stop)
        self.mdp = patch.object(deploiement, "_mot_de_passe", return_value="fictif")
        self.mdp.start()
        self.addCleanup(self.mdp.stop)
        self.factory = patch.object(deploiement.ftplib, "FTP", return_value=self.ftp)
        self.factory.start()
        self.addCleanup(self.factory.stop)

    def test_refus_banniere_ferme_avant_login(self):
        erreur = ftplib.error_temp("421 banniere refusee")
        self.ftp.connect.side_effect = erreur
        with self.assertRaises(ftplib.error_temp) as levee:
            deploiement.deployer(verbeux=False)
        self.assertIs(levee.exception, erreur)
        self.ftp.close.assert_called_once_with()
        self.ftp.login.assert_not_called()
        self.ftp.quit.assert_not_called()
        self.assertEqual(self.etat.read_bytes(), self.avant)

    def test_refus_de_chaque_etape_ferme_sans_valider_le_cache(self):
        for etape in ("connect", "login", "set_pasv", "cwd", "storbinary", "quit"):
            with self.subTest(etape=etape):
                self.ftp.reset_mock(side_effect=True)
                erreur = OSError("refus " + etape)
                getattr(self.ftp, etape).side_effect = erreur
                with self.assertRaises(OSError) as levee:
                    deploiement.deployer(verbeux=False)
                self.assertIs(levee.exception, erreur)
                self.ftp.close.assert_called_once_with()
                self.assertEqual(self.etat.read_bytes(), self.avant)

    def test_creation_refusee_ferme(self):
        self.ftp.cwd.side_effect = ftplib.error_perm("550 absent")
        erreur = ftplib.error_perm("550 creation refusee")
        self.ftp.mkd.side_effect = erreur
        with self.assertRaises(ftplib.error_perm) as levee:
            deploiement.deployer(verbeux=False)
        self.assertIs(levee.exception, erreur)
        self.ftp.close.assert_called_once_with()
        self.assertEqual(self.etat.read_bytes(), self.avant)

    def test_erreur_fermeture_ne_masque_pas_erreur_initiale(self):
        erreur = ftplib.error_temp("450 transfert refuse")
        self.ftp.storbinary.side_effect = erreur
        self.ftp.close.side_effect = OSError("fermeture refusee")
        with self.assertRaises(ftplib.error_temp) as levee:
            deploiement.deployer(verbeux=False)
        self.assertIs(levee.exception, erreur)
        self.ftp.close.assert_called_once_with()
        self.assertEqual(self.etat.read_bytes(), self.avant)

    def test_interruption_python_ferme_et_reste_une_interruption(self):
        erreur = KeyboardInterrupt()
        self.ftp.storbinary.side_effect = erreur
        with self.assertRaises(KeyboardInterrupt) as levee:
            deploiement.deployer(verbeux=False)
        self.assertIs(levee.exception, erreur)
        self.ftp.close.assert_called_once_with()
        self.assertEqual(self.etat.read_bytes(), self.avant)

    def test_lecture_locale_refusee_ferme(self):
        erreur = PermissionError("lecture locale refusee")
        with patch("builtins.open", side_effect=erreur):
            with self.assertRaises(PermissionError) as levee:
                deploiement.deployer(verbeux=False)
        self.assertIs(levee.exception, erreur)
        self.ftp.close.assert_called_once_with()
        self.ftp.storbinary.assert_not_called()
        self.assertEqual(self.etat.read_bytes(), self.avant)

    def test_secret_absent_ferme_sans_login(self):
        with patch.object(deploiement, "_mot_de_passe", side_effect=RuntimeError("absent")):
            with self.assertRaises(RuntimeError):
                deploiement.deployer(verbeux=False)
        self.ftp.close.assert_called_once_with()
        self.ftp.login.assert_not_called()
        self.assertEqual(self.etat.read_bytes(), self.avant)

    def test_succes_conserve_quit_cache_timeout_et_corps(self):
        self.assertEqual(deploiement.deployer(verbeux=False), (1, 4))
        self.ftp.connect.assert_called_once_with("test.invalid")
        self.factory.target.FTP.assert_called_once_with(timeout=180)
        self.ftp.quit.assert_called_once_with()
        self.ftp.close.assert_not_called()  # quit() réel ferme lui-même
        self.assertNotEqual(self.etat.read_bytes(), self.avant)

    def test_refus_login_ferme_et_preserve_erreur_et_cache(self):
        erreur = ftplib.error_perm("530 refus de connexion")
        self.ftp.login.side_effect = erreur
        with self.assertRaises(ftplib.error_perm) as levee:
            deploiement.deployer(verbeux=False)
        self.assertIs(levee.exception, erreur)
        self.ftp.close.assert_called_once_with()
        self.ftp.quit.assert_not_called()
        self.ftp.storbinary.assert_not_called()
        self.assertEqual(self.etat.read_bytes(), self.avant)


if __name__ == "__main__":
    unittest.main()
