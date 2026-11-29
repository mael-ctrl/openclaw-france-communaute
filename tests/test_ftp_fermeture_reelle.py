"""Vraies sockets loopback : observer EOF après un refus, sans attendre le GC."""
import ftplib
import socket
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
import config
import deploiement

FTP_REEL = ftplib.FTP


class FermetureReelleTests(unittest.TestCase):
    def scenario(self, refus):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            site.mkdir()
            etat = Path(tmp) / "deploy.json"
            avant = b'{"ancien": [1, 2]}'
            etat.write_bytes(avant)
            listener = socket.socket()
            listener.bind(("127.0.0.1", 0))
            listener.listen(1)
            listener.settimeout(3)
            self.addCleanup(listener.close)
            port = listener.getsockname()[1]
            eof = threading.Event()
            erreurs = []
            commandes = []

            def serveur():
                try:
                    conn, _ = listener.accept()
                    with conn, conn.makefile("rb") as entree:
                        conn.settimeout(3)
                        conn.sendall(b"421 refus banniere\r\n" if refus == "banniere"
                                     else b"220 fixture locale\r\n")
                        while True:
                            ligne = entree.readline()
                            if not ligne:
                                eof.set()
                                break
                            commande = ligne.decode("ascii").strip()
                            commandes.append(commande)
                            verbe = commande.split()[0]
                            if verbe == refus:
                                conn.sendall(b"450 refus conserve\r\n")
                            elif verbe == "USER":
                                conn.sendall(b"230 connecte\r\n")
                            elif verbe == "CWD":
                                conn.sendall(b"250 dossier\r\n")
                            elif verbe == "QUIT":
                                conn.sendall(b"221 termine\r\n")
                            else:
                                raise AssertionError("commande inattendue : " + commande)
                except BaseException as exc:
                    erreurs.append(repr(exc))

            thread = threading.Thread(target=serveur, daemon=True)
            thread.start()
            instances = []  # références fortes : la fermeture ne vient pas du GC

            class FTPTest(FTP_REEL):
                def __init__(self, *args, **kwargs):
                    instances.append(self)
                    super().__init__(*args, **kwargs)

                def connect(self, host):
                    assert host == "127.0.0.1"
                    return super().connect(host, port, timeout=2)

            try:
                with patch.multiple(config, DOSSIER_SORTIE=site, FICHIER_DEPLOY_ETAT=etat,
                                    FTP_DOSSIER="www", FTP_SERVEUR="127.0.0.1",
                                    FTP_UTILISATEUR="fixture"), \
                     patch.object(deploiement, "_mot_de_passe", return_value="fictif"), \
                     patch.object(deploiement.ftplib, "FTP", FTPTest):
                    if refus:
                        with self.assertRaises(ftplib.error_temp):
                            deploiement.deployer(verbeux=False)
                        self.assertEqual(etat.read_bytes(), avant)
                    else:
                        self.assertEqual(deploiement.deployer(verbeux=False), (0, 0))
                self.assertEqual(len(instances), 1)
                self.assertIsNone(instances[0].sock)
                self.assertIsNone(instances[0].file)
                self.assertTrue(eof.wait(1), "le serveur doit observer EOF sans GC")
                if refus != "QUIT" and refus:
                    self.assertNotIn("QUIT", commandes)
            finally:
                for ftp in instances:
                    ftp.close()
                listener.close()
                thread.join(4)
            self.assertFalse(thread.is_alive())
            self.assertEqual(erreurs, [])

    def test_banniere_refusee(self):
        self.scenario("banniere")

    def test_authentification_refusee(self):
        self.scenario("USER")

    def test_navigation_refusee(self):
        self.scenario("CWD")

    def test_quit_refuse(self):
        self.scenario("QUIT")

    def test_noop_reussi_ferme_aussi(self):
        self.scenario(None)


if __name__ == "__main__":
    unittest.main()
