"""Synthetic producers and disk-only simulated FTP/announcements. Reused invoke fixture."""
import importlib.util,json,os,sys,types
from pathlib import Path
source=Path(__file__).resolve().parent
case=source.parent
settings=json.loads((source/'config.json').read_text())
scenario=settings['scenario']
def event(name):
    with (case/'events.jsonl').open('a') as f:f.write(json.dumps({'event':name,'pid':os.getpid(),'home':os.environ['HOME']})+'\n')
modules={n:types.ModuleType(n) for n in ('archive','collecte','config','construction','deepseek','deploiement','indexnow','journal','preuves','redaction','social')}
c=modules['config'];c.RACINE=source;c.DOSSIER_SORTIE=source/'_site';c.URL_SITE=settings['url_site'];c.DEEPSEEK_CLE='synthetic-not-a-credential';c.BUDGET_MENSUEL_EUR=30;c.TAUX_EUR_USD=1
c.MAX_BREVES_PAR_RUN=5;c.MAX_ITEMS_PAR_RUN=50;c.MAX_ARTICLES_PAR_RUN=3
j=modules['journal']
j.charger_stats=lambda:json.loads((source/'data/stats.json').read_text())
j.sauver_stats=lambda s:(source/'data/stats.json').write_text(json.dumps(s))
j.depense_du_mois=lambda s:0
def add(kind,**kw):
    event('journal:'+kind)
    with (source/'data/journal.jsonl').open('a') as f:f.write(json.dumps({'synthetic':kind,**kw})+'\n')
j.ajouter=add;j.erreur=lambda s:add('erreur',message=s)
def collect():event('collecte');return [{'synthetic':True}],[]
modules['collecte'].collecter=collect
modules['deepseek'].solde=lambda:{'erreur':'synthetic-no-balance'}
def breves(items):event('redaction-breves');return []
def articles(items):event('redaction-articles');return []
modules['redaction'].rediger_breves=breves;modules['redaction'].rediger_articles_si_besoin=articles
def build():
    event('build');c.DOSSIER_SORTIE.mkdir(exist_ok=True)
    (c.DOSSIER_SORTIE/'index.html').write_text('<!doctype html><html><title>Synthétique</title><p id="ok">Recette</p><a href="#ok">ok</a></html>')
    if scenario.get('bad_links'):(c.DOSSIER_SORTIE/'index.html').write_text('<a href="/absent/">non</a>')
    (c.DOSSIER_SORTIE/'detail').mkdir(exist_ok=True)
    (c.DOSSIER_SORTIE/'detail/index.html').write_text('<p id=ok>Contrôle <a href="/">Accueil</a></p>')
    (c.DOSSIER_SORTIE/'style.css').write_text('body { color: #123; }')
    return 3
modules['construction'].construire=build
modules['indexnow'].ecrire_cle=lambda:event('indexnow-key')
modules['indexnow'].signaler=lambda:(event('indexnow-announce') or 200)
modules['archive'].archiver_si_necessaire=lambda:event('archive')
modules['social'].disponible=lambda:True
modules['social'].diffuser=lambda:(event('social') or 1)
def seals():
    event('seals')
    p=source/'data/preuves/manifeste-2026-12-03.json';p.parent.mkdir(exist_ok=True)
    p.write_text('{"synthetic_seal":true}\n')
    return None
modules['preuves'].apres_run=seals
def deploy():
    event('ftp-SIMULATED')
    if scenario.get('ftp_exit'):raise SystemExit(scenario['ftp_exit'])
    if scenario.get('ftp_error'):raise RuntimeError('synthetic FTP failure')
    return sum(1 for p in c.DOSSIER_SORTIE.rglob('*') if p.is_file()),sum(p.stat().st_size for p in c.DOSSIER_SORTIE.rglob('*') if p.is_file())
modules['deploiement'].deployer=deploy
sys.modules.update(modules)

path=source/'engine/run.py'
spec=importlib.util.spec_from_file_location('pipeline_under_test',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def prepare():
    sys.argv=[str(path),'--phase-prepare',str(case/'prepared'),'--phase-sha',settings['identity']['base_sha'],'--phase-anchor',str(case/'phase-anchor.json'),'--phase-run-id',settings['identity']['run_id'],'--phase-attempt',settings['identity']['attempt'],'--phase-max-bytes','100000','--phase-max-files','100','--phase-site-max-bytes','100000']
    return m.main()
def resume(packet,receipt):
    import portable_phase
    context=portable_phase.resume_restored(case,packet,receipt,settings['identity'])
    return m.terminer(types.SimpleNamespace(essai=False,sans_deploiement=False),context['debut'],context['resume'],None,None,repris=True)
