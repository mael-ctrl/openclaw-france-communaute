"""Worker synthétique : déployeur réel et sockets loopback, aucun secret."""
import json, sys, ftplib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'engine'))
import config, deploiement
root=Path(sys.argv[1]); port=int(sys.argv[2])
config.DOSSIER_SORTIE=root/'site'
config.FICHIER_DEPLOY_ETAT=root/'final.json'
config.FTP_SERVEUR='127.0.0.1'; config.FTP_UTILISATEUR='synthetic'
config.FTP_MOT_DE_PASSE='synthetic'; config.FTP_DOSSIER='www'
original=ftplib.FTP.connect
def connect(self, host='', port_=0, timeout=-999, source_address=None):
    assert host=='127.0.0.1'
    return original(self,host,port,timeout=2)
ftplib.FTP.connect=connect
try:
    result=deploiement.deployer(False,checkpoint=root/'checkpoint.json',max_files=10,limite_lecture_distante=100000)
    (root/'worker-result.json').write_text(json.dumps({'return':result}))
except Exception as exc:
    (root/'worker-result.json').write_text(json.dumps({'error':str(exc),'type':type(exc).__name__}))
    sys.exit(1)
