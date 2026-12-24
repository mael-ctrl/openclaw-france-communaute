"""Diagnostic du banc uniquement: curl système, sans assouplissement de délai."""
import json
import os
from pathlib import Path
import http.server
import threading
import subprocess
import sys
import tempfile
import unittest
import test_kit_openclaw_timeouts as transport

class CurlRecorderEvidence(unittest.TestCase):
    def test_http_refusal_retains_stderr_argv_and_clock_evidence(self):
        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self,*args): pass
            def do_GET(self):
                self.send_response(503);self.send_header('Content-Length','0');self.end_headers()
        with tempfile.TemporaryDirectory(prefix='recorder-') as tmp:
            root=Path(tmp);(root/'home').mkdir();(root/'tmp').mkdir()
            log=root/'curl.jsonl'
            env={'HOME':str(root/'home'),'TMPDIR':str(root/'tmp'),'PATH':'/usr/bin:/bin',
                 'PYTHONDONTWRITEBYTECODE':'1','REAL_CURL_LOG':str(log)}
            with http.server.HTTPServer(('127.0.0.1',0), Handler) as server:
                thread=threading.Thread(target=server.handle_request,daemon=True);thread.start()
                args=[*transport.FLAGS, f'http://127.0.0.1:{server.server_port}/healthz']
                p=subprocess.run([sys.executable,'-B','-c',transport.CURL_RECORDER,*args],
                                 cwd=root,env=env,capture_output=True,text=True,timeout=10)
                thread.join(2)
            rows=[json.loads(line) for line in log.read_text().splitlines()]
            self.assertEqual(p.returncode,22,p.stderr)
            self.assertEqual(rows[0]['args'],args)
            self.assertEqual(rows[1]['returncode'],22)
            self.assertIn('stderr',rows[1], 'stderr curl perdu par le banc')
            self.assertEqual(rows[1]['stderr'],p.stderr)
            self.assertIn('curl: (22)',rows[1]['stderr'])
            self.assertEqual(rows[1]['clock_implementation'], __import__('time').get_clock_info('monotonic').implementation)
            self.assertLess(rows[1]['seconds'],4)  # A fast non-timeout remains a refusal.
            self.assertLessEqual(rows[0]['clocks_ns']['CLOCK_MONOTONIC'],rows[1]['clocks_ns']['CLOCK_MONOTONIC'])

if __name__=='__main__': unittest.main()
