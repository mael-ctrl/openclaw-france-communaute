"""Recette P9 locale : clients FTP réels, serveur synthétique loopback."""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from p9_loop_tree import LoopbackTree
from unittest import mock
import ftplib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
import config, deploiement, deploiement_reprise as reprise

OBSERVATIONS=[]

class ResumeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name); (self.root/'site').mkdir()
        self.remote={}; self.dirs={'www'}
    def server(self, **kw):
        s=LoopbackTree(self.remote,self.dirs,**kw); self.addCleanup(s.close); return s
    def worker(self,s):
        return subprocess.Popen([sys.executable,'-B',str(Path(__file__).with_name('p9_transfer_worker.py')),str(self.root),str(s.port)], stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=os.environ.copy())
    def finish(self,p):
        out,err=p.communicate(timeout=10); self.assertEqual(err,b'',err); return p.returncode
    def put(self,name,body):
        p=self.root/'site'/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(body)
    def test_interruption_then_resume_preserves_acknowledged_file(self):
        self.put('a',b'AAAA'); self.put('b',b'BBBBBB')
        s=self.server(interrupt='www/b'); p=self.worker(s)
        try:
            self.assertTrue(s.partial.wait(4),'le chemin opt-in doit atteindre STOR b')
        finally:
            if p.poll() is None: p.kill()
            code=self.finish(p); s.release.set(); s.close()
        self.assertEqual(code,-9)
        checkpoint=json.loads((self.root/'checkpoint.json').read_text())
        self.assertEqual(set(checkpoint['files']),{'a'})
        self.assertEqual(self.remote,{'www/a':b'AAAA','www/b':b'BB'})
        s2=self.server(); p2=self.worker(s2); self.assertEqual(self.finish(p2),0)
        s2.close(); self.assertEqual([(t['verb'],t['path']) for t in s2.transfers],[('RETR','www/a'),('STOR','www/b')])
        self.assertEqual(self.remote,{'www/a':b'AAAA','www/b':b'BBBBBB'})
        OBSERVATIONS.append({'scenario':'interruption_then_resume','interruption_code':code,'resume_code':p2.returncode,'confirmed_after_interruption':sorted(checkpoint['files']),'resume_transfers':s2.transfers})

    def test_partial_overwrite_invalidates_legacy_cache(self):
        self.put('a',b'original'); self.put('b',b'stable')
        s=self.server(); self.assertEqual(self.finish(self.worker(s)),0); s.close()
        legacy={p.name:[p.stat().st_size,int(p.stat().st_mtime)] for p in (self.root/'site').iterdir()}
        (self.root/'final.json').write_text(json.dumps(legacy))
        self.put('a',b'changed!')
        s2=self.server(interrupt='www/a'); p=self.worker(s2)
        try: self.assertTrue(s2.partial.wait(4))
        finally:
            if p.poll() is None: p.kill()
            code=self.finish(p); s2.release.set(); s2.close()
        self.assertEqual(code,-9)
        self.assertNotIn('a',json.loads((self.root/'checkpoint.json').read_text())['files'])
        self.assertEqual(json.loads((self.root/'final.json').read_text()),{},'le cache historique périmé doit être invalidé avant STOR')

    def call(self,s,**options):
        defaults={'checkpoint':self.root/'checkpoint.json','max_files':10,'limite_lecture_distante':100000}
        defaults.update(options)
        original=ftplib.FTP.connect
        def connect(client,host='',port=0,timeout=-999,source_address=None):
            self.assertEqual(host,'127.0.0.1')
            return original(client,host,s.port,timeout=2)
        with mock.patch.multiple(config,DOSSIER_SORTIE=self.root/'site',FICHIER_DEPLOY_ETAT=self.root/'final.json',FTP_SERVEUR='127.0.0.1',FTP_UTILISATEUR='synthetic',FTP_DOSSIER='www',FTP_MOT_DE_PASSE='synthetic'), mock.patch.object(ftplib.FTP,'connect',connect):
            return deploiement.deployer(False,**defaults)
    def seed(self):
        self.put('a',b'original'); self.put('nested/b',b'stable')
        s=self.server(); self.assertEqual(self.call(s),(2,14)); s.close()
    def test_restored_old_checkpoint_refused_then_invalidated_copy_resumes(self):
        self.seed(); old=(self.root/'checkpoint.json').read_bytes()
        self.put('a',b'changed!'); s=self.server(interrupt='www/a'); p=self.worker(s)
        try: self.assertTrue(s.partial.wait(4))
        finally:
            if p.poll() is None: p.kill()
            code=self.finish(p); s.release.set(); s.close()
        self.assertEqual(code,-9)
        invalidated=(self.root/'checkpoint.json').read_bytes()
        self.assertEqual(set(json.loads(invalidated)['files']),{'nested/b'})
        self.put('a',b'original'); (self.root/'checkpoint.json').write_bytes(old)
        s2=self.server(); refused=self.finish(self.worker(s2)); s2.close()
        self.assertEqual(refused,1)
        self.assertIn('intégrité distante',json.loads((self.root/'worker-result.json').read_text())['error'])
        self.assertEqual([(t['verb'],t['bytes']) for t in s2.transfers],[('RETR',2)])
        self.assertEqual((self.root/'checkpoint.json').read_bytes(),old)
        (self.root/'checkpoint.json').write_bytes(invalidated)
        s3=self.server(); resumed=self.finish(self.worker(s3)); s3.close(); self.assertEqual(resumed,0)
        self.assertEqual([(t['verb'],t['path']) for t in s3.transfers],[('STOR','www/a'),('RETR','www/nested/b')])
        self.assertEqual(self.remote,{'www/a':b'original','www/nested/b':b'stable'})
        OBSERVATIONS.append({'scenario':'old_checkpoint_after_partial_STOR','interruption_code':code,'old_copy_refusal_code':refused,'resume_code':resumed,'refusal_transfers':s2.transfers,'resume_transfers':s3.transfers})
    def test_file_budget_preserves_progress_and_is_non_success(self):
        self.put('a',b'a'); self.put('b',b'bb')
        s=self.server()
        with self.assertRaises(reprise.MigrationIncomplete): self.call(s,max_files=1)
        s.close(); self.assertEqual(set(json.loads((self.root/'checkpoint.json').read_text())['files']),{'a'})
        s2=self.server(); self.assertEqual(self.call(s2,max_files=1),(1,2)); s2.close()
    def test_byte_budget_never_forces_oversized_file(self):
        self.put('a',b'aaaa'); s=self.server()
        with self.assertRaises(reprise.MigrationIncomplete): self.call(s,max_bytes=3)
        s.close(); self.assertEqual(s.transfers,[]); self.assertFalse((self.root/'checkpoint.json').exists())
    def test_invalid_options_precede_connection_and_secret(self):
        cases=[{'checkpoint':None},{'max_files':0},{'max_files':True},{'max_bytes':0},{'max_bytes':True},{'limite_lecture_distante':None},{'limite_lecture_distante':True},{'limite_lecture_distante':0},{'checkpoint':self.root/'final.json'},{'checkpoint':self.root/'site/cp.json'},{'checkpoint':''}]
        with mock.patch.object(ftplib.FTP,'connect') as connect, mock.patch.object(deploiement,'_mot_de_passe') as secret, mock.patch.multiple(config,DOSSIER_SORTIE=self.root/'site',FICHIER_DEPLOY_ETAT=self.root/'final.json'):
            for opts in cases:
                args={'checkpoint':self.root/'checkpoint.json','max_files':1,'limite_lecture_distante':100}; args.update(opts)
                with self.subTest(opts=str(opts)), self.assertRaises((ValueError,OSError)): deploiement.deployer(False,**args)
            connect.assert_not_called(); secret.assert_not_called()
    def test_link_and_hardlink_checkpoint_rejected(self):
        final=self.root/'final.json'; final.write_text('{}')
        with mock.patch.multiple(config,DOSSIER_SORTIE=self.root/'site',FICHIER_DEPLOY_ETAT=final):
            for kind in ('symlink','hardlink'):
                cp=self.root/kind
                if kind=='symlink': cp.symlink_to(final)
                else: os.link(final,cp)
                with self.subTest(kind=kind), self.assertRaises(ValueError): reprise.valider_reprise(checkpoint=cp,max_files=1)
    def test_legacy_or_wrong_target_checkpoint_is_cold(self):
        self.put('a',b'a')
        for raw in ('{"a":[1,1]}','{"version":3,"algorithm":"sha256","target":["other","synthetic","www"],"files":{}}','{broken'):
            (self.root/'checkpoint.json').write_text(raw); s=self.server()
            self.assertEqual(self.call(s),(1,1)); s.close(); self.assertEqual(s.transfers[0]['verb'],'STOR')
    def test_missing_remote_refused_without_stor(self):
        self.seed(); self.remote.pop('www/a'); s=self.server()
        with self.assertRaises(ftplib.error_perm): self.call(s)
        s.close(); self.assertEqual(s.transfers,[])
    def test_remote_same_size_wrong_hash_refused(self):
        self.seed(); self.remote['www/a']=b'XXXXXXXX'; s=self.server()
        with self.assertRaisesRegex(RuntimeError,'intégrité'): self.call(s)
        s.close(); self.assertEqual([x['verb'] for x in s.transfers],['RETR'])
    def test_remote_quota_needs_eof_margin(self):
        self.seed(); s=self.server()
        with self.assertRaisesRegex(RuntimeError,'marge EOF'): self.call(s,limite_lecture_distante=8)
        s.close(); self.assertEqual(s.transfers,[])
    def test_global_remote_quota_is_not_reset_per_file(self):
        self.seed(); s=self.server()
        with self.assertRaisesRegex(RuntimeError,'marge EOF'): self.call(s,limite_lecture_distante=14)
        s.close(); self.assertEqual([(t['verb'],t['bytes']) for t in s.transfers],[('RETR',8)])
    def test_eof_without_final_positive_reply_is_refused(self):
        self.seed(); s=self.server(retr_final='426 fixture after EOF')
        with self.assertRaises(ftplib.error_temp): self.call(s)
        s.close(); self.assertEqual([t['verb'] for t in s.transfers],['RETR'])
    def test_quit_failure_retains_only_acknowledged_checkpoint(self):
        self.put('a',b'a'); s=self.server(refuse=('QUIT',''))
        with self.assertRaises(ftplib.error_temp): self.call(s)
        s.close(); self.assertEqual(set(json.loads((self.root/'checkpoint.json').read_text())['files']),{'a'})
        s2=self.server(); self.assertEqual(self.call(s2),(0,0)); s2.close()
    def test_write_ahead_file_or_directory_fsync_error_prevents_stor(self):
        self.put('a',b'a')
        for fail_on in (1,2,3,4):
            real=reprise.os.fsync; calls=[]
            def fsync(fd):
                calls.append(fd)
                if len(calls)==fail_on: raise OSError('injected fsync')
                return real(fd)
            s=self.server()
            with mock.patch.object(reprise.os,'fsync',fsync),self.assertRaisesRegex(OSError,'injected fsync'): self.call(s)
            s.close(); self.assertEqual(s.transfers,[])
    def test_same_size_mtime_content_change_is_sent(self):
        self.seed(); p=self.root/'site/a'; st=p.stat(); p.write_bytes(b'changed!'); os.utime(p,ns=(st.st_atime_ns,st.st_mtime_ns))
        s=self.server(); self.assertEqual(self.call(s),(1,8)); s.close(); self.assertEqual(self.remote['www/a'],b'changed!')
    def test_mutation_during_stor_does_not_confirm(self):
        self.put('a',b'aaaa'); s=self.server(); real=ftplib.FTP.storbinary
        def stor(client,*a,**kw):
            result=real(client,*a,**kw); self.put('a',b'bbbb'); return result
        with mock.patch.object(ftplib.FTP,'storbinary',stor), self.assertRaisesRegex(RuntimeError,'modifié'): self.call(s)
        s.close(); self.assertEqual(json.loads((self.root/'checkpoint.json').read_text())['files'],{})
    def test_primary_error_survives_secondary_close_error(self):
        self.put('a',b'a'); s=self.server(refuse=('STOR','a')); real=ftplib.FTP.close
        def close(client): real(client); raise OSError('secondary')
        with mock.patch.object(ftplib.FTP,'close',close), self.assertRaises(ftplib.error_temp): self.call(s)
        s.close(); self.assertEqual(json.loads((self.root/'checkpoint.json').read_text())['files'],{})
    def test_remote_mutation_after_check_is_not_serialized(self):
        self.seed(); real=reprise._verifier_octets_distants
        def check(*args):
            remaining=real(*args); self.remote['www/a']=b'concurrent'; return remaining
        s=self.server()
        with mock.patch.object(reprise,'_verifier_octets_distants',check): self.assertEqual(self.call(s),(0,0))
        s.close(); self.assertEqual(self.remote['www/a'],b'concurrent')
        OBSERVATIONS.append({'scenario':'concurrency_limit','success_does_not_freeze_remote':True})
