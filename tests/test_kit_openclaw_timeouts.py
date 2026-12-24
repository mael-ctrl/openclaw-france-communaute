"""Délais par sonde: Bash du kit + vrai /usr/bin/curl sur loopback.
Docker/OpenClaw/sleep restent des doubles, pas une installation/restauration.
Découverte: python3 -m unittest discover -s tests -p test_kit_openclaw_timeouts.py
"""
from pathlib import Path
import http.server
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import test_kit_openclaw_diagnostics as diagnostics

DL = diagnostics.DL
FLAGS = ['-fsS', '--connect-timeout', '2', '--max-time', '5']
CURL_RECORDER = r'''
import json, os, subprocess, sys, time
from pathlib import Path
log = Path(os.environ['REAL_CURL_LOG'])
def clocks():
    return {name: time.clock_gettime_ns(getattr(time, name))
            for name in ('CLOCK_MONOTONIC', 'CLOCK_MONOTONIC_RAW') if hasattr(time, name)}
started = time.monotonic()
with log.open('a') as f: f.write(json.dumps({'event':'begin','args':sys.argv[1:],'clocks_ns':clocks()})+'\n')
p = subprocess.run(['/usr/bin/curl', *sys.argv[1:]], cwd=os.getcwd(), env=dict(os.environ), stderr=subprocess.PIPE)
seconds = time.monotonic()-started
with log.open('a') as f: f.write(json.dumps({'event':'end','returncode':p.returncode,'seconds':seconds,
    'clocks_ns':clocks(),'clock_implementation':time.get_clock_info('monotonic').implementation,
    'stderr':p.stderr.decode('utf-8', errors='replace')})+'\n')
sys.stderr.buffer.write(p.stderr)
sys.exit(p.returncode)
'''

class CurlTimeoutTest(unittest.TestCase):
    def test_explicit_connection_and_total_limits_on_every_probe(self):
        run, calls = diagnostics.DockerDiagnosticsTest.run_script(self, failures=11, health_rc=28)
        health = [c for c in calls if c['stage'] == 'health']
        self.assertEqual(len(health), 12)
        self.assertTrue(all(c['args'][:-1] == FLAGS for c in health), health)
        self.assertEqual(run.returncode, 0)

    def test_no_global_sixty_second_claim(self):
        script = (DL/'kit-openclaw/scripts/mise-a-jour.sh').read_text()
        self.assertNotIn('60 s', script)
        self.assertIn('12 tentatives', script)
        self.assertIn('connexion 2 s, total 5 s par sonde', script)

    def real_transport(self, behavior, watchdog=10):
        stop = threading.Event()
        requests = []
        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args): pass
            def do_GET(self):
                index = len(requests)
                requests.append({'index':index, 'path':self.path})
                slow = behavior == 'silent' or (index == 0 and behavior in ('first-silent','first-drip'))
                if not slow:
                    self.send_response(200); self.send_header('Content-Length','2'); self.end_headers(); self.wfile.write(b'ok'); return
                if behavior == 'first-drip':
                    self.send_response(200); self.send_header('Content-Length','100000'); self.end_headers()
                    try:
                        while not stop.wait(0.2): self.wfile.write(b'x'); self.wfile.flush()
                    except (BrokenPipeError, ConnectionResetError): pass
                else: stop.wait(95)
        with tempfile.TemporaryDirectory(prefix='curl-timeouts-') as tmp:
            root = Path(tmp); home = root/'home'; binary = home/'.local/bin'; binary.mkdir(parents=True)
            (root/'tmp').mkdir()
            kit = root/'kit'; shutil.copytree(DL/'kit-openclaw',kit)
            for name in ('docker','openclaw','sleep'):
                p=binary/name; p.write_text('#!'+sys.executable+'\n'+diagnostics.RECORDER); p.chmod(0o700)
            p=binary/'curl'; p.write_text('#!'+sys.executable+'\n'+CURL_RECORDER);p.chmod(0o700)
            server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            env={'HOME':str(home),'TMPDIR':str(root/'tmp'),'PATH':'/usr/bin:/bin',
                 'PYTHONDONTWRITEBYTECODE':'1','MODE':'docker','TEST_CALLS':str(root/'calls.jsonl'),
                 'REAL_CURL_LOG':str(root/'curl.jsonl'),'OPENCLAW_GATEWAY_PORT':str(server.server_port),
                 'DOCKER_HOST':'unix://'+str(root/'no-daemon.sock'),'DOCKER_CONTEXT':'double-only',
                 'COMPOSE_PROJECT_NAME':'timeouts-test','COMPOSE_FILE':'docker-compose.yml'}
            began=time.monotonic(); timed_out=False
            proc=subprocess.Popen(['/bin/bash',str(kit/'scripts/mise-a-jour.sh'),'--oui'],cwd=root,env=env,
                                  stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True)
            try:
                stdout,stderr=proc.communicate(timeout=watchdog)
            except subprocess.TimeoutExpired:
                timed_out=True;os.killpg(proc.pid,signal.SIGKILL);stdout,stderr=proc.communicate(timeout=5)
            finally:
                stop.set();server.shutdown();server.server_close();thread.join(2)
            duration=time.monotonic()-began
            rows=[json.loads(s) for s in (root/'curl.jsonl').read_text().splitlines()] if (root/'curl.jsonl').exists() else []
            calls=[json.loads(s) for s in (root/'calls.jsonl').read_text().splitlines()] if (root/'calls.jsonl').exists() else []
            evidence={'behavior':behavior,'watchdog_seconds':watchdog,'watchdog_fired':timed_out,'seconds':duration,
                      'returncode':proc.returncode,'curl':rows,'requests':requests,'doubles':calls,
                      'stdout':stdout,'stderr':stderr,'curl_version':subprocess.check_output(['/usr/bin/curl','--version'],cwd=root,env=env,text=True)}
            artifact=os.environ.get('TIMEOUT_ARTIFACTS')
            if artifact:
                dest=Path(artifact);dest.mkdir(parents=True,exist_ok=True)
                (dest/(self._testMethodName+'.json')).write_text(json.dumps(evidence,indent=2))
            self.assertFalse(timed_out,'Le vrai curl reste bloqué: garde du banc déclenchée')
            self.assertEqual([x['stage'] for x in calls if x['name']=='docker'],['backup','pull','stop','up','ps'])
            self.assertTrue(all(r['path']=='/healthz' for r in requests))
            ends=[r for r in rows if r['event']=='end']
            self.assertEqual(len(ends),len(requests))
            return evidence, ends

    def test_real_silent_response_times_out_then_recovers(self):
        result, calls=self.real_transport('first-silent')
        self.assertEqual([c['returncode'] for c in calls],[28,0])
        self.assertGreaterEqual(calls[0]['seconds'],4)
        self.assertLess(calls[0]['seconds'],8)
        self.assertEqual(result['returncode'],0)
        self.assertIn('Mise à jour terminée.',result['stdout'])

    def test_real_dripping_body_has_total_deadline(self):
        result, calls=self.real_transport('first-drip')
        self.assertEqual([c['returncode'] for c in calls],[28,0])
        self.assertGreaterEqual(calls[0]['seconds'],4)
        self.assertLess(calls[0]['seconds'],8)
        self.assertEqual(result['returncode'],0)

    def test_real_silent_exhaustion_is_nonzero(self):
        # Avoid spending a full minute on a baseline already lacking the option.
        self.assertIn('--max-time 5', (DL/'kit-openclaw/scripts/mise-a-jour.sh').read_text())
        result, calls=self.real_transport('silent',watchdog=75)
        self.assertEqual([c['returncode'] for c in calls],[28]*12)
        self.assertTrue(all(4 <= c['seconds'] < 8 for c in calls))
        self.assertEqual(result['returncode'],1)
        self.assertEqual(len([c for c in result['doubles'] if c['stage']=='sleep']),12)
        self.assertNotIn('Mise à jour terminée.',result['stdout'])
        self.assertNotIn("C'est fini.",result['stdout'])
        self.assertIn('docker compose logs -f openclaw-gateway',result['stdout'])

    def test_real_healthy_response_has_no_retry(self):
        result, calls=self.real_transport('healthy')
        self.assertEqual([c['returncode'] for c in calls],[0])
        self.assertEqual(result['returncode'],0)
        self.assertFalse(any(c['stage']=='sleep' for c in result['doubles']))
        self.assertLess(result['stdout'].index('La passerelle répond'),result['stdout'].index('Mise à jour terminée.'))

if __name__=='__main__': unittest.main()
