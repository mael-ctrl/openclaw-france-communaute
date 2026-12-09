"""Contrats Bash réels, Docker/curl/sleep = doubles stricts, sans service.

Découverte : python3 -m unittest discover -s tests -p test_kit_openclaw_diagnostics.py
KIT_OPENCLAW_DL permet une projection privée. Aucun backup/restauration officiel
n'est validé : le double Docker ne fabrique volontairement aucune archive.
"""
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

RECORDER = r'''
import json, os, re, sys
from pathlib import Path
name = Path(sys.argv[0]).name
args = sys.argv[1:]
allowed = {
    "backup": ["compose", "run", "-T", "--rm", "openclaw-cli", "backup", "create", "--output", "/home/node/sauvegardes", "--verify"],
    "pull": ["compose", "pull", "openclaw-gateway", "openclaw-cli"],
    "stop": ["compose", "stop", "openclaw-gateway"],
    "up": ["compose", "up", "-d", "openclaw-gateway"],
    "ps": ["compose", "ps"],
}
rc = 0
stage = "unexpected"
if name == "docker":
    stage = next((k for k, v in allowed.items() if args == v), "unexpected")
elif name == "curl" and args[:-1] == ["-fsS", "--connect-timeout", "2", "--max-time", "5"] and re.fullmatch(r"http://127\.0\.0\.1:[0-9]+/healthz", args[-1]):
    stage = "health"
    counter = Path(os.environ["TEST_CALLS"]).with_suffix(".count")
    count = int(counter.read_text()) + 1 if counter.exists() else 1
    counter.write_text(str(count))
    if count <= int(os.environ.get("TEST_HEALTH_FAILURES", "0")):
        rc = int(os.environ.get("TEST_HEALTH_RC", "7"))
elif name == "sleep" and args == ["5"]:
    stage = "sleep"
if stage == "unexpected":
    rc = 97
elif stage == os.environ.get("TEST_FAIL"):
    rc = int(os.environ.get("TEST_FAIL_RC", "42"))
with open(os.environ["TEST_CALLS"], "a") as f:
    f.write(json.dumps({"name": name, "stage": stage, "args": args,
                       "rc": rc, "cwd": os.getcwd(), "home": os.environ["HOME"],
                       "context": os.environ.get("DOCKER_CONTEXT"),
                       "project": os.environ.get("COMPOSE_PROJECT_NAME"),
                       "files": os.environ.get("COMPOSE_FILE")}) + "\n")
if rc:
    print("DOUBLE EXPLICITE: " + stage + " code=" + str(rc), file=sys.stderr)
sys.exit(rc)
'''


class DockerDiagnosticsTest(unittest.TestCase):
    def run_script(self, *, fail="", fail_rc=42, failures=0, health_rc=7,
                   missing=False, skip=False, args=("--oui",), answer="",
                   port=None, envfile=None, mode="docker"):
        with tempfile.TemporaryDirectory(prefix="diagnostics-") as temporary:
            root = Path(temporary)
            home = root / "home avec espaces"
            binaries = home / ".local/bin"
            binaries.mkdir(parents=True)
            kit = root / "kit avec espaces"
            (kit / "scripts").mkdir(parents=True)
            for name in ("mise-a-jour.sh", "sauvegarde.sh"):
                if name == "sauvegarde.sh" and missing:
                    continue
                shutil.copyfile(DL / "kit-openclaw/scripts" / name, kit / "scripts" / name)
            shutil.copyfile(DL / "kit-openclaw/docker-compose.yml", kit / "docker-compose.yml")
            if envfile is not None:
                (kit / ".env").write_text(envfile)
            for name in ("docker", "curl", "sleep", "openclaw"):
                p = binaries / name
                p.write_text("#!" + sys.executable + "\n" + RECORDER)
                p.chmod(0o700)
            (root / "tmp").mkdir()
            log = root / "calls.jsonl"
            env = {"HOME": str(home), "PATH": os.defpath, "TMPDIR": str(root / "tmp"),
                   "XDG_CACHE_HOME": str(home / "cache"), "XDG_CONFIG_HOME": str(home / "config"),
                   "PYTHONDONTWRITEBYTECODE": "1", "MODE": mode,
                   "TEST_CALLS": str(log), "TEST_FAIL": fail, "TEST_FAIL_RC": str(fail_rc),
                   "TEST_HEALTH_FAILURES": str(failures), "TEST_HEALTH_RC": str(health_rc),
                   "DOCKER_HOST": "unix://" + str(root / "no-daemon.sock"),
                   "DOCKER_CONTEXT": "double-only", "COMPOSE_PROJECT_NAME": "diagnostics-test",
                   "COMPOSE_FILE": "docker-compose.yml:override-test.yml"}
            if skip:
                env["FAIRE_SAUVEGARDE"] = "0"
            if port is not None:
                env["OPENCLAW_GATEWAY_PORT"] = port
            run = subprocess.run(["/bin/bash", str(kit / "scripts/mise-a-jour.sh"), *args],
                                 input=answer, env=env, cwd=root, text=True,
                                 capture_output=True, timeout=15)
            calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
            artifact = os.environ.get("DIAGNOSTICS_ARTIFACTS")
            if artifact:
                target = Path(artifact) / self._testMethodName
                target.mkdir(parents=True, exist_ok=False)
                (target / "stdout.txt").write_text(run.stdout)
                (target / "stderr.txt").write_text(run.stderr)
                (target / "trace.json").write_text(json.dumps({"returncode": run.returncode, "calls": calls,
                    "backup_archive_created": bool(list(kit.rglob("*.tar.gz")))}, indent=2))
            for call in calls:
                self.assertNotEqual(call["stage"], "unexpected", call)
                self.assertEqual(call["context"], env["DOCKER_CONTEXT"])
                self.assertEqual(call["project"], env["COMPOSE_PROJECT_NAME"])
                self.assertEqual(call["files"], env["COMPOSE_FILE"])
                if call["name"] == "docker":
                    self.assertEqual(Path(call["cwd"]).resolve(), kit.resolve())
            self.assertFalse(list(kit.rglob("*.tar.gz")), "Le double ne doit pas simuler une archive officielle")
            return run, calls

    @staticmethod
    def stages(calls):
        return [c["stage"] for c in calls]

    def test_ps_error_propagates_exact_code_without_final_success(self):
        run, calls = self.run_script(fail="ps", fail_rc=43)
        self.assertEqual(run.returncode, 43, run.stdout + run.stderr)
        self.assertEqual(self.stages(calls), ["backup", "pull", "stop", "up", "ps"])
        self.assertIn("DOUBLE EXPLICITE: ps code=43", run.stderr)
        self.assertNotIn("Mise à jour terminée.", run.stdout)
        self.assertNotIn("C'est fini.", run.stdout)

    def test_health_exhaustion_is_failure_without_final_success(self):
        run, calls = self.run_script(failures=12)
        self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
        self.assertEqual(self.stages(calls), ["backup", "pull", "stop", "up", "ps"] + ["health", "sleep"] * 12)
        self.assertIn("Pas de réponse après 12 tentatives", run.stdout + run.stderr)
        self.assertIn("docker compose logs -f openclaw-gateway", run.stdout + run.stderr)
        self.assertNotIn("Mise à jour terminée.", run.stdout)
        self.assertNotIn("C'est fini.", run.stdout)
        self.assertNotIn("La passerelle répond", run.stdout)

    def test_success_reports_completion_only_after_health(self):
        run, calls = self.run_script()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(self.stages(calls), ["backup", "pull", "stop", "up", "ps", "health"])
        self.assertLess(run.stdout.index("La passerelle répond"), run.stdout.index("Mise à jour terminée."))
        self.assertIn("C'est fini.", run.stdout)

    def test_http_error_exhaustion_is_nonzero(self):
        run, calls = self.run_script(failures=12, health_rc=22)
        self.assertEqual(run.returncode, 1, run.stdout)
        health = [c for c in calls if c["stage"] == "health"]
        self.assertEqual(len(health), 12)
        self.assertTrue(all(c["rc"] == 22 for c in health))
        self.assertNotIn("C'est fini.", run.stdout)

    def test_last_permitted_health_attempt_can_succeed(self):
        run, calls = self.run_script(failures=11)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(self.stages(calls), ["backup", "pull", "stop", "up", "ps"] + ["health", "sleep"] * 11 + ["health"])
        self.assertIn("C'est fini.", run.stdout)

    def test_transient_health_errors_do_not_poison_success(self):
        run, calls = self.run_script(failures=2)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(self.stages(calls), ["backup", "pull", "stop", "up", "ps", "health", "sleep", "health", "sleep", "health"])

    def test_unavailable_compose_diagnostic_preserves_127(self):
        run, calls = self.run_script(fail="ps", fail_rc=127)
        self.assertEqual(run.returncode, 127, run.stdout)
        self.assertEqual(self.stages(calls)[-1], "ps")
        self.assertNotIn("C'est fini.", run.stdout)

    def test_environment_port_precedes_dotenv(self):
        run, calls = self.run_script(port="23456", envfile="OPENCLAW_GATEWAY_PORT=34567\n")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(calls[-1]["args"], ["-fsS", "--connect-timeout", "2", "--max-time", "5", "http://127.0.0.1:23456/healthz"])

    def test_dotenv_port_and_space_handling_preserved(self):
        run, calls = self.run_script(envfile="OPENCLAW_GATEWAY_PORT= 34567 \n")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(calls[-1]["args"], ["-fsS", "--connect-timeout", "2", "--max-time", "5", "http://127.0.0.1:34567/healthz"])

    def test_default_port_when_dotenv_has_no_port(self):
        run, calls = self.run_script(envfile="# configuration synthétique sans port\n")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(calls[-1]["args"], ["-fsS", "--connect-timeout", "2", "--max-time", "5", "http://127.0.0.1:18789/healthz"])

    def test_invalid_mode_is_refused_before_any_command(self):
        run, calls = self.run_script(mode="invalide")
        self.assertEqual(run.returncode, 1)
        self.assertEqual(calls, [])

    def test_unknown_option_is_refused_before_any_command(self):
        run, calls = self.run_script(args=("--inconnue",))
        self.assertEqual(run.returncode, 1)
        self.assertEqual(calls, [])


# Un identifiant découvrable par étape; codes distincts réellement propagés.
def _stage_contract(stage, code):
    def test(self):
        run, calls = self.run_script(fail=stage, fail_rc=code)
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)
        order = ["backup", "pull", "stop", "up"]
        self.assertEqual(self.stages(calls), order[:order.index(stage) + 1])
        self.assertNotIn("Mise à jour terminée.", run.stdout)
        self.assertNotIn("C'est fini.", run.stdout)
    return test

for _stage, _code in (("backup", 31), ("pull", 32), ("stop", 33), ("up", 34)):
    setattr(DockerDiagnosticsTest, "test_" + _stage + "_preserves_exact_error_and_stops", _stage_contract(_stage, _code))


if __name__ == "__main__":
    unittest.main()
