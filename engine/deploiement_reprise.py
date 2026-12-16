"""Reprise FTP opt-in : composants historiques, pas de sauvegarde cloud.

Préparation assistée par IA. Lecture distante obligatoire avant chaque skip.
"""
import ftplib, hashlib, json, os, re, tempfile
from pathlib import Path
import config


class _LecteurEmpreinte:
    """Empreinte des octets lus par storbinary, pas d'un stat préalable."""
    def __init__(self, fichier):
        self.fichier = fichier
        self.digest = hashlib.sha256()
        self.octets = 0

    def read(self, taille=-1):
        bloc = self.fichier.read(taille)
        self.digest.update(bloc)
        self.octets += len(bloc)
        return bloc

    def empreinte(self):
        return {"bytes": self.octets, "sha256": self.digest.hexdigest()}


def _signature(st):
    # Indices de mutation seulement : JAMAIS une preuve d'égalité de contenu.
    return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)


def _verifier_stable(fichier, fh, signature):
    if (_signature(os.fstat(fh.fileno())) != signature
            or _signature(fichier.stat()) != signature):
        raise RuntimeError(f"fichier modifié pendant le déploiement : {fichier.name}")


def _sauver_cache(cache, destination):
    """Écriture atomique : invalidation préalable ou confirmation STOR acquittée."""
    temporaire = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                                         dir=destination.parent, prefix=".deploy-",
                                         suffix=".tmp", delete=False) as fh:
            temporaire = fh.name
            json.dump(cache, fh, ensure_ascii=False, indent=0)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(temporaire, destination)
        # Le rename doit aussi être persisté avant d'autoriser un STOR.
        dossier_fd = os.open(destination.parent, os.O_RDONLY)
        try:
            os.fsync(dossier_fd)
        except BaseException:
            try:
                os.close(dossier_fd)
            except OSError:
                pass
            raise
        else:
            os.close(dossier_fd)
    except BaseException:
        if temporaire is not None:
            try:
                os.unlink(temporaire)
            except OSError:
                pass  # Ne pas remplacer l'erreur d'écriture par celle du nettoyage.
        raise


def _verifier_octets_distants(ftp, relatif, attendu, restant):
    """RETR complet + réponse finale ; quota global d'octets, sans stockage local.

    Garder un octet de marge pour constater EOF, sans jamais dépasser le quota.
    Ce constat n'est ni un verrou, ni une preuve après le retour de la lecture.
    """
    if attendu["bytes"] >= restant:
        raise RuntimeError("limite de lecture distante insuffisante (marge EOF requise)")
    digest, total = hashlib.sha256(), 0
    ftp.voidcmd("TYPE I")
    connexion = ftp.transfercmd("RETR " + relatif)
    try:
        while True:
            if restant <= 0:
                raise RuntimeError("limite de lecture distante atteinte")
            bloc = connexion.recv(min(65536, restant))
            if not bloc:
                break
            restant -= len(bloc)
            total += len(bloc)
            if total > attendu["bytes"]:
                raise RuntimeError("taille distante différente : " + relatif)
            digest.update(bloc)
    except BaseException:
        try:
            connexion.close()
        except Exception:
            pass
        raise
    else:
        connexion.close()
    ftp.voidresp()  # EOF sans réponse finale positive n'est pas une confirmation.
    if total != attendu["bytes"] or digest.hexdigest() != attendu["sha256"]:
        raise RuntimeError("intégrité distante non prouvée : " + relatif)
    return restant


class MigrationIncomplete(RuntimeError):
    """Lot arrêté volontairement ; ne pas annoncer une publication complète."""


def valider_reprise(*, checkpoint=None, max_files=None, max_bytes=None):
    """Préflight sans transfert ni écriture, partagé avec le CLI."""
    if checkpoint is not None:
        if not str(checkpoint).strip():
            raise ValueError("checkpoint vide interdit")
        checkpoint = Path(checkpoint)
        if type(max_files) is not int or max_files <= 0:
            raise ValueError("max_files doit être un entier strictement positif")
        if max_bytes is not None and (type(max_bytes) is not int or max_bytes <= 0):
            raise ValueError("max_bytes doit être un entier strictement positif")
        if (checkpoint.resolve() == config.FICHIER_DEPLOY_ETAT.resolve()
                or checkpoint.resolve().is_relative_to(config.DOSSIER_SORTIE.resolve())
                or any(p.is_symlink() for p in (checkpoint, *checkpoint.parents))
                or (checkpoint.exists() and config.FICHIER_DEPLOY_ETAT.exists()
                    and checkpoint.samefile(config.FICHIER_DEPLOY_ETAT))):
            raise ValueError("checkpoint distinct du cache final et hors du site, sans lien requis")
        if checkpoint.exists() and not checkpoint.is_file():
            raise OSError("checkpoint : fichier ordinaire requis")
        if not checkpoint.parent.is_dir():
            raise OSError("checkpoint : dossier parent existant requis")
    elif max_files is not None or max_bytes is not None:
        raise ValueError("les limites exigent un checkpoint explicite")
    return checkpoint


def deployer(verbeux=True, *, checkpoint=None, max_files=None, max_bytes=None,
             limite_lecture_distante=None, mot_de_passe=None):
    """Pousse _site/. Mode reprenable explicite ; incomplet => exception."""
    checkpoint = valider_reprise(checkpoint=checkpoint, max_files=max_files,
                                max_bytes=max_bytes)
    if checkpoint is None:
        raise ValueError("checkpoint explicite requis")
    if type(limite_lecture_distante) is not int or limite_lecture_distante <= 0:
        raise ValueError("limite_lecture_distante entière positive requise")
    restant = limite_lecture_distante
    base = config.FTP_DOSSIER.strip("/")
    cible = [config.FTP_SERVEUR, config.FTP_UTILISATEUR, base]
    etat = {}
    source = checkpoint
    version = 3
    if source.exists():
        try:
            cache = json.loads(source.read_text(encoding="utf-8"))
            if (isinstance(cache, dict) and cache.get("version") == version
                    and cache.get("algorithm") == "sha256" and cache.get("target") == cible
                    and isinstance(cache.get("files"), dict)):
                etat = {nom: valeur for nom, valeur in cache["files"].items()
                        if isinstance(valeur, dict) and set(valeur) == {"bytes", "sha256"}
                        and type(valeur["bytes"]) is int and valeur["bytes"] >= 0
                        and isinstance(valeur["sha256"], str)
                        and re.fullmatch(r"[0-9a-f]{64}", valeur["sha256"])}
        except ValueError:
            pass
    # Une ancienne paire taille/mtime ne démontre jamais une empreinte de contenu.

    ftp = ftplib.FTP(timeout=180)
    try:
        ftp.connect(config.FTP_SERVEUR)
        ftp.login(config.FTP_UTILISATEUR, mot_de_passe())
        ftp.set_pasv(True)
        ftp.encoding = "utf-8"

        # On travaille en RELATIF depuis le dossier du site (validé sur cet hébergement :
        # le chemin absolu avec « / » trompe le serveur OVH).
        try:
            ftp.cwd(base)
        except ftplib.error_perm:
            ftp.mkd(base)
            ftp.cwd(base)

        envois, total_octets = 0, 0
        incomplet = False
        final_invalide = False
        for fichier in sorted(config.DOSSIER_SORTIE.rglob("*")):
            if not fichier.is_file():
                continue
            relatif = fichier.relative_to(config.DOSSIER_SORTIE).as_posix()
            with open(fichier, "rb") as fh:
                signature = _signature(os.fstat(fh.fileno()))
                lecteur = _LecteurEmpreinte(fh)
                while lecteur.read(262144):
                    pass
                empreinte = lecteur.empreinte()
                _verifier_stable(fichier, fh, signature)
                if etat.get(relatif) == empreinte:
                    restant = _verifier_octets_distants(ftp, relatif, empreinte, restant)
                    _verifier_stable(fichier, fh, signature)
                    continue
                if checkpoint is not None and (envois >= max_files or
                        (max_bytes is not None and total_octets + empreinte["bytes"] > max_bytes)):
                    incomplet = True
                    break
                parties = relatif.split("/")
                for partie in parties[:-1]:
                    try:
                        ftp.cwd(partie)
                    except ftplib.error_perm:
                        ftp.mkd(partie)
                        ftp.cwd(partie)
                _verifier_stable(fichier, fh, signature)
                if checkpoint is not None:
                    # Write-ahead : un STOR raté peut déjà avoir tronqué le distant.
                    # Persister le retrait AVANT de toucher au fichier distant.
                    if not final_invalide:
                        _sauver_cache({}, config.FICHIER_DEPLOY_ETAT)
                        final_invalide = True
                    etat.pop(relatif, None)
                    _sauver_cache({"version": 3, "algorithm": "sha256",
                                   "target": cible, "files": etat}, checkpoint)
                fh.seek(0)
                transmis = _LecteurEmpreinte(fh)
                reponse = ftp.storbinary("STOR " + parties[-1], transmis, blocksize=262144)
                if checkpoint is not None and (not isinstance(reponse, str)
                        or reponse[:3] not in {"226", "250"}):
                    raise RuntimeError(f"réponse FTP finale invalide : {relatif}")
                _verifier_stable(fichier, fh, signature)
                if transmis.empreinte() != empreinte:
                    raise RuntimeError(f"empreinte modifiée pendant le transfert : {relatif}")
            etat[relatif] = transmis.empreinte()
            if checkpoint is not None:
                _sauver_cache({"version": 3, "algorithm": "sha256",
                               "target": cible, "files": etat}, checkpoint)
            for _ in parties[:-1]:
                ftp.cwd("..")
            envois += 1
            total_octets += transmis.octets
            if verbeux:
                print(f"   ↑ {relatif} ({transmis.octets} o)")
        ftp.quit()
    except BaseException:
        # Ne pas masquer l'erreur d'origine par une fermeture secondaire.
        try:
            ftp.close()
        except Exception:
            pass
        raise

    if incomplet:
        raise MigrationIncomplete(f"lot incomplet : {envois} fichiers, {total_octets} octets")
    # Le cache final historique ne reçoit aucune confirmation de ce protocole.
    return envois, total_octets
