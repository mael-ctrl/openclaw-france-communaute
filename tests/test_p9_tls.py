"""TLS trust must remain strict without assuming a macOS CA file on Linux."""
import os
from pathlib import Path
import ssl
import sys
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'outils/qualification_artifacts'))
import collect


class SystemTrust(unittest.TestCase):
    def test_gh_environment_does_not_invent_a_ca_override(self):
        import json
        import subprocess
        env = dict(os.environ)
        env.pop('SSL_CERT_FILE', None)
        code = ('import sys,json;sys.path.insert(0,' + repr(str(Path(__file__).resolve().parents[1] / 'outils/qualification_artifacts'))
                + ');import collect;print(json.dumps(collect.GH_ENV.get("SSL_CERT_FILE")))')
        result = subprocess.run([sys.executable, '-B', '-c', code], env=env,
                                capture_output=True, text=True, check=True)
        self.assertIsNone(json.loads(result.stdout))

    def test_explicit_missing_ca_is_refused_without_insecure_fallback(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            missing = str(Path(directory) / 'not-a-ca.pem')
            with patch.dict(os.environ, {'SSL_CERT_FILE': missing}):
                with patch.object(collect.http.client, 'HTTPSConnection') as connect:
                    with self.assertRaises(FileNotFoundError):
                        collect.https_connect(urlsplit('https://api.github.com'), 7)
        connect.assert_not_called()

    def test_linux_without_override_uses_system_trust_and_verification(self):
        create = ssl.create_default_context
        with patch.dict(os.environ, {}, clear=True), patch.object(sys, 'platform', 'linux'):
            with patch.object(ssl, 'create_default_context', wraps=create) as factory:
                with patch.object(collect.http.client, 'HTTPSConnection') as connect:
                    collect.https_connect(urlsplit('https://api.github.com'), 7)
        factory.assert_called_once_with(cafile=None)
        context = connect.call_args.kwargs['context']
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)


if __name__ == '__main__':
    unittest.main()
